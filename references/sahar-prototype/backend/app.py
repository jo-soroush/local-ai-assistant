"""Minimal backend: OpenAI-compatible /v1/chat/completions with SSE streaming,
bearer-token auth (revocable), metadata logging, and a swappable model backend."""
import json, os, time, uuid, secrets, hashlib
from pathlib import Path
import httpx
from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.responses import StreamingResponse

MODEL_BASE_URL = os.getenv("MODEL_BASE_URL", "")   # e.g. http://localhost:11434/v1 (Ollama) or vLLM; empty = fake model
MODEL_NAME = os.getenv("MODEL_NAME", "fake-model")
LOG_CONTENT = os.getenv("LOG_CONTENT", "0") == "1"  # content logging only if project policy allows
DATA = Path(os.getenv("DATA_DIR", "./data")); DATA.mkdir(exist_ok=True)
TOKENS = DATA / "tokens.json"; LOG = DATA / "requests.log"
ADMIN_KEY = os.getenv("ADMIN_KEY", "change-me")

app = FastAPI(title="Local coding assistant backend")

def _load(): return json.loads(TOKENS.read_text()) if TOKENS.exists() else {}
def _save(d): TOKENS.write_text(json.dumps(d, indent=2))
def _hash(t): return hashlib.sha256(t.encode()).hexdigest()

def auth(authorization: str | None) -> str:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "missing token")
    rec = _load().get(_hash(authorization[7:]))
    if not rec or rec.get("revoked"):
        raise HTTPException(401, "invalid or revoked token")
    return rec["user"]

def log(entry: dict):
    entry["ts"] = time.strftime("%Y-%m-%dT%H:%M:%S")
    with LOG.open("a") as f: f.write(json.dumps(entry, ensure_ascii=False) + "\n")

@app.post("/admin/tokens")
def create_token(user: str, x_admin_key: str = Header("")):
    if x_admin_key != ADMIN_KEY: raise HTTPException(403, "admin only")
    t = secrets.token_urlsafe(32); d = _load()
    d[_hash(t)] = {"user": user, "revoked": False}; _save(d)
    return {"user": user, "token": t}  # shown once; only the hash is stored

@app.delete("/admin/tokens/{user}")
def revoke(user: str, x_admin_key: str = Header("")):
    if x_admin_key != ADMIN_KEY: raise HTTPException(403, "admin only")
    d = _load()
    for r in d.values():
        if r["user"] == user: r["revoked"] = True
    _save(d); return {"revoked": user}

def chunk(cid, delta, finish=None):
    return "data: " + json.dumps({"id": cid, "object": "chat.completion.chunk", "model": MODEL_NAME,
        "choices": [{"index": 0, "delta": delta, "finish_reason": finish}]}) + "\n\n"

async def fake_model(messages):
    last = messages[-1]["content"] if messages else ""
    for w in f"(fake model) Du skrev: {last}".split(" "):
        yield w + " "; 
        import asyncio; await asyncio.sleep(0.05)

async def real_model(body):
    async with httpx.AsyncClient(timeout=None) as c:
        async with c.stream("POST", f"{MODEL_BASE_URL}/chat/completions",
                            json={**body, "model": MODEL_NAME, "stream": True}) as r:
            async for line in r.aiter_lines():
                if line.startswith("data: ") and line != "data: [DONE]":
                    try: d = json.loads(line[6:])["choices"][0]["delta"].get("content")
                    except Exception: d = None
                    if d: yield d

@app.post("/v1/chat/completions")
async def chat(req: Request, authorization: str | None = Header(None)):
    user = auth(authorization)
    body = await req.json(); msgs = body.get("messages", [])
    cid = "chatcmpl-" + uuid.uuid4().hex[:12]; t0 = time.time()
    meta = {"user": user, "id": cid, "n_messages": len(msgs), "model": MODEL_NAME}
    if LOG_CONTENT: meta["messages"] = msgs
    async def gen():
        n = 0
        src = real_model(body) if MODEL_BASE_URL else fake_model(msgs)
        yield chunk(cid, {"role": "assistant"})
        async for piece in src:
            n += len(piece); yield chunk(cid, {"content": piece})
        yield chunk(cid, {}, "stop"); yield "data: [DONE]\n\n"
        log({**meta, "out_chars": n, "seconds": round(time.time() - t0, 2)})
    return StreamingResponse(gen(), media_type="text/event-stream")

@app.get("/health")
def health(): return {"ok": True, "model_backend": MODEL_BASE_URL or "fake"}
