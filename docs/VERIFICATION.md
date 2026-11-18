# Verification record

**Current MS-00 status: COMPLETE.** Closure recorded 2026-11-18 following independent Claude Code review **PASS** and explicit project-owner closure approval, as confirmed by the owner in the closure instruction (§5.10). Source/test baseline: `97a3bf6` (`97a3bf6e773509375cfb5f07f9a23128fd0d30fb`). Sections 1–5.9 preserve evidence, provenance and limitations; §5.10 records final closure. MS-01 is not started or authorized by this closure.

**Historical C06 baseline:** commit `939d71c` plus the then-uncommitted C06 changes (prompt wording, tests, documentation). That historical record was last updated 2026-11-02; it is not the current MS-00 baseline or update date.

**Later addition (2026-11-02):** the model-information display (`GET /v1/model-info` and the chat header). Its results are recorded separately in sections 1.5 and 1.6. Sections 1.1 to 1.4 and 2 are earlier evidence and are kept as they were; they were **not** re-run for the latest numbers and must not be read as the latest results.

Status labels:
- **VERIFIED**: evidence produced by commands run for this record (output below), by Claude Code or by the independent Codex audit.
- **OWNER-REPORTED**: confirmed manually by the owner on their Mac; not independently reproduced.
- **UNVERIFIED**: not yet executed.
- **BLOCKED**: cannot be executed in the environment used for this record.

## 1. Automated checks

### 1.1 Owner's Mac (OWNER-REPORTED)

| Check | Result | Status |
|---|---|---|
| Python tests | 118 passed, 1 non-blocking warning | OWNER-REPORTED |
| TypeScript tests | 79 passed, 0 failed | OWNER-REPORTED |
| TypeScript typecheck | PASS | OWNER-REPORTED |

These include the socket-based tests that cannot run in Claude Code's sandbox (see 1.3).

### 1.2 Independent Codex audits (results as recorded by the audit, 2026-11-01)

| Check | Result | Status |
|---|---|---|
| C05 security remediation audit | PASS (79 TypeScript and 117 Python tests passed at that time; Python is now 118 after the C06 prompt-wording test) | OWNER-REPORTED relay of the audit verdict |
| Python: `.venv/bin/python -B -m pytest -p no:cacheprovider -q` from `backend` | 118 passed; one Starlette deprecation warning | VERIFIED — PASS |
| TypeScript: compile into a temporary directory, then `node --test "$audit_build"/test/*.test.js` | 79 passed; zero failures or skips | VERIFIED — PASS |
| Typecheck: `npm run typecheck` from `vscode-extension` | exit 0 | VERIFIED — PASS |
| Current prompt builder and Ollama adapter → local `qwen2.5-coder:7b`, with synthetic editor code and an attached file | Correctly returned 5 for inputs 2 and 3 | VERIFIED — PASS; not a GUI or full HTTP walkthrough (the GUI path is covered by section 2) |
| C06 documentation audit | First verdict FAIL (one Medium, four Low findings); documentation remediated; re-audit PASS | OWNER-REPORTED relay of the audit verdicts |

### 1.3 Claude Code sandbox run (historical, 2026-11-01)

Run in a sandbox that forbids binding local sockets, so it could not execute everything.

