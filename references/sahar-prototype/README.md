# Prototype: local AI coding assistant (walking skeleton)

Purpose: learn the whole chain and see which parts can be swapped out. **Not a product.** The model is fake and echoes your message back, so everything around it can be tested without a GPU.

    VS Code extension (TS) --HTTP+SSE--> backend (FastAPI) --OpenAI API--> model server (Ollama/vLLM)
         webview chat           token, log                  (fake model for now)

## 0. What you need

| Tool | Version | Check with |
|---|---|---|
| Python | 3.10 or newer | `python --version` (Mac: `python3 --version`) |
| Node.js | 18 or newer | `node --version` |
| VS Code | 1.85 or newer | Help → About |
| Windows: Git Bash | any | run all commands below in Git Bash, **not** PowerShell or cmd |

You need **two terminals**: one where the backend keeps running, and one for everything else.

## 1. Start the backend (terminal 1)

Go to the `backend` folder. The backend must be started **from that folder**, otherwise `data/` (with the tokens) ends up in the wrong place and you get 401.

**Windows (Git Bash):**

    cd backend
    python -m venv .venv
    source .venv/Scripts/activate
    pip install -r requirements.txt
    ADMIN_KEY=secret python -m uvicorn app:app --port 8765

**Mac/Linux:**

    cd backend
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    ADMIN_KEY=secret python3 -m uvicorn app:app --port 8765

`venv` and `pip install` are only needed the first time. After that, `cd backend`, the activate line and the start line are enough.

**It works when** `http://localhost:8765/docs` opens in your browser. Leave the terminal open.

## 2. Create your token (terminal 2)

    curl -X POST "http://localhost:8765/admin/tokens?user=yourname" -H "x-admin-key: secret"

The response looks like this: `{"user":"yourname","token":"AbC123..."}`. Copy the value after `"token":`, without the quotes. **It is shown only once.** If you lose it, create a new one.

## 3. Build and start the extension

    cd extension
    npm install
    npm run compile

Then open **the `extension` folder** (not the whole project folder) in its own VS Code window: File → Open Folder. Press **F5**. A new window opens, the "Extension Development Host". That is where you test.

In the new window, press Ctrl+Shift+P (Mac: Cmd+Shift+P) and run:
1. `Local Assistant: Set token`, then paste your token.
2. `Local Assistant: Open chat`.

**It works when** you type `hello` and get the reply `(fake model) Du skrev: hello`, one word at a time. The echo is intended, it is not a bug. (The reply text is in Swedish.)

## 4. Test (please do all of them)

| # | Do this | Expected |
|---|---|---|
| 1 | Type a question in the chat | Echo, word by word |
| 2 | Send a request without a token (curl command below) | `401` |
| 3 | Revoke your token: `curl -X DELETE http://localhost:8765/admin/tokens/yourname -H "x-admin-key: secret"`, then ask again in the chat | `[fel] Error: Backend svarade 401` |
| 4 | Create a new token, run Set token again, ask again | Reply again |
| 5 | Open `backend/data/requests.log` | One line per question with user and time, **without** the question text |
| 6 | Stop the backend (Ctrl+C) and ask in the chat | `[fel] ... fetch failed` |
| 7 | Open a code file, select a few lines, ask `explain` in the chat | The echo should contain `Markerad kod:` and the selected lines. **Not tried before**, so tell us if it does not work |

Test 2 with curl, without a token:

    curl -N -X POST http://localhost:8765/v1/chat/completions -H "content-type: application/json" -d '{"messages":[{"role":"user","content":"hello"}]}'

The same command with `-H "Authorization: Bearer <your token>"` should give `data: {...}` lines and finally `data: [DONE]`.

## 5. Report back

Please send:
- operating system (Windows/Mac) and your Python, Node and VS Code versions
- which tests (1–7) passed
- where it got stuck: the command and the last lines of the error

## Common errors

| You see | Do this |
|---|---|
| `Python was not found` | Windows: type `python`, not `python3` |
| `.venv/bin/activate: No such file` | Windows: `source .venv/Scripts/activate` |
| `ADMIN_KEY` is not recognized | You are in PowerShell or cmd. Use Git Bash |
| F5 shows a list of debuggers | Wrong folder is open. Open the `extension` folder |
| The command does not show in Ctrl+Shift+P | Wrong window. Use the "Extension Development Host" |
| `fetch failed` | The backend is not running. Start it in terminal 1 |
| 401 even with a new token | The backend was started from the wrong folder. Start it from `backend` |
| A code change does not show up | `npm run compile`, then Developer: Reload Window |

## Real model (optional, not tested)

With Ollama installed and a model downloaded (`ollama pull <model>`):

    MODEL_BASE_URL=http://localhost:11434/v1 MODEL_NAME=<model> ADMIN_KEY=secret python -m uvicorn app:app --port 8765

Content logging: `LOG_CONTENT=1` (off by default).

## What has been tested?

- **Run:** the backend with curl (token rejected, accepted and revoked, streaming, metadata log). The backend with 7, 50 and 200 concurrent streams against the fake model. This only measures the backend's own overhead, not a real model.
- **Run:** the whole chain in VS Code on Windows with the fake model.
- **Not tested:** a real model (Ollama, vLLM), GX10, nginx, TLS, whether selected code is included, and Mac.

## Known limitations (no need to report)

- The admin key defaults to `change-me` if `ADMIN_KEY` is not set. Never use real secrets here.
- Tokens have no expiry, and the token file is stored on the server.
- The log line is written only when the reply is complete, so cancelled questions are not logged.
- No rate limiting.
- The nonce is created with `Math.random()` (to be replaced with `crypto.randomBytes`), and the webview allows `'unsafe-inline'` for styles.

## Swappable parts (contract = what must stay the same)

| Part | Where | Swap for | Contract |
|---|---|---|---|
| Model | env `MODEL_NAME` | another model | OpenAI chat API |
| Model server | env `MODEL_BASE_URL` | Ollama, vLLM, other | OpenAI chat API |
| Client | `extension/` | Kilo/Cline pointed at the backend | `/v1/chat/completions` + Bearer |
| Auth | `auth()` in `app.py` | SSO/OIDC | Bearer token |
| Logging | the log function in `app.py` | central log | JSON lines |
| Proxy | (missing) | nginx in front of the backend | HTTP |

## Next steps

Diff with approval, tools (denied by default), per-project policy, nginx, tests on GX10.

Security habits already in place: token in SecretStorage, strict CSP in the webview, no external calls, content not logged by default.
