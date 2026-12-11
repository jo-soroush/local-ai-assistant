# Verification record

> **Current team-development reference (2026-12-10):** See [Section 13](#13-team-development-baseline-reconciliation--2026-12-10) for the active card-based evidence mapping and remaining release obligations. The original record below is preserved as historical evidence, not a current authorization or new test result.

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [§11](#11-c07ms-01-closure-2026-11-27).

**Closure authority:** [§11](#11-c07ms-01-closure-2026-11-27) records the owner-reported final independent PASS and owner closure; §§6–10 retain earlier acceptance, BLOCKED assessments and correction evidence in their original historical scope.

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


## 6. C07/MS-01 owner acceptance (2026-11-27)

**Authority and disposition — OWNER-REPORTED.** In the owner’s “RISE — MS-01 Documentation Status Update” instruction, the project owner explicitly confirmed MS-01 completion and acceptance on **2026-11-27**. C07/MS-01 is recorded as **COMPLETE — OWNER-ACCEPTED** on that authority. This is the supplied milestone decision, not a new Codex test result, independent Claude verdict, waiver of criteria or RISE organizational approval. MS-00 remains closed under §5.10. MS-02 and all later milestones are not started or authorized by this decision.

**Repository and records inspected.** HEAD at this documentation update is `15a4509d158233386e3e8f826fd3742be45b99d7`. The [frozen contract](tasks/C07_TASK_CONTRACT.md), committed in `4db3982`, records the owner’s bounded C-09 streaming/cancellation authorization. Implementation and evidence were committed in `faa848b`; the [implementation evidence](tasks/C07_EVIDENCE.md), [snapshot chronology](tasks/C07_SNAPSHOT.md) and [GUI-08 verification](tasks/C07_GUI08_LENGTH_VERIFICATION.md) retain their original results and attribution limits. Source inspection confirms the stream route, provider interface, extension parser/lifecycle and Stop UI exist; no application tests or runtime measurements were rerun for this update.

**Review/approval provenance.** C07 evidence records owner-confirmed independent Claude PASS for isolated B1 inference-task cancellation and B2 interruption/recovery at the compiled-client/lifecycle-helper boundary, plus scoped B3 and preservation approvals. Those are OWNER_REPORTED scoped verdicts. No separate final full-C07 Claude review report was located in the inspected repository records; the current owner instruction supplies acceptance, not a newly asserted final Claude PASS. Earlier OPEN, NOT STARTED and uncommitted summaries in retained records describe their earlier state and do not replace this dated owner decision.

**Mandatory criteria versus available evidence.** The [Master Plan MS-01 criteria](development-plan/00_MASTER_PLAN.md#ms-01--streaming-and-cancellation) and frozen contract remain unchanged. Owner acceptance is recorded separately from whether each criterion is evidenced:

| Original requirement / boundary | Available evidence and unresolved conflict |
|---|---|
| Visible streaming/Stop, every required manual run and 100% defined fault cases reaching one terminal state | Automated and compiled-client results plus owner-reported GUI observations cover bounded cases. Full B2 GUI behavior, real C07 GUI-08 cutoff display, GUI-07 refusal, repeated Stop/double-Send subcases and missing numerical GUI timings remain UNVERIFIED where recorded. Acceptance does not establish complete mandatory manual/fault coverage. |
| DoD-Common independent code/security/architecture review and final approval | The owner decision is supplied; scoped review verdicts are recorded. Repository evidence does not establish a separate final full-C07 review covering all mandatory criteria. This evidence gap is not silently marked PASS or waived. |
| Upstream cancellation observation and timing | B1 records isolated Ollama 0.40.4 inference-task cancellation/release with approximately ≤102 ms/≤207 ms single-sample log bounds. Exact physical GPU kernel-end timing and shared-instance inference termination remain UNVERIFIED; task release is not a universal GPU-stop guarantee. |
| Baseline regression and committed contract | Historical suite results and corrections remain in C07 evidence; the contract commit exists. No new all-tests PASS, runtime-build identity or complete acceptance-matrix verification is inferred from commits or owner acceptance. |

The owner-accepted milestone status and these unresolved evidence requirements are both retained for independent review; no missing result is upgraded, criterion rewritten or undocumented risk acceptance inferred. Broader logging/readiness/admission work, other-platform support, remote deployment and Enterprise gates remain outside this acceptance.


## 7. Personal ownership and roadmap decisions

**Authority — OWNER-REPORTED:** In “OWNER GO — Correct Project Ownership and Organizational Status”, the owner identifies this as an independently developed, personally owned Local AI Coding Assistant, not an official RISE project, product, sponsored initiative or organizationally approved effort, and distinct from the separate Personal AI Coding Agent project. The owner has final personal-roadmap authority, adopts the [Master Plan](development-plan/00_MASTER_PLAN.md) as the working development roadmap and makes CI/MS-CI mandatory for V1 completion. Runner placement and individual implementation tasks still require owner decisions; no new milestone is started by this documentation correction.

RISE infrastructure and organizational policy have not been adopted for personal development. RISE-specific adoption/deployment approvals are conditional future requirements, additional to the unchanged local-first/no-cloud-AI architecture, file security, explicit modification approval, tests and safety gates. Existing RISE-branded names remain pending a separate naming decision. This clarification does not alter earlier test results, MS-00 closure, the MS-01 owner-acceptance record or its UNVERIFIED limits, and does not assert CI implementation or RISE approval. Historical organizational language above is retained as dated provenance, not current ownership authority.


## 8. MS-01 closure preparation

**Current disposition.** Implementation completed/committed (`faa848b`); owner acceptance recorded on 2026-11-27 (§6). Scoped independent B1/B2 and documentation/preservation review attributions remain OWNER_REPORTED. The complete final C07 independent code/security/architecture review is mandatory and no final full-C07 verdict is invented. Mandatory GUI/manual verification remains incomplete; owner acceptance alone is not policy-compliant closure.

The owner authorized preparation of the separate [PROPOSED closure amendment](tasks/C07_CLOSURE_AMENDMENT_PROPOSED.md), not its approval. It enumerates missing manual GUI subchecks G01–G11 and proposes moving only those checks to MS-11 before V1 closure, any pilot or organizational deployment. Until explicitly approved, original MS-01 closure requirements remain in force. Completed applicable evidence is retained without gratuitous reruns; unperformed checks remain UNVERIFIED, inability to execute required checks is BLOCKED, and no security protection or final independent review is waived. No additional GUI testing, application test run, source change, service operation or new milestone is performed by this documentation task.

**Audit provenance limitation.** The owner references two latest independent Claude audit reports and finding IDs B-2, B-3 and B-7…B-12. Neither report was available in the inspected repository records at preparation. Their paths/text were requested from the owner; no exact B-number disposition or claim that both reports are fully resolved can be attested without those inputs. Directly observed documentation contradictions can be corrected separately without inventing reviewer findings. B-1 (roadmap adopted) and B-5 (CI mandatory for V1) remain owner decisions; B-6 does not authorize weakening any tests or requirements.

Historical records above and the frozen C07 contract remain unchanged in meaning and result. Employment/IP and rights-holder safeguards apply independently of any future RISE adoption. Owner authority over personal development does not decide publication, third-party rights or organizational acceptance. RISE-branded identifiers remain unchanged. The durable private recovery set and validation identities are recorded in the consolidation handoff and migration record. Next gate: independent read-only review of the final documentation diff and complete final C07 code/security/architecture, followed by explicit owner decisions; no compliant MS-01 closure, pilot or next milestone is declared here.


## 9. Approved MS-01 criteria revision and final review

**Owner decisions and attribution.** In “OWNER GO — Final Documentation Corrections and MS-01 Closure”, the owner explicitly approves `C07-REV-GUI-01` as an Engineering Policy §4.1 criteria revision. G01–G11 transfer from applicable MS-01 manual acceptance to mandatory MS-11/V1 release verification; they remain UNVERIFIED until executed, and V1 cannot close without recorded results. This does not waive security, automated tests or independent review, change the frozen contract, undo MS-00 closure, authorize publication, or start MS-02/any later milestone. Owner acceptance of C07/MS-01 remains the decision recorded for 2026-11-27; no new acceptance date is invented.

**Claude final C07 code/security/architecture review — OWNER_REPORTED.** The owner reports that the complete final review found **no Critical, High or Medium code findings**, and identified **a Low automated-test gap**. Its original verdict was **BLOCKED before the owner-approved criteria revision**. That verdict is preserved, not retroactively changed to PASS. No finding ID, exact Low scenario/criterion/disposition, reviewer timestamp, standalone report path or reviewed snapshot identity was supplied with this instruction; those details are not fabricated. The review is recorded as completed on owner authority, not as a new Codex independent audit or test run.

**Recorded execution evidence retained.** [C07 evidence](tasks/C07_EVIDENCE.md) records the final full-suite run as Python **156 passed** (one existing warning), TypeScript **137 passed**, and typecheck exit 0; prior failed attempts and subsequent correction/recheck results remain historical. Real provider/SSE/compiled-client incremental and cutoff samples, owner-reported GUI observations, isolated B1 inference-task cancellation and B2 interruption/recovery retain their original methods and boundaries. B1's approximately ≤102 ms task-cancel/≤207 ms slot-release observations are single-sample log bounds, not exact GPU kernel-end timing or shared-instance guarantees. No test or GUI check is rerun here, and suite pass counts do not prove coverage of a missing automated case.

**Revised applicable criteria.** The [approved amendment](tasks/C07_CLOSURE_AMENDMENT_PROPOSED.md#revised-applicable-ms-01-criteria-and-evidence) defines R1–R7 and preserves the full original proposal/history. Only G01–G11 change stage. The Master Plan V1 verification table and MS-11 acceptance explicitly require every transferred ID; CAP-12 outstanding accessibility verification is MS-11/G10 only. The original contract hash remains `81e81e3afba972aed0e0b0257b53f006ef0a871ccf217e88cb7a3b9331ab329e`.

| Revised closure condition | Current disposition |
|---|---|
| Implementation/contract, bounded protocol/legacy/security behavior and existing regression evidence | Recorded in committed contract/implementation and historical C07 evidence; no new execution or universal guarantee inferred. |
| Actual upstream cancellation observation | YES within the recorded isolated B1 sample; exact GPU/shared-instance outcomes remain UNVERIFIED. |
| Independent final C07 code/security/architecture review | Completed as OWNER_REPORTED; no Critical/High/Medium code findings reported. Original pre-revision BLOCKED verdict retained; no post-revision Claude PASS invented. |
| Unchanged mandatory automated cases and Low automated-test gap | **BLOCKED on evidence reconciliation:** the exact Low scenario and its disposition were not supplied. Without knowing whether it concerns an original mandatory case or optional extra coverage, current records cannot establish every unwaived automated requirement is supported. Low severity is not an automated-test waiver. The owner was asked for this finding/report. |
| G01–G11 manual checks | Transferred by explicit approval, **UNVERIFIED mandatory MS-11/V1 requirements**, not current outstanding MS-01 manual closure conditions and not PASS. |
| Owner acceptance and policy-compliant closure | Acceptance on 2026-11-27 is recorded. **Policy-compliant closure is not declared** while the automated-evidence reconciliation above remains incomplete. If the gap is nonmandatory, record that evidence-backed disposition; if it is mandatory, it must be addressed under separate owner-authorized correction/testing, not silently transferred or waived. |

The remaining blocker is the Low automated-test finding's exact scope/disposition against unchanged R3 requirements, not the approved GUI transfer and not an absence of any reported final review. The final independent read-only verification should assess this complete documentation change set and review/evidence reconciliation under R1–R7. The amendment is included as a new-file addition in the complete review diff; it remains Git-untracked until a later authorized index operation because this task explicitly prohibits staging. The untracked cards draft and its durable private recovery history remain protected.

## 10. MS-01 automated regression gap correction (2026-11-27)

**Authority and scope.** The owner's “Codex — Final MS-01 Automated Test Gap” instruction identifies the mandatory missing regression as cancellation of an active streaming request when the chat view is replaced or disposed. It authorizes the smallest test-only correction in [sidebar-wiring.test.ts](../vscode-extension/src/test/sidebar-wiring.test.ts) and this actual-results record. No reviewer finding ID was supplied; none is invented. This resolves the earlier uncertainty about the gap's scope, not the historical truth of §9 or Claude's original BLOCKED verdict.

**AUTOMATED evidence.** The existing fake fetch now records chat `init.signal`. Two parameterized cases run real extension/provider/lifecycle/stream code against the existing fake VS Code host and a controlled SSE body. Each establishes receipt of a start and token while the signal is not aborted, then checks that replacement or disposal aborts the original fetch signal. Disposal is checked before resolving another view; replacement is checked while the old view is still undisposed. The replacement completes a fresh request on a distinct signal. The fake transport deliberately ignores abort and subsequently emits an old token and done event: neither view receives those stale events and the replacement retains exactly its single completed terminal result. This tests host wiring and abort propagation, not a real VS Code GUI or provider/GPU cancellation.

| Command / cwd: `vscode-extension/` | Actual result |
|---|---|
| First `npm run typecheck` | Exit 1: TS2353 in the new test helper's event parameter type for `text`/`finish_reason`; test-only typing corrected. No production defect or change. |
| Final `npm run typecheck` | Exit 0 (`tsc -p ./ --noEmit`). |
| `npm test` | Exit 0; compilation succeeded; **139 passed, 0 failed, 0 cancelled, 0 skipped, 0 todo**, including both new replacement/disposal cases. Runner duration: 2218.661583 ms. |

Environment: Node `v24.19.0`, npm `11.17.0`, existing dependencies. Shell startup reported `pyenv: cannot rehash: /Users/jo.soroush/.pyenv/shims isn't writable`; this did not prevent the final TypeScript checks. No permissions, dependencies or configuration were changed. Backend tests were not rerun for this TypeScript test-only correction. No manual GUI testing, Backend/Ollama operation, packaging or installation occurred; the existing suite uses synthetic fixtures and isolated local test servers.

**Snapshot and disposition.** HEAD remains `15a4509d158233386e3e8f826fd3742be45b99d7`, with the pre-existing documentation change set preserved. Changed in this correction only: the test file above and `docs/VERIFICATION.md`. Test source SHA256: `7ac7ca2630852dcf782c16380bad5d74daf27e44070867decbaeb034b8f95a7c`. Test coverage and execution are verified by the commands above; **READY FOR INDEPENDENT CLAUDE REVIEW**, not a new independent PASS or policy-compliant milestone closure. The owner’s 2026-11-27 acceptance, frozen C07 contract, approved amendment, all G01–G11 MS-11/V1 obligations, Master Plan, architecture and untracked cards/recovery history are unchanged. No production code, staging, commit, push or MS-02 work is included.

## 11. C07/MS-01 closure (2026-11-27)

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** Authority: the owner's “OWNER GO — Close MS-01 and Commit Final Changes” instruction. The owner reports that Claude's final independent code/security/architecture review returned **PASS** and confirmed that no mandatory MS-01 criterion remains unmet under approved `C07-REV-GUI-01`. This final review verdict is **OWNER_REPORTED**; no standalone report identity, reviewer timestamp or finding ID is invented. The owner explicitly authorizes final closure and one local commit of the verified documentation and C07 regression changes.

**Supersession and evidence.** The final PASS and owner closure supersede the earlier BLOCKED/pending dispositions in §§6–10 and the amendment's approval-stage evidence assessment. Those original reviews, failed attempts, criteria and results remain historical evidence; their original verdicts are not retroactively relabelled. The frozen C07 contract remains unchanged, SHA256 `81e81e3afba972aed0e0b0257b53f006ef0a871ccf217e88cb7a3b9331ab329e`. The [approved amendment](tasks/C07_CLOSURE_AMENDMENT_PROPOSED.md) retains its filename, approved status, R1–R7 criteria and original proposal.

| Revised applicable criterion | Closure support and retained boundary |
|---|---|
| R1 — committed bounded contract, legacy compatibility, architecture/security | Contract `4db3982`, implementation `faa848b`, original C07 evidence and owner-reported final independent PASS. |
| R2 — streaming, terminal/lifecycle/Stop/stale suppression and cleanup | Existing protocol/compiled-client evidence plus the active replacement/disposal regressions in §10; final independent PASS reported. No actual GUI execution is inferred. |
| R3 — unchanged mandatory automated checks | Historical Python 156 passed (one existing warning); §10 records successful typecheck and 139 TypeScript tests, including the formerly missing mandatory regression. Final independent review confirms no mandatory criterion remains unmet. No backend rerun or unperformed test PASS is asserted. |
| R4 — upstream cancellation observation | Recorded isolated B1 inference-task cancellation/release, approximately ≤102 ms/≤207 ms log bounds. Exact GPU kernel-end timing and shared-instance termination remain UNVERIFIED; closure adds no universal guarantee. |
| R5 — final independent review | Claude final PASS, explicitly confirmed by the owner after the automated correction; supersedes the earlier BLOCKED verdict for current disposition only. |
| R6 — evidence, limits and owner decision | Existing C07 evidence/snapshot, §§6–10 and this explicit closure decision; MS-00 closure and original security/review controls preserved. |
| R7 — G01–G11 transfer | Approved transfer to mandatory MS-11/V1 verification; every check remains UNVERIFIED. See §12 and the Master Plan V1 verification table/MS-11 acceptance. |

No additional application or GUI tests were run for this closure documentation. G01–G11 require recorded results before MS-11/V1 closure, any pilot or organizational deployment; V1 cannot close without them. Other limitations remain unchanged. This is the owner's independent personal project, not an official RISE project. The Master Plan remains owner-adopted and CI mandatory for V1. No MS-02/later development, publication, pilot, deployment or push is authorized by closure.

## 12. Pending G01–G11 manual GUI execution

**Status: all G01–G11 UNVERIFIED.** The [authoritative checklist](tasks/C07_CLOSURE_AMENDMENT_PROPOSED.md#exhaustive-pending-manual-gui-subchecks-in-the-inspected-records) defines the exact outstanding subchecks and preserves already reported observations. This guide explains execution and recording; it does not change the approved requirements or authorize service disruption. Run these at the mandatory MS-11/V1 verification gate before V1 closure, any pilot or organizational deployment. No GUI testing is performed by this closure task.

**Preparation.** Follow [Main README setup and F5 instructions](../README.md) to compile the identified source and open an Extension Development Host. Use a synthetic sample workspace and prompts, record extension source/package identity and backend/model/version, and use only authorized loopback services. For faults/cutoff use a separately controlled, owner-authorized isolated test setup; do not stop shared Backend/Ollama or alter production security checks. If a required scenario cannot be exercised safely or lacks a reproducible fixture, record it BLOCKED rather than simulating a GUI PASS or treating a helper test as GUI evidence.

For G01–G09, use the matching GUI-01…GUI-09 actions in the [original real Extension Host execution checklist](tasks/C07_EVIDENCE.md#owner-manual-real-extension-host-checklist--all-unverified), narrowed to the missing subchecks in the authoritative G list. The original checklist's blanket UNVERIFIED heading and later observations remain historical; none of those observations completes the transferred checks automatically.

| Check | Execution and expected behavior |
|---|---|
| G01 | Send a harmless streaming prompt; confirm visible incremental text, final Completed, Send enabled and Stop hidden. Record send-to-first-visible-text and total times. |
| G02 | Separately select synthetic code, use a whole file without selection, and attach a permitted synthetic file; verify each intended input is used and the response streams. Record each variant separately. |
| G03 | Stop a long response, repeat Stop if available, and exercise harmless inactive Stop. Partial text stays Stopped, no late text appears, Send recovers; record click-to-visible-Stopped time. |
| G04 | Attempt double Send via button/shortcut during generation; verify one request/reply with no overlap or mixed text. |
| G05 | Hide/show during generation, then wait for completion; verify ordered text without duplicates and correct final controls/status. |
| G06 | In isolated fixtures, exercise every interruption/error/malformed/idle case enumerated in G06, including midstream backend and Ollama interruption. Each yields exactly one persistent Failed outcome, labelled partial text, restored Send and successful valid follow-up; record actual idle timeout elapsed. |
| G07 | With context requested and no valid active editor, trigger local refusal, then retry with valid synthetic context; verify stable Failed, no stuck busy state and recovery. |
| G08 | Compare normal completion with actual provider `length` cutoff in the identified C07 GUI; verify text/marker distinction, Completed and usable controls. Transport-only cutoff evidence is insufficient. |
| G09 | During a stream, execute the outstanding close/replace/reopen variants from G09; verify stale text never reaches the new view and the new view is idle with Send usable. Automated §10 results do not replace this GUI check. |
| G10 | Navigate the composer, Send and available Stop controls with keyboard/Tab/Shift+Tab; check operation and visible focus. Repeat in light/dark themes and a narrow sidebar; verify text/controls remain readable and usable. Record each basic accessibility variant; broader MS-11 accessibility requirements remain. |
| G11 | Under separate owner authorization, measure first-visible-token time with/without precheck using isolated synthetic diagnostics and the same identified model/input/configuration. Record measurement boundaries and the comparison. Never bypass production context/window/overflow protections; unavailable safe comparison is BLOCKED pending an explicit owner decision. |

**Record results here.** Add a dated G01–G11 execution addendum to `docs/VERIFICATION.md`, linking any authorized evidence artifacts from the addendum. For every variant record G/GUI ID, observer/date, source commit plus dirty/build/package identity, backend/model/version and relevant settings, synthetic input, action/fault fixture, expected versus actual result, requested numerical timings and PASS/FAIL/UNVERIFIED/BLOCKED. Include request/case correlation and evidence references without secrets or confidential payloads. Preserve prior records and failed attempts. Unexecuted variants remain UNVERIFIED; unavailable required evidence blocks the release gate. Independent review and owner acceptance are still required for MS-11/V1.

## 13. Team development baseline reconciliation — 2026-12-10

**Status: DOCUMENTATION RECONCILIATION ONLY — pending independent review.** This addendum records the transition from the historical personal-prototype milestones to the planned team-development baseline. It is not a new verification execution, implementation authorization, card acceptance, organizational approval or release decision. Sections 1–12, including earlier decisions, failed attempts, exact results, source references and closure criteria, remain unchanged. Historical path/line references identify the documents as they existed at the time; they are not instructions to restore superseded planning files.

### 13.1 Current planning authorities and provenance

The existing product is the starting point for the planned RISE team work; no greenfield rebuild or transfer of ownership is inferred. The reported team agreement covers the 37-card decomposition (35 first-release executable cards and two later cards) and the agreed authentication/clock-skew direction. Exact revised-document acceptance, installation paths, repository compatibility and replacement Harness review remain pending. All new cards are PLANNED. Prior milestone closure does not authorize them.

| Planning input inspected for this addendum | Revision | SHA-256 of available input |
|---|---|---|
| `RISE_MASTER_PLAN_v4.md` | v4 | `d3aa098e79cd9ce23eb6178e9b6681e1218bca87cfea99096882247892d25745` |
| `RISE_DEVELOPMENT_CARDS_v3.md` | v3 | `915142a53c959b27c84220f8adfb55e0c2bec739ac95236d35d94c391503dd6b` |
| `RISE_TEAM_API_V1_v3.md` | Team API v1, revision v3 | `3c07db5e14fd8471485cae729f67c62691488796fb2ebccfa8b8946e8210a66e` |

Master Plan §§2, 8, 10–15, Development Cards common Definition of Done and card-specific requirements, and the proposed Team API v1 revision v3 govern the new planning references subject to acceptance. The API revision does not change frozen legacy/C07 interfaces. Refer to these exact revisions by filename and hash until canonical repository paths have been reconciled. The rebuilt [architecture](ARCHITECTURE.md) and [limitations](LIMITATIONS.md) describe the reported baseline and target separately; technical designs are not evidence. Keep the existing effective security and engineering controls until accepted replacements exist.

### 13.2 Preserved evidence and current status

| Evidence / capability | Disposition at this update | Source / boundary |
|---|---|---|
| MS-00 baseline | CLOSED historically; no new execution | §5.10, original snapshot and owner-reported independent PASS |
| C07/MS-01 | CLOSED historically under C07-REV-GUI-01 | §11, frozen contract and owner-reported final independent PASS; original BLOCKED decisions retained in §§6–10 |
| Python regression | 156 passed historically, one existing warning | §11 R3; not rerun by the TypeScript-only correction in §10 |
| TypeScript regression / typecheck | 139 passed, typecheck exit 0 historically | §10; replacement/disposal regression evidence at fake-host boundary, not real GUI |
| Legacy non-streaming disconnect | Continued upstream generation observed in isolated baseline | §5.3 D01/D02; no claim of general inference-stop latency |
| C07 upstream cancellation | Isolated B1 task-cancel/release evidence retained | §11 R4; approximately ≤102 ms/≤207 ms single-sample log bounds, exact GPU termination and shared-instance behavior UNVERIFIED |
| Runtime confidentiality | SEC10 sampled error-path PASS; SEC11 comprehensive coverage UNVERIFIED | §§5.5–5.6; historical MS-00 non-blocking classification does not waive first-release security or diagnostics evidence |
| Fresh checkout / clean stop / supplementary GUI gaps | Historical unverified items retained | §§3, 5.6; evaluate applicable new operational/platform/GUI criteria without declaring historical gaps resolved |
| Controlled cold latency and full-path first-visible-token timings | Not established by historical warm/model-only timing | §§5.4, 12; measure at specified boundaries on qualifying build |
| G01–G11 | All UNVERIFIED | §12 and approved C07 amendment; mandatory final T25/T27 evidence |
| Team API, auth, policy, sessions, Agent, manual edits, readiness, CI and actual GX10 deployment | Planned or partial according to Master Plan §2; no new product acceptance | Source inspection and applicable card execution pending |

Do not sum counts across snapshots or combine contributor tests with historical runs. The latest local repository HEAD, dirty state, installed extension identity, current test inventory and actual product state have not been independently re-established by this addendum. The earlier baseline's owner approval and review attribution remain as recorded, not newly reproduced.

### 13.3 Additional reported inputs — not new execution evidence

The following are recorded from Master Plan v4 §§2.1, 11.1–11.3. This addendum does not independently rerun or verify the underlying prototype, notebooks or contributor experiments.

| Input | Reported observation | Acceptance limit / follow-up |
|---|---|---|
| Sahar's separate `prototypeRiSE`, commit `2f7e179` | Six of seven original scenarios passed with loopback fake-model backend; Selected Code failed twice, saved and unsaved. Isolated diagnostic reproduced missing editor context when `activeTextEditor` was undefined. | Separate prototype, not product authentication/security acceptance. Focus loss remains plausible, not verified cause. T04/T07a/T07b/T03a/T03b preserve shared-product context and require own evidence. |
| Philip's Windows tests | Python 3.14 / Node 26 / PowerShell; 156/156 backend passed, 137/139 extension passed with Developer Mode; two reported POSIX-specific setups. Without Developer Mode, symlink EPERM and suite-load failure reported (96 tests ran, 8 failed). | Contributor-reported; D-17, T04/T24/T25 require supported-platform security equivalence, documented truly platform-only skips and qualifying GUI evidence. F5 issue and terminal alternative remain to verify; no complete Windows or Linux acceptance. |
| Ollama context-overflow reports | Sahar reproduced newer overflow format; reported opt-in real-model test not run. Philip reported remaining 502 `llm_bad_response` with probe-only fix, `num_ctx=1024` and 6,985-character file context. | T06 full four-path correction and regression pending: stream, probe, count, non-streaming; unrelated HTTP 400 controls and actual supported model behavior required. No fabricated token count. |
| Philip's four research notebooks | Master Plan records reviewed stored results, v4 primary research baseline, v1–v3 historical. v4 Test 1: gpt-oss:20b 9/10 short and 4/10 long; qwen3:14b 7/10 short and 4/10 long. One run per task/model, 40 runs total. | Synthetic research, not product or actual RISE acceptance. Small samples and differing suites/configurations do not select a final model. T14a/T14b approved scoring, repeat conditions, thresholds, finite limits and profile evidence pending; D-10/D-11 open. |

### 13.4 Active evidence mapping — no change to criteria or dependencies

This index identifies where outstanding evidence belongs under the new roadmap. It is not a replacement card list, new acceptance criterion or work authorization. Card-specific requirements, common Definition of Done, cross-cutting invariants and applicable evidence tiers remain authoritative.

| Verification area | Planned evidence location | Current disposition |
|---|---|---|
| Pinned shared contracts and frozen legacy/C07 compatibility | T01, T06, T24 | Current source and fixture reconciliation pending; preserve historical contract |
| CI, dependency audit and safe build/test artifacts | T02, T24, T27 | GitLab CI and approved runner evidence pending D-18/D-24 |
| Structured diagnostics, confidentiality, fault localization and safe correlation | T03a/T03b, T24 | L-01–L-09 and QG-06 evidence pending; sampled historical log evidence not comprehensive |
| Protected context, session/history and read-only tools | T04/T05/T12a/T12b/T13/T28, T24 | Existing behavior to preserve; new contract and security regression pending |
| Authentication, project policy, secure transport and admission | T07a/T07b/T08a/T08b/T09/T10, T23/T24 | D-22 approval and applicable decisions/gates required; no authorized remote use inferred |
| Provider compatibility, evaluation and measured limits | T06/T11a/T11b/T14a/T14b, T23/T24 | Actual RISE access, required profile evaluation and D-10/D-11 decisions pending |
| Structured read-only Agent lifecycle and activity | T15a/T15b/T16/T17/T18, T23/T24 | G-AGENT and applicable evaluated limits/policy required before model-initiated activation |
| Manual proposal, diff, guarded apply and undo | T19/T20/T21/T22, T24 | G-WRITE required before actual Apply implementation; refusing stub is not write permission |
| Actual RISE isolation, concurrency, capacity and upstream cancellation | T23, T26 | G-MULTIUSER evidence and actual target tests pending; seven submissions provisional, fail-fast until approved queue; no GPU/worker capacity assumed |
| Exact historical manual GUI obligations | T25, T27 | G01–G11 UNVERIFIED; final qualifying build and exact variants required |
| Fresh setup, deployment and rollback | T26, T27 | Actual approved topology, compatible component/profile snapshot and independent reproduction pending |
| Integrated regression, security and release evidence | T24, T27 | SI-01–SI-10, project isolation, QG-01–QG-08, L-01–L-09 and all applicable CAP criteria at required tier; no new PASS |

Use the source definitions for exact thresholds and cases. Required evidence that cannot be executed safely is BLOCKED, not PASS; unexecuted cases remain UNVERIFIED. Record genuine failures, correction/retest chronology, skip reasons and remaining limitations. Retain the original attribution distinctions (verified, owner-reported, contributor-reported, observed, unverified, blocked).

### 13.5 G01–G11 continuity and T25 acceptance

The approved historical transfer (C07-REV-GUI-01, §§9–12 and `tasks/C07_CLOSURE_AMENDMENT_PROPOSED.md`) remains valid. Under the new plan, T25 is the executable card responsible for these exact outstanding manual checks; T27 is the final release/pilot acceptance card. Historical MS-11/V1 references retain their original meaning. Do not reinterpret the amendment, shorten the scenario definitions or waive any variant.

- T25 may collect authorized early baseline evidence after T01. Final T25 acceptance additionally requires T05, T18 and T22 and the qualifying build after affected UI changes. Repeat affected checks at the release snapshot as required.
- Obtain the actual approved amendment and original C07 checklist before execution. Section 12 gives the execution guide; the exact exhaustive subchecks in the amendment remain controlling, including G06 fault variants and G09 lifecycle variants. These referenced artifacts were not freshly inspected for this addendum; confirm they are present and match the accepted records before testing.
- Every G01–G11 check remains UNVERIFIED. No fake-host or transport-only result replaces manual GUI evidence. Preserve actual provider cutoff for G08, all accessibility variants for G10 and the authorized isolated precheck comparison for G11; never bypass production safeguards.
- Record per-variant evidence according to §12 with supported OS, VS Code version, extension build/package, backend/model/profile and exact source snapshot. Missing required evidence prevents T25/T27 acceptance and any pilot/release.

### 13.6 Evidence tiers and release gate

Use Master Plan §11 and the Development Cards' exact acceptance criteria. Separate deterministic mocks/FakeProvider, real local model and actual approved RISE target evidence. A mock PASS does not verify model capability; a local PASS does not verify RISE. Actual target evidence is mandatory at T11b/T23/T24/T26/T27. Use synthetic permitted fixtures and approved endpoints only. D-24 governs any external developer-AI disclosure; no confidential RISE content may be transferred without applicable permission.

For each new execution, append a dated record or link to a reviewed, project-controlled evidence artifact. Record the card/criterion ID, exact source SHA and dirty/build/package identity, test command and working directory, environment, applicable policy/model/profile/prompt revisions, expected/observed result, raw pass/fail/skip/error counts, observation method, safe correlation identifiers, limitations and review/decision reference. Record timing boundaries and measured/estimated/unavailable values explicitly. Use approved evidence storage and retention rules; do not capture raw secrets or confidential payloads. Jira tracks work status; GitLab supplies reviewed change and CI evidence. Avoid duplicate approval records. Preserve existing record conventions until the replacement Harness is accepted.

T27 requires accepted T02, T24, T25 and T26, all required capability and applicable quality/security/diagnostic/GUI evidence, and final independent review and acceptance by the team and applicable RISE authorities. G-REMOTE, G-AGENT, G-WRITE and G-MULTIUSER remain applicable gates; G-PERSIST is deferred. Actual target tool-quality/protocol/safety NO-GO blocks the unchanged first release. Only an approved capable target, bounded authorized remediation/re-evaluation or an explicit reviewed scope amendment can resolve that condition. No silent Agent removal, substitution of local/mock evidence, waiver of required checks or automatic production promotion. T29/T30 remain separately gated later work.

### 13.7 Reconciliation and review boundary

This update preserves the entire supplied historical verification record, including the original stale planning links as historical provenance. The current planning references above supersede those links only for active future work; no historical decision, test result, risk classification or requirement is changed. Confirm canonical planning paths, frozen C07 evidence/contract files, current effective Harness, exact repository state and source-derived baseline during the final integrated documentation review. Reconcile any missing evidence or conflicting active reference explicitly rather than reconstructing it from memory.

No product tests, model requests, service changes, GUI checks, CI jobs, implementation work, Git operations or independent acceptance were performed by this documentation update. The original source documents are unchanged. The new addendum is ready for human review, not a release or engineering-baseline PASS.

## 14. Repository Reconciliation and Historical Recovery

Package 4 records the 38 tracked paths already absent from the working tree against commit `9081abe6630c942054dfc3335e0353c48bf338bc`. The inventory contains 30 former individual development cards, six other historical documents, and the two root npm files. No files were restored and this record grants no implementation, acceptance or activation authority.

### 14.1 Read-only Git recovery

From the repository root, substitute the original path from the inventory for `<original-path>`:

```bash
git show 9081abe6630c942054dfc3335e0353c48bf338bc:<original-path>
```

All 38 references resolved to blobs, and each file was read and checked against its Git blob ID. The command displays the committed bytes. It does not recover any uncommitted edits that were absent from the commit. The pre-edit copy of this verification record is hash-verified in private recovery set `RB04-HISTORICAL-RECOVERY-2026-12-11-znmhy36d`.

### 14.2 Deleted tracked paths

The confirmed card replacement is the consolidated [Development Cards v3 index](development-plan/RISE_DEVELOPMENT_CARDS_v3.md#3-card-index-and-dependency-matrix). Each original path below is the argument to the recovery command in §14.1. The blob ID identifies the same committed file.

| Original path | Category | Supersession, replacement or historical boundary | Git recovery blob ID |
|---|---|---|---|
| `RISE_ASSISTANT_LEARNING_GUIDE.md` | Learning guide | Historical teaching material. No direct replacement or separate removal rationale was verified. | `89e028e159950d6b4b2d714a86383b0f3adb7afb` |
| `RISE_LOCAL_AI_ASSISTANT_6_CARDS.md` | Prototype plan | Retained as the original C01–C06 scope and criteria. Master Plan v4 and Cards v3 are the proposed team planning references. They do not replace the historical criteria. | `abd5a78bf33e93a756983d8136ed0334124a43f9` |
| `RISE_V1_DEVELOPMENT_CARDS_DRAFT.md` | Historical planning draft | Earlier V1 draft. Cards v3 contains the current proposed backlog. No direct replacement for the historical draft or its criteria was established. | `f40f0585e16d6f9758227d876d1e823548510677` |
| `docs/contracts/RISE_TEAM_API_V1.md` | Previous team contract | Team API v3 supersedes this draft as the proposed shared interface. The frozen C07 contract remains separate. | `bac311cbd221b3eeeb1a3e5d59ac489a0147658e` |
| `docs/development-plan/00_MASTER_PLAN.md` | Previous Master Plan | Master Plan v4 supersedes this file as the proposed team roadmap. Earlier decisions remain historical. | `e6c57fe4303eef656cbbfb47e25bb1a4138e911c` |
| `docs/tasks/RISE_TEAM_PLAN_CHANGE_REPORT.md` | Historical change report | Records the earlier planning and audit corrections. No direct replacement or separate removal rationale was verified. | `8279f44310b56565627b80030a580c48af08b72f` |
| `docs/tasks/team/RISE-T01.md` | Former individual card | Consolidated in Cards v3 as T01. | `01a1744dc91e640e0bc914aa86d9f19ac27d2961` |
| `docs/tasks/team/RISE-T02.md` | Former individual card | Consolidated in Cards v3 as T02. | `8dc1f5879a418bb34ba326fb1c317aa70062637b` |
| `docs/tasks/team/RISE-T03.md` | Former individual card | Consolidated in Cards v3. T03 is an aggregate parent for T03a/T03b. | `99d26d9a60c8309d2448d7b9fb7937ded15e637c` |
| `docs/tasks/team/RISE-T04.md` | Former individual card | Consolidated in Cards v3 as T04. | `5c2a2d498411de938bba5a7bd7c7523982d64116` |
| `docs/tasks/team/RISE-T05.md` | Former individual card | Consolidated in Cards v3 as T05. | `335ce8a85d7b717c5f88545e90c043b994699276` |
| `docs/tasks/team/RISE-T06.md` | Former individual card | Consolidated in Cards v3 as T06. | `739594761cb6371979929ef2bbd629257896ab00` |
| `docs/tasks/team/RISE-T07.md` | Former individual card | Consolidated in Cards v3. T07 is an aggregate parent for T07a/T07b. | `b55825dcaf6c229392678c22da3b8b435e543f8d` |
| `docs/tasks/team/RISE-T08.md` | Former individual card | Consolidated in Cards v3. T08 is an aggregate parent for T08a/T08b. | `cd361a91a8ae18dcf5fc5e2e3adbcdf2f3feadb7` |
| `docs/tasks/team/RISE-T09.md` | Former individual card | Consolidated in Cards v3 as T09. | `32f79c6988d426d0f60430814dabf9af29224bf4` |
| `docs/tasks/team/RISE-T10.md` | Former individual card | Consolidated in Cards v3 as T10. | `11d208b3933efad1ca66fddf2f02d4a31f9a0b8e` |
| `docs/tasks/team/RISE-T11.md` | Former individual card | Consolidated in Cards v3. T11 is an aggregate parent for T11a/T11b. | `f4770eff86a41e6b74eb111c9aec4ea9211e85c4` |
| `docs/tasks/team/RISE-T11a.md` | Former individual card | Consolidated in Cards v3 as T11a. | `e90dbdb007fed95237f9fe8103fe0d9aedfeb86d` |
| `docs/tasks/team/RISE-T11b.md` | Former individual card | Consolidated in Cards v3 as T11b. | `99bde2d482b1dab47a022b1e1660b10f809d65c0` |
| `docs/tasks/team/RISE-T12.md` | Former individual card | Consolidated in Cards v3. T12 is an aggregate parent for T12a/T12b. | `e409ffeb49ca050e8afb856d42690145dbb4b14c` |
| `docs/tasks/team/RISE-T13.md` | Former individual card | Consolidated in Cards v3 as T13. | `2fe7454a737141f2b72d9a0c33f2ca5dda0f3343` |
| `docs/tasks/team/RISE-T14.md` | Former individual card | Consolidated in Cards v3. T14 is an aggregate parent for T14a/T14b. | `fea0ebdd47d6f5281b50b39f2349717175d6f885` |
| `docs/tasks/team/RISE-T15.md` | Former individual card | Consolidated in Cards v3. T15 is an aggregate parent for T15a/T15b. | `feeb79caea934d14c7ef9b9666ad0fd25611769c` |
| `docs/tasks/team/RISE-T16.md` | Former individual card | Consolidated in Cards v3 as T16. | `6a930481de0041b8cb63c976b0b6efcbdda3fb6f` |
| `docs/tasks/team/RISE-T17.md` | Former individual card | Consolidated in Cards v3 as T17. | `0c6ca9d2bc57bea6aeee4139b990677acc4852e1` |
| `docs/tasks/team/RISE-T18.md` | Former individual card | Consolidated in Cards v3 as T18. | `49a31d7a6b088a1897e684c8d17cfc61b8f0fb51` |
| `docs/tasks/team/RISE-T19.md` | Former individual card | Consolidated in Cards v3 as T19. | `c14db3721ac6d7026155070fc80adc1273bce754` |
| `docs/tasks/team/RISE-T20.md` | Former individual card | Consolidated in Cards v3 as T20. | `43ba682f6ccb9896c8bfdb4b35107268d9dee983` |
| `docs/tasks/team/RISE-T21.md` | Former individual card | Consolidated in Cards v3 as T21. | `65f85ed96fc581ae05add8902a94cf2e6675bc25` |
| `docs/tasks/team/RISE-T22.md` | Former individual card | Consolidated in Cards v3 as T22. | `f9cef865a23ad7ec8c7bfb0ef5045f74295b669d` |
| `docs/tasks/team/RISE-T23.md` | Former individual card | Consolidated in Cards v3 as T23. | `a97780ef968363a10386be847f9e12eae1f059e2` |
| `docs/tasks/team/RISE-T24.md` | Former individual card | Consolidated in Cards v3 as T24. | `3c90e799ef329ede12551ea87757f839486b6246` |
| `docs/tasks/team/RISE-T25.md` | Former individual card | Consolidated in Cards v3 as T25. | `24ca36ca3734ccbd29934cbcbbd0b3195d194b77` |
| `docs/tasks/team/RISE-T26.md` | Former individual card | Consolidated in Cards v3 as T26. | `537c07a8ecff866e292a99d51ef58809d31dcb10` |
| `docs/tasks/team/RISE-T27.md` | Former individual card | Consolidated in Cards v3 as T27. | `be478ec79099fbb8eb93a75789f225ca2fde57bf` |
| `docs/tasks/team/RISE-T28.md` | Former individual card | Consolidated in Cards v3 as T28. | `ed8f4f2c9f57aec027db43b3367d957ad01b7e4f` |
| `package-lock.json` | Root npm lockfile | Lockfile for the removed root scaffold. Extension dependencies use [the extension lockfile](../vscode-extension/package-lock.json). | `22bcc242c0e573b94b408485a40c8c0231f4e160` |
| `package.json` | Root npm manifest | The root scaffold defined a placeholder test script. Extension scripts use [the extension manifest](../vscode-extension/package.json). | `aef6578839c3031f505f9624e2ae32d44805cd6b` |

### 14.3 Current governing candidates

| Canonical repository path | Revision | Verified SHA-256 |
|---|---|---|
| [`docs/development-plan/RISE_MASTER_PLAN_v4.md`](development-plan/RISE_MASTER_PLAN_v4.md) | v4 | `4823f25a4d9d7caec1e69850ee4273441b605cd62c841c83791268c9a0edfe59` |
| [`docs/development-plan/RISE_DEVELOPMENT_CARDS_v3.md`](development-plan/RISE_DEVELOPMENT_CARDS_v3.md) | v3 | `d25e52c8248c76bc48245c5382863e212cc88219ea1810cb343398311caa0085` |
| [`docs/contracts/RISE_TEAM_API_V1_v3.md`](contracts/RISE_TEAM_API_V1_v3.md) | Team API v1, revision v3 | `826b532f977edab8e92985536fa824bce308d37687b90344a21ccb016f6f7392` |

The earlier hashes in §13.1 remain historical drafting-input provenance. The hashes above identify the current candidates, which remain subject to exact-revision team acceptance. The Harness remains inactive, and existing authorization, historical acceptance criteria and verification obligations remain in force.