| Check | Result | Status |
|---|---|---|
| Python tests | 117 passed, 1 failed (118 total). The failure, `test_ollama_provider.py::test_environment_proxies_are_ignored`, is `PermissionError` binding a socket. | VERIFIED for 117; the failing test BLOCKED there (passes on the owner's Mac, 1.1) |
| TypeScript typecheck | exit 0 | VERIFIED |
| TypeScript tests | 79 total: 71 passed, 8 failed. All 8 are in `client.test.ts` and fail with `listen EPERM`. | VERIFIED for 71; the 8 BLOCKED there (pass on the owner's Mac, 1.1) |
| Per file | context 17/17, placeholder 4/4, workspace 26/26, workspace-race 20/20, client 4/12 | VERIFIED |
| Live Ollama call from that sandbox | Loopback connections not permitted | BLOCKED (superseded by the live checks in 1.2 and section 2) |

### 1.4 Static inspection (VERIFIED, by `grep` over `backend/app` and `vscode-extension/src`, tests excluded)
- Only two URLs appear in application code: `http://127.0.0.1:11434` (Ollama default) and `http://127.0.0.1:8765` (backend default). Configured URLs are validated as `http` loopback in `config.py` and `client.ts`.
- The only network code is `fetch` in `client.ts` (extension → backend, redirects refused) and `httpx.AsyncClient` in `llm/ollama.py` (backend → Ollama, `trust_env=False`).
- No use of `child_process`, `subprocess`, `os.system`, `eval`, file write/delete APIs, `WorkspaceEdit`/`applyEdit`, terminals, telemetry or `openExternal`.
- Backend logging: one `logger.warning` with error code and request ID; no prompt text.
- Extension has no runtime npm dependencies; backend dependencies are `fastapi`, `uvicorn`, `httpx`.
- The webview uses `default-src 'none'` with nonce-based script and style.

Limits: this is a text search, not a network capture. It shows no unexpected network paths in the application code; it does not prove there is no traffic from VS Code itself, Ollama or the OS.

### 1.5 Historical automated run, after the model-information feature (VERIFIED, 2026-11-02)

Run by Claude Code **outside the restricted sandbox** (sandbox disabled for these commands, loopback sockets allowed), from the repository root with the working tree as of this feature. This supersedes the counts in 1.1 to 1.3 for the current code; those rows remain as history.

| Check | Command | Result | Status |
|---|---|---|---|
| Backend tests | `cd backend && .venv/bin/python -m pytest -q` | **122 passed**, 1 warning (Starlette `httpx` deprecation notice) | VERIFIED — PASS |
| TypeScript tests | `cd vscode-extension && npm test` | **121 passed**, 0 failed (121 run) | VERIFIED — PASS |
| TypeScript typecheck | `cd vscode-extension && npm run typecheck` | exit 0 | VERIFIED — PASS |

Notes:
- This run was made by Claude Code on the developer's Mac and has not been repeated by the independent reviewer or the owner.
- Earlier in the same session, the same suites were also run **inside** the sandbox. They did not complete there: TypeScript 112 passed and 9 failed, all with `listen EPERM` (8 existing `postChat` tests in `client.test.ts` plus the new real-server model-info test); Python 121 passed and 1 failed (`test_environment_proxies_are_ignored`, a socket `PermissionError`). Those failures are the sandbox restriction described in 1.3, not code defects, and the tests pass outside the sandbox as shown above. Another test failed once outside the sandbox (`test_route_and_extension_do_not_contain_ollama_wire_format`), because a tooltip text in the webview contained the word "Ollama"; the text was reworded and the suite passed. The counts in the table are from the final run.
- The earlier TypeScript count of 79 (1.1 to 1.3) predates this run. How the suite grew from 79 to 121 is not itemised here; only the 18 tests of this feature are (see 1.6). The earlier Python count of 118 plus the 4 new tests of this feature gives 122.

### 1.6 Model-information display: what it is and how it is tested

**Feature (IMPLEMENTED).** The chat view shows `Model:` and `Provider:`, or `Backend offline` / `Model info unavailable`. The values come from `GET /v1/model-info`, which returns the provider and model name from the backend's runtime configuration (`RISE_OLLAMA_MODEL`, default `qwen2.5-coder:7b`). The language model is not asked, and Ollama is not contacted. The extension asks when the view opens, when it is shown again, and after a failed question. The display shows the **configured** name only. It does not show that Ollama is running, that the model is installed or loaded, or that it is generating.

**Automated coverage (VERIFIED by the run in 1.5; 22 new tests):**

| Area | Tests | What they check |
|---|---|---|
| Backend, `backend/tests/test_api.py` | 4 | Endpoint returns the configured provider and model without calling the model; a custom `RISE_OLLAMA_MODEL` is reported, with the Ollama HTTP client replaced by one that fails if used; the default model comes from settings; `POST` is refused (405). |
| Extension client, `src/test/client.test.ts` | 6 | `GET /v1/model-info` with redirects refused; unreachable backend and timeout become an offline error; HTTP errors and malformed or oversized answers become a different error (not "offline"); non-loopback, non-http and credential URLs are rejected before any request; against a real local server, then the same server stopped. |
| Chat page, `src/test/webview-model.test.ts` | 5 | The generated page script is valid and starts as "Checking backend…"; model and provider are drawn on two lines; offline replaces the model text and leaves no model name; "unavailable" and "checking" show no model; the page text makes no loaded/healthy/generating claim. Uses a small fake page, not a real webview. |
| Extension wiring, `src/test/sidebar-wiring.test.ts` | 7 | The real `extension.ts` against a fake `vscode`: model shown when the view opens; offline shows no model name; re-showing the view re-checks and replaces an old model with offline; a failed chat re-checks; a successful chat does not; an older slow answer cannot overwrite a newer one; no chat request is made to learn the model name. |

Limits of this coverage: the tests use fakes for `vscode` and for the page. They do not show how the display looks or behaves in a real VS Code window.

### 1.7 Independent validation after the model-information feature (VERIFIED, 2026-11-02)

Run by the independent reviewer against baseline commit `5641918` plus the uncommitted working-tree changes. This repeats, independently, the Claude Code run in 1.5.

| Check | Result | Status |
|---|---|---|
| Python tests | 122 passed | VERIFIED — PASS |
| TypeScript tests | 121 passed | VERIFIED — PASS |
| TypeScript typecheck | PASS | VERIFIED — PASS |
| `git diff --check` | PASS | VERIFIED — PASS |

The "has not been repeated by the independent reviewer" note in 1.5 is superseded for the test counts by this row; the rest of 1.5 stays as written.

## 2. Manual GUI scenarios (owner's Mac, VS Code Extension Development Host)

All rows in this section are **OWNER-REPORTED** (result: PASS) unless stated.

| Scenario | Result |
|---|---|
| Real VS Code → FastAPI → Ollama response | PASS |
| General question without context | PASS |
| Selected-code context (C04; code explained correctly, expected output 3) | PASS |
| Whole-file context, no selection | PASS |
| Workspace file attached; model response used the file (C05) | PASS |
| Attachment removal | PASS |
| Backend unavailable | Visible connection error — PASS |
| Ollama unavailable | HTTP 503 — PASS |
| Model missing | HTTP 502 — PASS |
| No active editor | Clear error — PASS |
| Oversized selection (22,502 characters) | Rejected — PASS |
| Sensitive `.env` discovery | Blocked — PASS |
| Mixed-case `.SSH/config` discovery | Blocked — PASS |
| Symlink escaping the workspace | Blocked — PASS |
| Backend and Ollama listening on `127.0.0.1` (listener check) | PASS |

The listener check shows which addresses the two services are bound to. It does **not** show that the system makes no outbound connections or sends nothing off the machine; that is not claimed.

### 2.1 Model-information display in normal VS Code (OWNER-REPORTED)

| Scenario | Result |
|---|---|
| Model and provider lines shown in the chat view in the normal VS Code window (installed extension) | PASS — OWNER-REPORTED |

Only this scenario was reported. The offline, custom-model and tooltip scenarios were not reported and remain UNVERIFIED (section 3).

## 3. Historical outstanding items — status limits retained

| Item | Status | Note |
|---|---|---|
| Outbound network observation while running (for example `lsof -nP -i -a -p <pid>` for the backend and extension host, or a firewall monitor) | UNVERIFIED | Needed to support a "no unexpected outbound traffic" statement beyond the static inspection. |
| Clean stop: nothing listens on 8765 after the README stop steps | UNVERIFIED | Supplementary C06 operational evidence; not an original MS-00 acceptance gate. Cleanup on 8767 (§5.7) does not verify this. |
| README setup and run steps followed from a fresh checkout | UNVERIFIED | Supplementary C06 reproducibility evidence; not an original MS-00 acceptance gate. |
| Oversized whole active file (no selection) rejected in the GUI | UNVERIFIED | Supplementary GUI edge-case evidence, not an original MS-00 acceptance gate. Historical selection rejection and §5.7 warning do not verify this send rejection; unit-test evidence remains separate. |
| Binary or over-64 KiB file attachment refused in the GUI | UNVERIFIED | Unit tests cover it. |
| **Model-information display in the real VS Code GUI: remaining scenarios** (`Backend offline` after stopping the backend and re-showing the view; the display after changing `RISE_OLLAMA_MODEL` and restarting the backend; tooltip) | **UNVERIFIED** | The model and provider lines in normal VS Code are OWNER-REPORTED as working (2.1). The scenarios listed here have not been confirmed. The automated tests in 1.5 and 1.6 use fakes. Not claimed as passed. |
| Real-model tool-calling reliability | UNVERIFIED | Out of scope by decision; tools are user-driven. |
| Windows and Linux | UNVERIFIED | Only macOS has been used. |

## 4. Historical C06 acceptance status

At the time of this historical C06 record, no failing test, open defect or unresolved audit finding was recorded. The following C06 evidence gaps are preserved; they are not a declaration of current MS-00 acceptance criteria:
1. **Outbound-traffic observation** (above), which supports the roadmap criterion "no unexpected data exfiltration in the tested flow". Until it is run, that criterion rests on the static inspection plus the listener check, and the limits stated in 1.4 and section 2 apply.
2. **Fresh-checkout run and clean stop** (above), which support the criterion that the README explains how to run and stop the components.

Either run these two checks or accept them explicitly as documented limitations; otherwise the record stays as it is. Mark each outcome VERIFIED (with output) or note the defect; do not mark unrun items as passed.

### Commands for the remaining checks (owner's Mac)
- Outbound: while asking a question, `lsof -nP -i -a -p <backend pid>` and the same for the extension host. RISE Assistant's connections should use loopback (`127.0.0.1`, or `::1` where supported and configured; `localhost` may resolve to either). The extension host can also carry traffic from unrelated extensions; identify the source before attributing a connection to RISE Assistant.
- Clean stop: stop everything as in the root README, then `lsof -iTCP:8765 -sTCP:LISTEN` → expect no output.
- Fresh checkout: clone to a new directory and follow the root README Setup and Run sections unchanged.


## 5. MS-00 baseline verification — 2026-11-16

### 5.1 Provenance, environment and canonical commands

Baseline commit: `97a3bf6e773509375cfb5f07f9a23128fd0d30fb`. Testing and evidence gathering by Codex. Live results below were executed earlier in this same MS-00 session on this commit; they were not re-run during this documentation update. Canonical suites were freshly executed for this update. Prior temporary-build runs are supplementary, not substitutes for these canonical runs.

Environment: macOS 26.6.2 ARM64; Apple M4 (10 CPU cores), 24 GB RAM; existing backend virtual environment Python 3.13.12; Node.js 24.19.0; npm 11.17.0; TypeScript 7.0.2; pytest 9.2.0; FastAPI 0.162.0; Starlette 1.10.0; httpx 0.28.1; uvicorn 0.54.0. No dependencies installed or upgraded.

| ID | Working directory | Exact executed command | Passed | Failed | Skipped | Errors | Warnings | Exit | Status |
|---|---|---|---:|---:|---:|---:|---|---:|---|
| A01 | `backend` | `.venv/bin/python -m pytest -q` | 122 | 0 | 0 | 0 | 1 StarletteDeprecationWarning about httpx/TestClient | 0 | PASS |
| A02 | `vscode-extension` | `npm test` | 121 | 0 | 0 | 0 | No test warnings; npm printed update notices (11.17.0 → 12.2.2); no update performed | 0 | PASS |

A01 reported 1.35 s. A02 invoked the existing `npm run compile && node --test "out/test/*.test.js"`; compilation succeeded and the runner reported 2129.963875 ms, 0 cancelled and 0 todo. Commands were not substituted, and no environment-related test failure occurred. Tests use mocks, synthetic fixtures and loopback test servers. Before/after byte comparison found no new or changed repository artifacts from the canonical runs, including existing build/cache files.

### 5.2 Real backend/Ollama and failure evidence

All live requests used synthetic inputs, finite timeouts, local endpoints, environment proxies disabled, and no redirects followed. Existing services were not stopped or reconfigured.

| ID | Method/input | Actual result | Status |
|---|---|---|---|
| S01 | GET `127.0.0.1:11434/api/version` | HTTP 200, `{"version":"0.40.4"}` | PASS |
| S02 | GET `127.0.0.1:8765/health` | HTTP 200, `{"status":"ok"}` | PASS |
| S03 | GET `/v1/model-info` | HTTP 200, `{"provider":"Ollama","model":"qwen2.5-coder:7b"}` | PASS |
| S04 | Ollama `/api/tags` | Expected model installed: 7.6B, Q4_K_M, declared context 32768 | PASS |
| S06 | `lsof` during request to running backend | Backend PID 82501 connected to `127.0.0.1:11434` (Ollama PID 89385) | PASS |
| I01 | POST `/v1/chat`, message asks for 17 + 26 | HTTP 200, reply `43`, 0.261310 s | PASS |
| I02 | Message only, no context/tool results | HTTP 200, reply `LOCAL_OK`, 0.267129 s | PASS |
| I03 | Valid synthetic editor selection defining `synthetic_add(a,b): return a+b`; ask result for (2,3) | HTTP 200, reply `5`, 0.592700 s | PASS |
| I04 | Valid `read_file` result for synthetic_config.py containing `SYNTHETIC_PORT = 4321` | HTTP 200, reply `SYNTHETIC_PORT is set to 4321.`, 1.112471 s | PASS |
| I05 | Unknown field `extra` | HTTP 422, `validation_error`, extra inputs rejected | PASS |
| I06 | 4001-character message | HTTP 422, `validation_error`, maximum 4000 reported | PASS |
| I07 | Body exceeding 262144 bytes | HTTP 413, `payload_too_large`, `Request body exceeds 262144 bytes.` | PASS |
| I08 | Context path `../outside.py` | HTTP 422, traversal segments rejected | PASS |
| I09 | GET nonexistent `/v1/not-a-route` | HTTP 404, `not_found` | PASS |
| F01 | Isolated settings: non-loopback URL; invalid timeout string | `ConfigError` for each, before connection | PASS |
| F02 | Isolated provider using deliberately absent model `rise-ms00-missing:verification`, actual local Ollama | HTTP 502, `llm_model_not_found` | PASS |
| F03 | Isolated provider using unavailable loopback endpoint `127.0.0.1:1` | HTTP 503, `llm_unavailable` | PASS |
| F04 | Mock transport raises `httpx.ReadTimeout` through current route/adapter | HTTP 504, `llm_timeout` | PASS — mapping via mock |
| F05 | Mock final model response contains invalid JSON | HTTP 502, `llm_bad_response`, `Ollama returned a malformed response.` | PASS — mapping via mock |
| F06–F08 | Existing extension tests for unreachable temporary server, stalled headers/body and malformed responses | Expected client errors asserted in passing suite A02 | PASS |

I01–I08 returned valid UUID request IDs matching `X-Request-ID`. F02–F05 also returned matching body/header IDs. Example I07 request ID: `ed1fb9bc-7b34-41d6-a78d-f182257c73ac`; F04: `e7cadc87-26ee-4005-86d6-eebe2945bf90`. Payload checks establish backend inference, not real GUI context extraction.

Model digest: `dae161e27b0e90dd1856c8bb3209201fd6736d8eb66298e75ed87571486f4364`. Initial `/api/ps` showed this model already loaded with context 8192. No model download was attempted.

### 5.3 Disconnect experiments

| ID | Method and actual result | Evidence label |
|---|---|---|
| D01 | Synthetic bounded request to CURRENT running non-streaming `/v1/chat`; client socket shut down/closed. `lsof` showed backend→Ollama connection still established 1.04, 3.08 and 7.13 s after disconnect; absent by 15.17 s. Client disconnected: YES. Backend handler stop: UNVERIFIED internally; upstream request remained outstanding. Ollama inference stop: UNVERIFIED from sockets alone. | **OBSERVED — limitation confirmed** |
| D02 | Isolated loopback process importing current route/adapter, test transport observing actual Ollama response; 45 s timeout, 256-token output limit. Client disconnected at epoch 1794864624.704864; final upstream response at 1794864637.0150669 reported `eval_count:256`, `eval_duration:12413551000`, `done_reason:length`. Client disconnected: YES. Backend request stopped on disconnect: NO. Ollama inference stopped on disconnect: NO. Test process terminated/reaped after completion; temporary files removed. | **OBSERVED — limitation confirmed in isolated reproduction** |

Client disconnect does not automatically stop the current Ollama generation. D02 completed an observed 256-token response 12.31 s after disconnect. This does not establish that all 256 tokens were generated after the disconnect instant: it is the final response's total token counter, and generation began shortly before disconnect. It is **not a general GPU cancellation latency measurement**. D01 proves retained upstream connection, not GPU activity or exact inference-stop time. No cancellation feature was implemented; observing this limitation completes a baseline observation, not MS-01 acceptance.

### 5.4 Performance evidence and limits

Synthetic arithmetic prompt (17 + 26), same local model/hardware above. P01 used running backend; P02 used unchanged adapter through a temporary observing HTTP transport, with a fresh provider for each of three samples. No application source changes. Values are seconds unless stated.

| ID / measurement | Sample 1 | Sample 2 | Sample 3 | Status |
|---|---:|---:|---:|---|
| P01 warm total backend request | 0.337501 | 0.224676 | 0.233369 | PASS — mean 0.265182 |
| P02 metadata lookup | 0.005201 | 0.007023 | 0.009273 | PASS — measured |
| P02 overflow probe | 0.020280 | 0.021946 | 0.020743 | PASS — measured |
| P02 token-count preflight | 0.079146 | 0.058723 | 0.062282 | PASS — mean 0.066717; 44 prompt tokens |
| P02 final generation HTTP duration | 0.159736 | 0.158727 | 0.160772 | PASS — mean 0.159745 |
| P02 total adapter duration | 0.265534 | 0.248558 | 0.255985 | PASS — measured |
| P02 native generation duration (`eval_duration`) | 0.095088 | 0.096912 | 0.097024 | PASS — native counter |
| P02 output tokens / throughput | 3 / 31.55 tokens/s | 3 / 30.96 tokens/s | 3 / 30.92 tokens/s | PASS — short-response samples only |

Fresh providers repeat metadata/probe work; normal cached-provider requests need not. These short, warm runs are not sustained-throughput or general answer-quality benchmarks.

Cold latency: NOT YET TESTED in this execution; model was loaded and was not unloaded. An earlier session observation reported 4.7384 s with `/api/ps` initially empty; retain as earlier single-sample evidence only, not a controlled cold/warm benchmark. Verification method: observe a naturally unloaded model, establish `/api/ps` precondition, then time the first identical synthetic request without disrupting shared services.

Backend time-to-first-generated-token: UNVERIFIED, not observable through the current whole-response API (`stream:false`). An earlier direct Ollama streaming diagnostic observed first content at 3.2644 s and completion at 5.2539 s with 2.9308 s reported load duration; this is a different path and does not verify backend/extension TTFT. Direct model diagnostics or isolated transport-level observation can measure model timing; backend/extension user-visible TTFT requires the future streaming path and its own milestone verification. No MS-00 criterion is changed or marked passed by these observations.

### 5.5 Security and repository evidence

| ID | Check / actual result | Status / evidence scope |
|---|---|---|
| SEC01 | Executed URL/configuration tests reject non-loopback endpoints | PASS — tested and statically inspected |
| SEC02 | `lsof` observed backend on `127.0.0.1:8765`, Ollama on `127.0.0.1:11434`; application only supplies a default bind | **OBSERVED — loopback listener, not enforced** |
| SEC03 | Extension redirect refusal test passed; client uses `redirect:error` | PASS — tested and inspected |
| SEC04 | Existing backend proxy bypass test passed; adapter uses `trust_env=False` | PASS — tested and inspected |
| SEC05–SEC06 | Protected-name/private-key, traversal, symlink, race and FIFO tests passed on macOS synthetic fixtures | PASS — tested policy only; not complete secret detection/race elimination |
| SEC07 | Model output uses `textContent`; nonce CSP; existing webview tests passed | PASS — static inspection and synthetic tests, not GUI security certification |
| SEC08 | No application write/edit/shell APIs found; repository byte comparison unchanged during prior verification | PASS — static and integrity evidence |
| SEC09 | Local defaults and guarded inference paths; no cloud inference dependency found | PASS — static inspection only, not continuous traffic capture |
| SEC10 | Captured isolated missing-model/unavailable error logs contained codes and IDs; fake sentinel `MS00_FAKE_SENTINEL_9001` absent | **PASS — sampled error paths only** |
| SEC11 | Comprehensive runtime confidentiality across success/error/cancel, shared backend, extension host and Ollama | UNVERIFIED — continuous traffic and broader log evidence missing |

Existing limits remain: no backend authentication/TLS/Host enforcement, default-on editor context, filename/private-key-only secret detection, narrower editor-context policy than attachment policy, and documented filesystem-race risk. Only synthetic content was sent. No confidential workspace or external AI endpoint was used in live checks. No complete security or production-readiness claim is made.

Before documentation edits, canonical suites left repository bytes unchanged. Authorized changes are only this record and `docs/development-plan/00_MASTER_PLAN.md` (already untracked at start). Existing `.DS_Store` and other untracked development plans are preserved. Source, dependencies, lockfiles and application configuration remain unchanged. No services stopped/reconfigured, no GUI automation, no MS-01 work.

### 5.6 MS-00 acceptance, supplementary evidence and closure register

Owner rule: PASS requires every mandatory acceptance criterion verified; FAIL means a mandatory criterion failed; BLOCKED means mandatory verification remains incomplete. No conditional approval or silent deferral is permitted. Current result: **COMPLETE**, following independent Claude review PASS and owner closure approval (§5.10). No failing automated assertion is observed; absent cancellation is a confirmed current limitation, not a failed requirement to implement cancellation during MS-00.

| Required evidence / concern | Current classification | Remaining verification method / gate |
|---|---|---|
| Canonical Python/TypeScript suites, counts, command/commit/environment | Completed with evidence: A01/A02 | Final Claude review PASS and owner closure approval recorded in §5.10; no new test run claimed by this closure update |
| Real backend chat, context, attachment, invalid inputs and error mapping | Completed with evidence: S/I/F checks | GUI provenance remains separately classified in §5.7; final review/closure recorded in §5.10 |
| Current disconnect behavior | Completed baseline observation: D01/D02; direct shared-service GPU-stop timing UNVERIFIED | Observe shared request-correlated Ollama completion/cancellation telemetry if claiming exact stop time; do not infer it from client/socket closure |
| Token-count overhead | Completed measured baseline: P02 | Broader representative performance remains untested; do not claim it |
| Cold response latency — supplementary, not an original MS-00 gate | NON-BLOCKING for MS-00; still not yet tested under controlled cold conditions in latest execution; earlier single sample recorded | Natural unloaded-model timing may improve performance evidence, but is not required by MS-00 acceptance; do not unload shared service |
| Backend first-token timing — future streaming-path measurement | UNVERIFIED; not observable through current whole-response API; not an original MS-00 gate | Existing model-only diagnostic is separate; backend/extension TTFT belongs to streaming-path verification, not an added prerequisite to implement MS-01 |
| Real VS Code Extension Host smoke scenarios | Owner-reported observations recorded in §5.7; independent reproduction and runtime VSIX/build identity not established | Final review PASS and owner closure approved (§5.10); attribution limits remain. Oversized-context send rejection stays UNVERIFIED supplementary evidence, not an original MS-00 gate |
| Runtime confidentiality / no unexpected exfiltration (register row SEC11, §5.5) | **NON-BLOCKING for MS-00 — SEC11 remains UNVERIFIED, not passed.** Not comprehensively tested; SEC10 covers only two sampled error paths (evidence and limits unchanged) | Deferred to MS-02 (QG-06 log-capture sentinel test, execution required in MS-02). Optional broader traffic capture (extension host and Ollama, unrelated extension traffic separated) is not an original MS-00 criterion; running it before MS-01 would be a new owner-approved criterion. See rationale below. |
| Platform support / extension-host location (D-17) | Local workspace and local RISE Extension Host PID 78198 independently verified; owner-supplied loopback packet capture recorded in §5.8 | Direct client PID-to-TCP attribution NOT VERIFIED; no contrary remote execution evidence reported for target workspace. Other-platform support remains UNVERIFIED and is not claimed; local topology evidence does not certify Windows/Linux/Remote-SSH/containers |
| Section 4.2 source-reference verification | Completed independently reported Claude reference audit on baseline 97a3bf6; identified corrections applied and their presence verified (§5.9) | Final independent Claude review PASS and owner closure approval confirmed (§5.10); no audit counts or per-finding severity ratings invented |
| Security invariants and documentation accuracy | Baseline evidence and limitations retained; final review PASS and owner closure approval recorded (§5.10) | Broader runtime confidentiality remains UNVERIFIED; future MS-02/Enterprise verification and original safety gates are not completed by this closure |
| Independent Claude Code review / re-review | PASS — final independent Claude review confirmed by the project owner in the closure instruction (§5.10) | Historical §1.7 remains separate. Record only the supplied PASS; no additional findings, reviewer signature or review timestamp asserted |
| Baseline evidence recorded in repository | Evidence report recorded; project owner explicitly approved MS-00 closure (§5.10) | This documentation update records that approval and the authorized local-only closure commit |
| Final milestone decision | COMPLETE — project-owner closure approval following independent Claude PASS (§5.10) | No conditional approval; supplementary gaps remain accurately classified. MS-01 requires separate scope/owner authorization |

**Rationale for treating runtime confidentiality (SEC11) as non-blocking for MS-00** (independent Claude Code audit; project owner decision to record). SEC11 is an evidence-register row created in this record; it is not an original mandatory MS-00 acceptance criterion. The MS-00 acceptance text (`docs/development-plan/00_MASTER_PLAN.md:663`) contains no confidentiality or exfiltration criterion, and its security checks (:660) are isolated environment, no secret-bearing workspace, and mocked transports with no external network. The master plan's references that govern this item:
- `00_MASTER_PLAN.md:641` (DoD-Common 5): anything not exercised is marked **unverified**, not passed. SEC11 stays UNVERIFIED in §5.5, which satisfies this rule.
- `00_MASTER_PLAN.md:885` (QG-06): the log-capture sentinel test, to be **executed**, "exists from MS-02". Comprehensive log-capture verification across success, error, stream and cancel paths belongs to MS-02 (`00_MASTER_PLAN.md:699, 701`); stream and cancel paths do not exist before MS-01/MS-02.
- `00_MASTER_PLAN.md:899` (SI-07): "Holds by absence; **untested**" is the plan's own baseline state for no prompts, code or tokens in logs.

Absence of observed leakage is not treated as proof that leakage is impossible. SEC10 is sampled error-path evidence only; it is preserved as recorded. Historical status before closure: MS-00 was **BLOCKED** pending final independent review and owner approval. Those closure gates are now satisfied as recorded in §5.10; the SEC11 evidence classification itself is unchanged.

No original MS-00 requirement is waived. This register distinguishes original acceptance/review gates from supplementary or later-milestone measurements; an unverified supplementary item is not silently promoted to a new blocking criterion. Fresh-checkout, clean-stop and oversized-context send-rejection gaps remain UNVERIFIED (§3), and controlled cold latency remains untested as stated in §5.4. Their classification changes, not their evidence status. Original manual baseline evidence and security constraints are preserved; final independent review PASS and owner closure approval are recorded in §5.10 without promoting supplementary checks to completed tests.


### 5.7 Owner-reported manual GUI evidence — latest tests 2026-11-17

Evidence source: **owner-reported manual observations/screenshots**. The latest tests were performed on 2026-11-17; exact dates for earlier tests in this reported set were not supplied and are not assigned here. Current Git HEAD at this update: `97a3bf6` (`97a3bf6e773509375cfb5f07f9a23128fd0d30fb`). This HEAD is repository context, not proof of every test's runtime commit.

| Scenario | Result | Evidence source / limit |
|---|---|---|
| No-context chat | PASS | OWNER-REPORTED |
| Selected editor context | PASS | OWNER-REPORTED |
| Whole-file editor context | PASS | OWNER-REPORTED |
| Workspace attachment | PASS | OWNER-REPORTED |
| Attachment removal | PASS | OWNER-REPORTED |
| No-active-editor error | PASS | OWNER-REPORTED |
| Oversized context UI warning | PASS — warning only | OWNER-REPORTED; send rejection NOT VERIFIED |
| Protected `.env` attachment search filtering | PASS | OWNER-REPORTED; synthetic file |
| Tab switching preserves conversation | PASS | OWNER-REPORTED; tab switching only, not extension reload/re-resolution persistence |
| Backend unavailable error | PASS | OWNER-REPORTED |
| Backend connection restored | PASS | OWNER-REPORTED |
| Missing-model GUI error | PASS | OWNER-REPORTED |
| Missing-model API | PASS | OWNER-REPORTED |
| Temporary backend cleanup, port 8767 | PASS | OWNER-REPORTED |

Tracked application source is clean according to **owner-reported git status**. Runtime VSIX/extension-host identity is **not independently verified**. These observations were not all independently reproduced, and every test's runtime commit is not proven. The oversized-context warning does not establish that sending oversized context was rejected; the older historical rejection entry in §2 is not new verification of that behavior.

Historical scope of this GUI update: it recorded owner-reported results without itself closing review/approval gates or verifying the listed evidence gaps. Final MS-00 closure is recorded separately in §5.10. MS-01 has not been started.


### 5.8 D-17 owner-observed TCP evidence — 2026-11-17

Local workspace and local RISE Extension Host PID **78198** were independently verified in the preceding read-only investigation. The backend was listening on **127.0.0.1:8765**. The following additional evidence is recorded from the owner's supplied observations; this documentation update did not repeat the test or independently inspect a capture file. No inspectable capture artifact was found in the repository during this correction; the packet-capture observations below remain owner-reported, not independently verified.

| Observation | Recorded result | Evidence classification |
|---|---|---|
| Owner action | Owner sent one no-context message in RISE Assistant | OWNER-OBSERVED |
| TCP connection | `tcpdump` captured traffic between `127.0.0.1:64687` and `127.0.0.1:8765`, beginning at **13:11:32 Stockholm time** on 2026-11-17 | OWNER-REPORTED — packet-capture observation; not independently verified |
| Data exchange | TCP data exchanged in both directions | OWNER-REPORTED — packet-capture observation; not independently verified |
| Connection closure | Connection closed normally at **13:11:42 Stockholm time** | OWNER-REPORTED — packet-capture observation; not independently verified |
| GUI outcome | RISE Assistant displayed a successful response | OWNER-OBSERVED |
| Direct PID-to-connection attribution | Client process for source port `64687` was not established | NOT VERIFIED |

The owner's report describes a loopback TCP exchange; without an inspectable capture artifact, the packet details are not independently verified. `tcpdump` does not identify the client PID; this evidence must not be described as direct attribution to Extension Host PID 78198. The owner action and GUI response provide temporal context, not independent process attribution. The earlier no-connection sampling results are not reclassified as successful PID correlation. This owner-reported evidence alone is not the MS-00 closure decision; final closure is recorded separately in §5.10 and does not authorize MS-01.


### 5.9 Completed reference audit and existing independent findings

The completed, independently reported **Claude Section 4.2 reference audit** used source baseline **97a3bf6**. Its findings were relayed in the owner's correction instructions. This documentation reconciliation checked that the corrections below are present in the two existing development-plan files; it did not rerun the audit, tests or runtime investigations. No total audited-reference count, finding count, per-finding severity or final MS-00 review verdict was supplied with that reference-audit report; none is inferred from it. The subsequent final Claude PASS and owner approval are recorded separately in §5.10.

| Available independent finding | Severity as actually supplied | Disposition / existing correction verified |
|---|---|---|
| Incorrect Ollama streaming references | Not supplied | Applied: Master Plan adapter reference is `ollama.py:51-63,77,97-177`; UI plan streaming reference is `ollama.py:77` |
| Incorrect `/api/show` cache wording | Not supplied | Applied: window result cached after any non-404 response, with configured-window fallback; overflow probe separately cached only after verified rejection |
| Unsupported queue-wait wording | Not supplied | Applied: removed `(queue wait included)`; R-17 distinguishes whole-exchange timeout from unverified server-side queue contribution |
| Incomplete schema references | Not supplied | Applied: Master Plan request schema cites `schemas.py:6-8,33,66,70,92-96` |
| Incomplete README loopback reference | Not supplied | Applied: relevant Master Plan references cite `README.md:92-94` |
| Audited source baseline not explicit | Not supplied | Applied: both Master Plan and UI plan identify source baseline `97a3bf6` |
| SEC11 was being treated as a new mandatory MS-00 acceptance criterion | Not supplied | Existing independent Claude audit/owner decision is recorded in §5.6: NON-BLOCKING for MS-00; SEC11 remains UNVERIFIED, not passed; comprehensive MS-02 verification is not an MS-00 implementation requirement |

The historical one-Medium/four-Low C06 audit summary in §1.2 is preserved as history. Its finding details are unavailable here and those severity counts are not transferred to this MS-00 reference audit. The reference corrections above are recorded as applied; final independent review PASS and owner approval are separate decisions recorded in §5.10, not inferred from the reference audit.

**Historical pre-closure review handoff:** the earlier handoff required the reviewer to receive or assess the reference-audit findings and corrected-documentation disposition, owner-reported GUI/packet observations with provenance/runtime-build/PID limits, and original security/test evidence with sampling limits. At that time final review and owner approval had not been supplied. The owner has now confirmed final independent Claude PASS and approved closure (§5.10). Raw packet capture/screenshots were not independently inspected by this documentation reconciliation, and no runtime commit is retroactively proven for every manual test.

Original confidentiality constraints remain: SEC10 is PASS for sampled error paths only; SEC11's broader evidence is still incomplete and must not be described as a universal confidentiality guarantee. Independent review must judge the original scoped MS-00 requirements rather than require all future MS-02 tests or supplementary operational checks as new gates. MS-00 is **COMPLETE** following the final independent Claude PASS and explicit owner closure approval (§5.10). No conditional approval is recorded; MS-01 remains not started and requires separate authorization and resolution of its existing scope decisions.


### 5.10 MS-00 closure — COMPLETE (recorded 2026-11-18)

**Authority and provenance.** The project owner explicitly stated in the closure instruction: “The project owner has approved MS-00 closure following the independent Claude review (PASS).” The same instruction authorizes consistent documentation updates and one **LOCAL** Git commit, with no push, remote synchronization or MS-01 work. This records the supplied final review verdict and the owner's actual approval; it does not claim that Codex performed the independent review. The review's exact timestamp, signature and additional per-finding details were not supplied and are not invented. The date above is the date this closure was recorded.

| Closure item | Final disposition / evidence |
|---|---|
| Existing Python and TypeScript baseline suites | COMPLETE — A01/A02 retain their exact executed commands, environment, baseline SHA and 122/121 pass counts (§5.1); no new execution is asserted here |
| Section 4.2 reference audit and corrections | COMPLETE — audit/corrections in §5.9; SI-07 citation corrected to Master Plan line 899; no invented audit totals |
| Real-model/manual baseline scenarios | Evidence recorded in §§5.2/5.7 with existing execution versus OWNER-REPORTED classifications retained; runtime-build attribution is not retroactively proven |
| Disconnect, token-count overhead and extension-host observations | Baseline observations recorded in §§5.3/5.4/5.8; continuation after disconnect and PID/capture limits remain documented |
| Independent Claude Code final review | PASS — confirmed by the project owner in the closure instruction |
| Project-owner final milestone decision | APPROVED — explicit MS-00 closure approval and authorization to record it in this repository |
| Final MS-00 status | **COMPLETE** — original baseline milestone closed; no conditional approval or silent deferral of a mandatory criterion |
| MS-01 / later milestones | NOT STARTED by this task; no later capability, release or deployment approval is implied |

**Preserved limits and deferred work.** Fresh-checkout/clean-stop validation, oversized-context send rejection and other supplementary GUI edge cases remain UNVERIFIED where recorded. Controlled cold latency is not newly measured; backend TTFT remains unobservable through the current whole-response API. SEC10 remains sampled error-path evidence only; SEC11 remains UNVERIFIED and non-blocking for the original MS-00 scope, with future MS-02 log-capture verification still required. Packet-capture details remain OWNER-REPORTED without an inspectable artifact, and direct client PID attribution remains NOT VERIFIED. Other-platform support, comprehensive confidentiality, production readiness and Enterprise security gates are not established by milestone closure.

**Next-step boundary.** MS-00 completion satisfies only the MS-00 dependency of later work. The existing C-09/MS-01 streaming conflict still requires an explicit owner decision, and any next milestone requires its own approved scope/contract and authorization. Do not begin MS-01 as part of this closure.
