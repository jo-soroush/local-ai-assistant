# RISE Local AI Assistant — Backend

[Back to Main README](../README.md)

FastAPI backend. `/v1/chat` returns complete replies and `/v1/chat/stream` streams replies from a **local Ollama model** through a provider-neutral adapter (`app/llm/`). No cloud inference. Launch on loopback only; the application does not enforce the bind address.

## Architecture
`app/main.py` validates and routes requests; `schemas.py` defines bounded inputs; `prompt.py` fences supplied code as data. `llm/base.py` defines `generate`, `stream` and `model_info`; `llm/ollama.py` owns Ollama wire formats and context checks. `streaming.py` provides bounded SSE framing and cleanup. The backend receives content from the extension and never opens client paths. Only the Ollama adapter is implemented.

## Configuration
Setup, model installation, service start/stop and health checks are in the [Main README](../README.md). The application never downloads models. Ollama must already be running with the configured model installed.

Configuration (environment variables, read at startup; the Ollama URL must be an `http` loopback URL):

| Variable | Default |
|---|---|
| `RISE_OLLAMA_URL` | `http://127.0.0.1:11434` |
| `RISE_OLLAMA_MODEL` | `qwen2.5-coder:7b` |
| `RISE_LLM_TIMEOUT_S` | `120` |
| `RISE_OLLAMA_NUM_CTX` | `8192` (capped at the model's own limit from `/api/show`) |
| `RISE_MAX_RESPONSE_TOKENS` | `2048` (reserved for the reply; must be <= half of `RISE_OLLAMA_NUM_CTX`) |

`RISE_LLM_TIMEOUT_S` must be >0 and <=600 seconds. It bounds the legacy whole exchange and streaming preparation (context checks plus response headers); connect timeout is 3 seconds. Streaming then uses a fixed 120-second idle budget per next complete valid provider record/item, independent of this setting. Partial bytes do not reset it; a progressing stream has no fixed total deadline. The extension has its own inactivity budget (default 130 seconds).

`RISE_OLLAMA_NUM_CTX` accepts 512–131072; `RISE_MAX_RESPONSE_TOKENS` accepts 16 through half the configured context. Restart the backend after configuration changes.

## API
- `GET /health` -> `{"status":"ok"}`
- `GET /v1/model-info` -> `{"provider":"Ollama","model":"<RISE_OLLAMA_MODEL>"}`: the configured provider and model name, read from the backend's settings. It does not contact Ollama, so it does not show that the model is installed, loaded or healthy. The extension shows it at the top of the chat.
- `POST /v1/chat` `{"message": "<1..4000 chars, not blank>"}` -> `{"request_id","reply"}` (model-generated)
- `POST /v1/chat/stream` accepts the same request as `/v1/chat` and returns `text/event-stream` (see below).
- Optional `context` on both chat routes: `{kind: selection|file, path (workspace-relative), language?, start_line, end_line, text (<=16,000 chars)}`. The path is display metadata only; the backend never opens files. Code is passed to the model in a fenced block marked as data.
- Optional `tool_results` on both chat routes (max 1 item): `{tool: "read_file", path (workspace-relative), start_line, end_line, text (<=16,000 chars)}`. The extension reads the file the user picked; the backend never opens the path and the text is passed to the model in a fenced block marked as data. Tool use is user-initiated, not model-driven.
- Context budget: the adapter sends `truncate=false`/`shift=false` so Ollama refuses instead of silently dropping the start of a prompt, and checks that system prompt + question + code + reply allowance fit. Every request is measured by the server: the adapter asks Ollama for the exact prompt-token count (including whatever chat template the model applies), with no byte-length shortcut. The reply allowance (`RISE_MAX_RESPONSE_TOKENS`) is reserved out of the window, so the prompt must fit in `window - allowance`. A request that does not fit is rejected with 422 `context_too_large` before normal generation starts, and is never truncated. Before the first request the adapter probes once that the server really rejects oversized prompts, and refuses to send anything if it does not. This adds one token-count call per request, which can delay the first token. Legacy `/v1/chat` appends `[Response cut off at the N-token limit.]` when the model reports length; streaming carries the reason separately.
- LLM errors: 503 `llm_unavailable`, 502 `llm_model_not_found` / `llm_bad_response`, 504 `llm_timeout`. `/health` does not check Ollama.
- Errors: `{"error":{"code","message"},"request_id"}` with 404/405/413/422/500. Responses carry `X-Request-ID`; stream events use the same server-generated ID.
- Body guard: bodies over 256 KiB (counted on received bytes, including chunked) get 413.

## SSE and cancellation
Version-1 SSE uses `event: TYPE` and `data: JSON`, followed by a blank line (LF). Each JSON envelope has `version`, `type` and `request_id`. Events are `start`, `token` (with `text`), then exactly one terminal `done` (with provider `finish_reason`, `stop` or `length`) or `error` (with safe `code` and `message`) while connected. A disconnect can prevent terminal delivery. Each encoded event, including JSON escaping and SSE framing, is limited to 65,536 bytes; Ollama NDJSON records have a separate 65,536-byte limit including LF. Invalid or oversized content fails rather than being clipped.

Before streaming starts, failures use HTTP error envelopes/status codes. After start, failures use an in-band terminal `error`; HTTP 200 alone does not mean success. `stream_event_too_large` is a 502-class error; idle expiry maps to `llm_timeout`. There is no retry or fallback.

Client Stop/disconnect cancels preparation or generation and closes the prepared upstream transport, including when response-header delivery fails. Transport cleanup does not prove inference/GPU termination. Isolated real-model cancellation evidence and remaining shared-instance/GPU limits are in [C07 evidence](../docs/tasks/C07_EVIDENCE.md). See the [Preserved evidence and current status](../docs/VERIFICATION.md#132-preserved-evidence-and-current-status).

## Security and limitations
Keep backend and Ollama on loopback. URL checks restrict Ollama to `http` loopback; proxy environment variables are ignored and redirects are not followed. The backend has no authentication or TLS, so other local processes can call it. The 256 KiB body cap and schema checks apply to both chat routes. No shell, file editing, model-driven tools, history, backend admission cap or queue is implemented. Do not log request content or provider bodies. See [known limitations](../docs/LIMITATIONS.md) for residual risks and verification limits.

## Proposed team API — not implemented
The [team API contract](../docs/contracts/RISE_TEAM_API_V1_v3.md) proposes authenticated conversation, policy, capabilities, readiness, structured Agent turns and edit-proposal routes. See the [Master Plan backlog](../docs/development-plan/RISE_MASTER_PLAN_v4.md#9-development-roadmap-and-dependencies) and [Development Cards v3](../docs/development-plan/RISE_DEVELOPMENT_CARDS_v3.md) for scope and dependencies. The exact team baseline still requires team acceptance and Harness activation. Until then, the [existing owner-led authorization and review controls](../AGENTS.md#1-authority-and-transition) remain binding. Each card requires separate authorization. The proposed Agent Engine would run in the Extension Host, while the backend would enforce policy and resource limits and retain bounded short-lived run observations. Secure internal-server or remote multi-user operation requires separate transport and access gates and actual RISE verification. Do not expose this unauthenticated loopback prototype.

## Tests
From the repository root, after setup:
```bash
(cd backend && .venv/bin/python -m pytest -q)
```
Tests cover validation/body limits, legacy chat, mocked Ollama errors/context budgets, bounded SSE/Unicode, idle timeout, disconnect cleanup and synthetic confidentiality checks. Recorded results and real-model boundaries: [baseline verification](../docs/VERIFICATION.md) and [C07 evidence](../docs/tasks/C07_EVIDENCE.md). Some tests need local sockets; no live Ollama is required for the automated suite.
