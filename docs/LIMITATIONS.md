# Known limitations and residual risks

This is the owner’s independent personal prototype, **not production ready**, not an official or sponsored RISE project, and distinct from the separate Personal AI Coding Agent project. Any future RISE adoption would require separate organizational approval. The owner-adopted [Master Plan](development-plan/00_MASTER_PLAN.md) requires CI for V1 completion; this requirement does not establish implemented CI or authorize new milestone work.

## Team planning boundary

The owner requests a three-developer RISE evolution of this baseline. [Master Plan §18](development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) and the [draft interface](contracts/RISE_TEAM_API_V1.md) remain proposals; no future feature is implemented here. Independent Claude review is complete and returned **PASS**, as reported by the owner. Master Plan §18 and the proposed team-development baseline remain **DRAFT / NOT OWNER-ACCEPTED**; team governance is inactive, and all new cards remain **PLANNED / NOT AUTHORIZED**. Authentication/token lifecycle, server project/tool policy, secure remote mode, sessions/history, agent/tools/content search, manual editing, readiness/admission, GitLab CI and GX10 multi-user operation remain missing/partial as mapped there. Final model/runtime/topology/capacity are unknown external dependencies. Mock/local-model evidence is not RISE verification. Existing limits, MS-01 closure and G01–G11 obligations below remain unchanged.

## Not implemented
- Model-driven tool calling, an agent loop, code edits, a terminal tool, a test runner.
- RAG, embeddings, fine-tuning, queueing, concurrent users.
- Any inference backend other than Ollama (OpenAI-compatible and RISE adapters are deferred).
- Model tool-calling reliability for `qwen2.5-coder:7b` was never evaluated.

## C07 current status — closed; release verification remains pending
- Owner-confirmed independent Claude PASS covers B1 actual inference-task cancellation in an isolated Ollama 0.40.4 real-model run and B2 real isolated interruption/recovery at the compiled C07 client/lifecycle-helper boundary. B3 and durable B1/B2 evidence preservation are independently reviewed PASS and OWNER-APPROVED. Detailed boundaries and historical results remain in `tasks/C07_EVIDENCE.md`.
- Exact physical GPU kernel-end timing, shared-instance inference termination, full B2 VS Code GUI behavior, real C07 GUI-08 cutoff display and missing numerical GUI timings remain **UNVERIFIED**. B1's approximately ≤102 ms task-cancel and ≤207 ms slot-release observations are single-sample server-log bounds, not GPU-end measurements or universal termination guarantees.
- **C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](VERIFICATION.md#11-c07ms-01-closure-2026-11-27).
- 65,536-byte SSE event limit includes UTF-8/JSON escaping and SSE framing. Overlarge events/records fail rather than silently truncate content. Idle expiry or interruption labels partial output failed; user Stop labels it Stopped.
- Backend stream idle timeout is 120 s; the existing extension request timeout is an inactivity budget on the new route (default 130 s). Smaller user settings can expire during cold-start/preflight. A progressing stream has no fixed total deadline. Model residency was not controlled; cold TTFT is unverified.

## Security
- The backend has no authentication or TLS and trusts anything that reaches `127.0.0.1:8765`. Other local processes or users on the machine can use it. It must not be bound to a network interface.
- Secret detection is by file name and private-key text only; it is not a secret scanner. Other secrets inside ordinary files can be attached and sent to the local model.
- **File-read race:** Node has no `openat()`. The extension opens with `O_NOFOLLOW`/`O_NONBLOCK` and checks that the opened file is the validated one both after opening and after reading, but an attacker with write access to the workspace who can switch the filesystem several times in a precise order may still win. A Linux `/proc/self/fd` check was not added.
- Prompt injection is mitigated (fenced data blocks, a system note) but not eliminated; a hostile file can make the answer wrong.
- The backend logs only LLM error codes and request IDs, never prompt text (the only application log call is in `main.py`); uvicorn's access log records request lines, not bodies. No log retention or review policy exists.

## Functional
- Only tested on one macOS machine. Windows and Linux are untested.
- One attached file and one editor selection or file per message, 16,000 characters each; larger content is refused, never trimmed.
- File search is by name only, up to 50 results (500 candidates examined first).
- The legacy whole-response default timeout is 130 s. Streaming uses the same setting as an inactivity budget and permits user Stop.
- Answer quality with a 7B model is untested beyond the demos listed in VERIFICATION.md.
- No automated GUI test; the webview and `extension.ts` wiring depend on manual checks.

## Deferred decisions (from the roadmap)
Owner’s future inference backend (Ollama vs vLLM vs other; any RISE integration conditional on proposed adoption); OpenAI-compatible adapter; RAG; fine-tuning; any wider streaming/cancellation scope beyond authorized C07; edits, tests, terminal and agent loop; production authentication, transport security and host isolation.
