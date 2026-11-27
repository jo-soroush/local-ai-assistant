# C07 / MS-01 — Implementation evidence and review handoff

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27). The dated record below remains verbatim historical evidence, including then-current OPEN/uncommitted statements, results and UNVERIFIED limits.

## Current status and publication provenance — 2026-11-27

This publication-safe derivative applies only owner-authorized P1 path redactions and D1 current-status reconciliation. Byte-exact pre-correction documents are preserved in private original set **`C07-P1D1-2026-11-27`**, whose `private-originals-sha256.json` digest is `dd15d1e80712ee64045bd8edc1434c76078c75c10cb291190778cb21d57c114e`. The private locator is intentionally not published. Angle-bracket location labels below are redaction placeholders, not actual paths or URLs; historical commands containing them are not verbatim runnable reproductions. Original command bytes and locator mappings remain recoverable from the private originals.

| Item | Current status and boundary |
|---|---|
| B1 | Independent Claude **PASS**, owner-confirmed, for actual inference-task cancellation in an isolated Ollama 0.40.4 real-model run. Single-sample server-log observations: approximately ≤102 ms to task cancellation and ≤207 ms to slot release; these are not exact GPU kernel-end times. |
| B2 | Independent Claude **PASS**, owner-confirmed, for real isolated Ollama interruption and recovery at the compiled C07 client/ActiveRequest lifecycle-helper boundary; full VS Code GUI behavior was not observed. |
| B3 | Independent Claude **PASS**, followed by **OWNER-APPROVED** documentation. |
| Durable B1/B2 evidence preservation | Independent Claude **PASS** and **OWNER-APPROVED**, as confirmed in the owner's P1/D1 correction instruction. |
| B4-1 | Frozen contract committed locally as `4db39829b7b680634928cee1806df1fe2656db60`; committed bytes retain SHA256 `81e81e3afba972aed0e0b0257b53f006ef0a871ccf217e88cb7a3b9331ab329e`. |
| B4-2 | **Not committed**. P1/D1 documentation corrections await independent Claude read-only review and owner approval before the implementation commit. |
| C07/MS-01 | **OPEN, not finally accepted.** No next development card is authorized. |

Review/approval facts above are **OWNER_REPORTED**; no separate reviewer signature or review timestamp is invented. Exact physical GPU kernel-end timing, shared-instance inference termination, complete B2 GUI behavior, real C07 GUI-08 cutoff display and missing numerical GUI timings remain **UNVERIFIED**. The incomplete first B2 attempt remains preserved. No historical test outcome or limitation is reclassified by this publication correction, and no application tests or runtime operations were repeated.

Earlier document hashes below identify **private-original revisions**, not current publication-copy bytes. Source/test and private runtime-artifact hashes retain their original meanings. Current publication-copy hashes are recorded in the latest `C07_SNAPSHOT.md` addendum; that snapshot excludes its own hash, reported in the correction handoff. Statements below such as “contract commit outstanding” or “review pending” describe their historical date; this section supplies current status.

## Historical evidence (original chronology; private paths redacted)

Date: 2026-11-25. Baseline HEAD: dd407a92ef8933aa86d722a5f4b62c5f9f2a2c19. Owner authorized implementation and bounded C-09 streaming exception in the task messages. This is Codex execution evidence, not independent Claude review or final owner acceptance. MS-00 historical records are unchanged. No commit/staging/push. MS-01 closure: **BLOCKED** on the outstanding items below; implementation is ready for independent review, not accepted.

Frozen contract: `C07_TASK_CONTRACT.md`, SHA256 `81e81e3afba972aed0e0b0257b53f006ef0a871ccf217e88cb7a3b9331ab329e`. It predates all application changes. Bounds: 65,536 encoded SSE bytes including both field lines, JSON escaping and LF terminator; 120-second backend/provider idle budget, partial bytes do not reset. Separate provider record bound 65,536 bytes including LF. Existing extension timeout is stream inactivity only (default 130 seconds); legacy client/configuration behavior unchanged. Read the full contract for timer and failure semantics.

## Environment and executed commands

macOS 26.6.2 ARM64; Python 3.13.12 (existing backend .venv); Node v24.19.0; npm 11.17.0. Installed FastAPI 0.162.0, Starlette 1.10.0, httpx 0.28.1, uvicorn 0.54.0, pytest 9.2.0. Existing Ollama /api/version reported 0.40.4; /api/tags confirmed qwen2.5-coder:7b installed. Shared backend /v1/model-info identified that same model; /health responded. No model download, package install or shared-service restart. CPU/memory detail query `sysctl -n machdep.cpu.brand_string` failed with Operation not permitted (exit 1); exact hardware beyond macOS ARM64 is UNVERIFIED.

| ID | Method / exact command | Actual result |
|---|---|---|
| A01 | From `backend`: `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -q` | 147 passed, 0 failed/skipped/errors; exit 0; 1 StarletteDeprecationWarning recommending httpx2 (not installed). 1.45 s final run. |
| A02 | From root: `npm run typecheck --prefix vscode-extension` | PASS, exit 0; no TypeScript errors. |
| A03 | From root: `npm test --prefix vscode-extension` (compile + node tests) | 132 passed, 0 failed/cancelled/skipped/todo; exit 0; 2.133 s final full run. npm printed an update notice; no upgrade performed. |
| A04 | `git diff --check`; static inspection of actual diff and source | PASS; preserved schemas/config/prompt/legacy client/read policy/security middleware; no new dependencies, filesystem writes, shell capability or cloud endpoint in product source. |
| A05 | Backend new streaming tests, included in A01 | PASS: split UTF-8/NDJSON, actual cutoff reason, overflow/404/transport mapping, malformed/truncated/empty/oversized records, inclusive encoded event bounds, stalled bytes, upstream close, HTTP-before-stream vs safe in-band errors, server IDs, request validation/body cap, ASGI disconnect during preparation/generation, safe exception and prompt/context/attachment sentinels. |
| A06 | Extension stream and updated wiring/webview tests, included in A03 | PASS: chunk partitions including single bytes, UTF-8, coalesced events, malformed/stale/overlarge/truncated/duplicate-terminal input, repeated Stop, one active ticket, explicit lifecycle, partial-byte idle timeout, safe HTTP errors, old callbacks after replacement/Stop, safe rendering/controls in fake DOM and hidden-view outbox regressions. Not a real GUI test. |

During iteration the initial extension regression run failed because existing mocks supplied whole-response JSON and the fake DOM lacked Stop; fixtures were updated to exercise the new stream transport without weakening legacy client tests. Those tests pass in A03. A later edit command initially used repository-relative paths from backend cwd (FileNotFoundError, no edits); rerun from the repository root applied the intended change. A hardware-query failure was isolated from subsequent timing collection. No failed attempt is represented as a passing test.

## Real local integration (AUTOMATED observation, synthetic inputs)

Temporary uvicorn processes bound only to 127.0.0.1:8767 and used unchanged runtime configuration defaults except process-specific qwen2.5-coder:7b and bounded 64/16 output-token limits. Main backend 8765 and shared Ollama 11434 were never stopped or reconfigured. Commands were run via existing Python and Node dependencies; no confidential workspace content was sent. Temporary process PIDs 27582, 32596 and 36540 were stopped/reaped by their creating scripts; the latter two were intentionally killed for the isolated interruption test. /health on the shared backend still returned `{"status":"ok"}` afterward.

Reproduction tools created outside the repository during execution:
- `backend/.venv/bin/python -B <PRIVATE_C07_RUNTIME_HARNESS>/rise-c07-real-check.py`: starts `backend/.venv/bin/python -B -m uvicorn app.main:app --host 127.0.0.1 --port 8767 --no-access-log` from backend, posts urllib synthetic requests, closes a client and checks only temporary backend sockets; cleans up in finally.
- `PYTHONDONTWRITEBYTECODE=1 backend/.venv/bin/python -B <PRIVATE_C07_RUNTIME_HARNESS>/rise-c07-metrics.py`: measures existing adapter token-count method with a process-local timing wrapper; then a direct Ollama stream sample. No application source instrumentation or changed preflight policy.
- `backend/.venv/bin/python -B <PRIVATE_C07_RUNTIME_HARNESS>/rise-c07-client-e2e.py`: same isolated launch, then Node calls the actual compiled `postChatStream`, Stop via AbortController, and one intentional temporary-backend kill mid-response; all children reaped.

| ID | Actual result | Classification / limits |
|---|---|---|
| R01 | Real backend SSE HTTP 200; request b9d058f7-4a0c-4dc6-a1e7-2810e7d0f5de: first token 5.025496 s, total 7.710602 s, 50 output characters, start/token/done, finish stop. | PASS for incremental HTTP delivery; first isolated-backend request, model cold state not controlled. |
| R02 | Second HTTP 200; request 568a6817-eb93-4618-8d1e-fb44a7216d93: first token 0.144123 s, total 2.649418 s, 50 characters, start/token/done, finish stop. | PASS; warm/reused provider sample, not a latency guarantee or GUI TTFT. |
| R03 | Client closed after first token at 0.255587 s; `lsof -a -p 27582 -iTCP:11434 -nP` showed no sockets 0.542845 s later (exit 1, empty output). | Client disconnected YES; transport cleanup observed. This neither proves model generation/GPU termination nor measures its latency. Inference stopped: UNVERIFIED. |
| R04 | Actual compiled extension client → temporary FastAPI → real Ollama, output cap 16: finish_reason length; first token 3.058116 s, total 3.782849 s, 16 token events. | PASS: actual length cutoff and incremental delivery through production client code, no GUI claim. |
| R05 | Same compiled client, Stop at first token: AbortError; first token 0.128335 s, abort completion 0.128876 s from send (about 0.000541 s after first token). | PASS for client cancellation; not GPU cancellation latency. |
| R06 | Temporary backend PID 32596 killed after client FIRST_TOKEN; compiled client reported connection failed/interrupted and exited 0 via expected-error handler. | PASS for actual transport interruption handling. Shared services unaffected. Real Ollama process termination midstream was NOT tested; fake transport interruption is covered by A05. |

Final compiled-client confirmation (same isolated script, temporary PID 36540): length cutoff with 16 token events, TTFT 0.303353 s, total 1.037101 s; Stop returned AbortError at 0.120017 s after first token at 0.119615 s (about 0.000402 s local abort handling). Temporary-backend interruption again gave the expected connection error. Main backend health still OK; temporary process reaped (-9). These checks still do not observe a GUI or GPU termination. A subsequent defensive guard for an oversized partial provider record after a coalesced frame is covered by the final automated run; the measurements are observations, not benchmarks of every final error path.

## Additional performance samples

Two provider-level samples include RISE preflight (same synthetic prompt, 26 prompt tokens, max output 32, window 8192). These are provider measurements, not backend/GUI measurements; no preflight was removed from application paths.

| Sample | Token pre-check s | Prepared transport s | First content s | Total s |
|---|---:|---:|---:|---:|
| P01 | 0.192389 | 0.307065 | 0.307163 | 1.703205 |
| P02 | 0.056592 | 0.118838 | 0.118926 | 1.543903 |

One separate direct-Ollama sample without RISE preflight: first content 2.836138 s; total 4.272405 s; server-reported prompt 26 tokens/output 30 tokens; generation 1.435670 s; load 2.660118 s; throughput 20.896167 tokens/s using eval_count/eval_duration. This is a model-level counter sample, not an apples-to-apples precheck speed comparison, backend generation time, cold benchmark or RISE GX10 result. Model residency/caches were uncontrolled; controlled cold latency is UNVERIFIED. Production backend token throughput is not exposed. UI-visible TTFT remains UNVERIFIED.

## Acceptance / DoD and remaining checks

| Requirement / gate | Evidence / status |
|---|---|
| Bounded/versioned contract and bounded C-09 exception | Frozen owner-authorized contract above; PASS for record existence, not owner acceptance of implementation. |
| Stream text before completion; length reason; frame/Unicode/error semantics | A05/A06 and R01/R02/R04 PASS at tested boundaries. Real GUI still UNVERIFIED. |
| Stop/repeated Stop, one active request, stale suppression, terminal states | A05/A06/R05 PASS; real webview Stop and controls UNVERIFIED. |
| Upstream cancellation | Close/cleanup verified in mocks/ASGI and sampled socket observation. Actual inference termination/stop-to-GPU-end UNVERIFIED; no owner acceptance of a termination limitation recorded. |
| All baseline regressions and defined automated faults | A01/A03 PASS; full real GUI failure matrix not executed. |
| QG-01/02/04/05 | Executed suites and static diff support the bounded claims above; legacy generate/postChat, schema and security/read policy unchanged. |
| QG-03/06, SI-01…SI-10 | Existing security regression plus C07 synthetic sentinels and static checks support sampled invariants only; no complete security guarantee. Original bind limitation unchanged. MS-02 logging overhaul not implemented. |
| QG-07/08 | Fault cases in automated tests pass; behavior docs updated with limits. Real GUI/final independent review remain pending. |
| DoD-Common | Scope/files/commands/results/limits recorded; no unexecuted PASS. Claude independent code/security/architecture review and owner final acceptance OUTSTANDING. |
| MS-01-specific DoD | Contract file is NOT committed, as explicitly prohibited; that required commit remains OUTSTANDING. LIMITATIONS/ARCHITECTURE reflect implementation and unverified acceptance; performance samples recorded. |

Owner manual checklist (not yet executed): run the changed extension in a real Extension Host; send no-context and valid synthetic selected/whole-file context/attachment requests, observe incremental text and final cutoff; Stop/repeated Stop restores Send with partial text labelled Stopped; hide/show while streaming, double Send, and failure cases restore controls exactly once. Verify actual upstream inference termination with a trustworthy supported mechanism in an isolated authorized setup, not merely sockets or model-loaded status. Real provider-process interruption needs a separate isolated service rather than killing shared Ollama. Claude independently reviews the final snapshot and owner decides acceptance. No MS-02 or later feature work is authorized by this handoff.

## 2026-11-26 — M-1/L-2 corrections and owner-authorized L-3 cleanup

This addendum describes the current corrected state; all preceding 2026-11-25 results remain historical evidence for their original artifacts. The owner reported Claude PASS WITH CORRECTIONS, authorized M-1/L-2 and investigation only for L-3, and then explicitly authorized the minimal L-3 fix after reproduction. No final Claude verdict, owner acceptance or MS-01 closure is recorded here.

Historical correction sequence (not overwritten): M-1/L-2 passed a full backend run of 149 tests (one deprecation warning), TypeScript 134 tests and typecheck. The newly retained L-3 test then failed: `test_disconnect_after_preparation_before_body_iteration_closes_transport` observed an open prepared upstream transport after ASGI 2.4 response-header sending raised ClientDisconnect, before body iteration. The focused run reported 1 failed, 3 passed, 24 deselected, one warning. Its test-owned finally block closed the resource. Codex stopped without fixing L-3 until the subsequent explicit owner GO.

Current implementation: M-1 keeps the provider's configured whole-exchange preparation timeout (the first prepared marker is no longer wrapped in the fixed idle deadline); subsequent records retain the 120-second idle timeout and the extension retains its 130-second default. L-2 keeps the rejection acknowledgement and catches synchronous setup failures without ending an acknowledged active request or bypassing the one-active-request rule. These earlier corrections were not modified in the L-3 change.

L-3 adds response-level ownership of the prepared iterator, with cleanup in response `finally` even if headers cannot be sent and body iteration never starts. Body and response share one cleanup task, so a provider close is executed once. AnyIO shielding and awaiting the shielded task protect cleanup from disconnect scopes and repeated asyncio cancellation; cancellation is propagated after cleanup rather than converted into a successful response. Existing preparation-failure cleanup is unchanged. No new dependency, timeout, logging or security-policy change.

| ID | Executed check / command | Actual result |
|---|---|---|
| L3-01 | Root: `PYTHONDONTWRITEBYTECODE=1 backend/.venv/bin/python -m pytest -q -p no:cacheprovider backend/tests/test_streaming.py -k 'disconnect_after_preparation_before_body_iteration'` | 1 passed, 27 deselected, 1 existing warning; exit 0. Original failing regression retained; ASGI 2.4 header-failure transport now closed before test teardown. |
| L3-02 | Root: `PYTHONDONTWRITEBYTECODE=1 backend/.venv/bin/python -m pytest -q -p no:cacheprovider backend/tests/test_streaming.py` | 34 passed, 1 existing warning; exit 0. Includes normal completion, provider error, idle timeout, header/body disconnect close-count tests and repeated asyncio cancellation during suspended cleanup. Close count exactly one; cancellation still raises CancelledError. Existing preparation/generation disconnect and M-1 timeout tests pass. |
| L3-03 | Backend cwd: `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -q` | 156 passed, 0 failed/skipped/errors; 1 StarletteDeprecationWarning; exit 0; 1.60 s. Legacy routes and C07 regression suites pass. |
| L3-04 | Root: `npm run typecheck --prefix vscode-extension` | PASS, exit 0. |
| L3-05 | Root: `npm test --prefix vscode-extension` | 134 passed, 0 failed/cancelled/skipped/todo; exit 0; 2.301 s. Includes L-2 rejection/setup-failure, repeated Stop, stale-view and existing client regressions. npm printed an update notice; no upgrade performed. |
| L3-06 | `git diff --check`; file/hash comparison against the pre-L3 working state | PASS. Only streaming helper, focused backend tests and append-only evidence/snapshot changed for this authorization. Frozen contract SHA256 remains 81e81e3afba972aed0e0b0257b53f006ef0a871ccf217e88cb7a3b9331ab329e. No staging/history/remote operations. |

Environment: existing Python/Node/npm/dependencies from the preceding record; no installations or service changes. This correction used synthetic in-process/mocked ASGI and transport tests only. No new real-Ollama, real webview/Extension Host, GPU termination or performance measurements were performed; previous sampled observations keep their original limits. The response-handoff regression proves cleanup in the simulated ASGI 2.4 failure path, not actual GPU termination. Real GUI checks, actual inference termination, independent Claude re-review, owner final acceptance and the prohibited contract commit remain outstanding. **MS-01 closure remains BLOCKED; ready for independent read-only review of this corrected snapshot.**

## 2026-11-26 — Final status correction and isolated termination investigation

Owner GO authorized this bounded correction, synthetic regression checks, isolated termination investigation and an owner-manual GUI checklist. Computer Use, GUI automation and simulated GUI interactions were not used for acceptance verification. No owner-provided GUI observations have been received for this snapshot. Existing automated protocol/unit tests are not GUI acceptance evidence.

UI correction: `requestRejected` changes the status only while waiting for acceptance (`busy` and no active request ID). An accepted request's terminal handler clears busy; a subsequent rejection acknowledgement therefore cannot replace Failed, Stopped or Completed with Request not accepted. Existing pre-acceptance rejection and one-active-request behavior are preserved. Three focused protocol-message unit regressions cover those terminal outcomes; no new mouse/keyboard automation was added.

Executed checks: backend cwd `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -q`: **156 passed**, 0 failed/skipped/errors, 1 existing Starlette deprecation warning, exit 0, 1.55 s. Root `npm run typecheck --prefix vscode-extension`: PASS, exit 0. Root `npm test --prefix vscode-extension`: **137 passed**, 0 failed/cancelled/skipped/todo, exit 0, 2.152 s; includes the three status regressions and prior M-1/L-2/L-3 coverage. npm printed its update notice; no package change occurred. `git diff --check` passed. Frozen contract, backend source, architecture, dependencies, security policy and earlier corrections are unchanged by this status fix.

### Isolated inference investigation — NOT a cancellation PASS

Command: `python3 -B <PRIVATE_C07_RUNTIME_HARNESS>/rise-c07-isolated-stop.py`. Used installed Ollama 0.40.4, existing qwen2.5-coder:7b, one synthetic prompt, bounded 256-token output, 1024-token context, one CPU thread and `num_gpu:0`. Separate loopback endpoint 127.0.0.1:11435, process-specific model directory, `OLLAMA_NO_CLOUD=1`, `OLLAMA_NOPRUNE=1`, `OLLAMA_LLM_LIBRARY=cpu`, one parallel request/model. The temporary model directory held a copied model manifest and symlink references to installed blobs; no models were downloaded and no shared service/configuration/model-store files were edited. An initial hard-link attempt was denied with EPERM before server startup; the read-reference setup then ran.

Temporary Ollama PID **26730** started, but `/api/chat` returned **HTTP 500 before any generated text**. Filtered isolated-instance logs reported zero layers offloaded, then `ggml_metal_init: error: failed to create command queue`, `failed to allocate context`, and model-load failure. Thus requesting CPU-only did not make this runner independent of Metal context initialization in this environment. This is a model-initialization restriction, not evidence of cancellation or continued generation. No escalation or shared-service changes were attempted to work around it.

The creating script terminated/reaped only its own process group (PID 26730, exit 0). The shared Ollama listener remained PID **66650**, 127.0.0.1:11434. Test logs are confined to the isolated synthetic instance, at `<PRIVATE_ISOLATED_RUN>/isolated.log`; no shared runtime/user prompt logs were read. These temporary artifacts are not durable evidence storage; the relevant failure facts are retained here.

| Observation | Current evidence |
|---|---|
| Client-side cancellation | YES in earlier C07 compiled-client runs (R05 and follow-up), not repeated/proven by this failed initialization attempt. |
| Upstream connection closure | Observed in earlier sampled socket checks and passing synthetic cleanup regressions; not equivalent to inference termination. |
| Actual inference termination after Stop | **UNVERIFIED**. No generation began in this isolated attempt; no GPU-stop timing can be derived. |

### Owner-manual real Extension Host checklist — all UNVERIFIED

Use the changed source/build explicitly, not an older installed VSIX. Record extension build/source identity, backend process/endpoint and model/version, date, observer, exact synthetic input, result and actual timings. Use an owner-started isolated loopback backend for C07; do not repoint or stop shared services. No step below has an owner-observed result yet.

| ID | Owner action / expected outcome | Evidence to return |
|---|---|---|
| GUI-01 | Launch the changed extension in an actual Extension Development Host. Send a harmless no-context prompt long enough to stream. Text appears before completion, then Completed; Send enabled and Stop hidden. | Runtime identity, prompt, send-to-first-visible-text and total time; PASS/FAIL. |
| GUI-02 | Repeat with synthetic selected editor context, whole-file context and one permitted synthetic attachment. | Correct context/attachment and incremental reply; no confidential input; PASS/FAIL per case. |
| GUI-03 | During a long reply, click Stop, then Stop again if available. Partial text stays labelled Stopped; Send becomes usable; no late text changes the completed cancellation. | Click-to-visible-Stopped time and controls; PASS/FAIL. This does not prove upstream termination. |
| GUI-04 | Attempt double Send (button/shortcut) while active. | One request and one reply only; no overlap/mixing; PASS/FAIL. |
| GUI-05 | Hide/show the chat view during generation, then wait for completion. | Ordered text without duplicates; controls/status correct; PASS/FAIL. |
| GUI-06 | Use a separately controlled loopback test backend to trigger backend-unavailable, in-band error, malformed/interrupted stream and idle timeout. Do not stop shared backend/Ollama. | Failed status persists (not Request not accepted); partial text correctly labelled; Send restored; successful follow-up; PASS/FAIL per case and elapsed timeout. |
| GUI-07 | Cause local context validation refusal with no valid active editor. Then retry validly. | Accepted-then-failed request retains Failed; no stuck busy state; recovery PASS/FAIL. |
| GUI-08 | Observe normal completion and, with isolated test configuration if available, actual length cut-off. | Completed/cut-off distinction, correct partial/full text and usable controls; PASS/FAIL. |
| GUI-09 | **Replaced or Reopened View:** During an active streaming response, close or replace the RISE Assistant view, then reopen it or reload the VS Code window. Verify the old request does not continue updating the new view and the new view is idle with Send usable. | **UNVERIFIED** until the project owner performs the manual test. Record the close/replace/reopen/reload action, observed behavior, old-request update suppression, new-view idle/Send state and PASS/FAIL result. |

For upstream termination, use an owner-approved isolated runner that actually initializes and exposes trustworthy per-request generation-completion/cancellation signals. Correlate the synthetic request with those signals, separately timestamp client Stop and transport closure, and report YES/NO/UNVERIFIED. A closed socket, loaded-model listing or failure to initialize is insufficient. No termination-limitation acceptance has been recorded. Independent Claude re-review, owner-manual observations, actual inference termination, contract commit and final owner acceptance remain outstanding. **C07 is not accepted; MS-01 is not closed.**

## B3 — OWNER-REPORTED MANUAL GUI OBSERVATIONS

Authority/source: owner's ChatGPT request, “RISE C07 / MS-01 — B3 Evidence Documentation”, authorizing documentation only. The owner reports performing the following VS Code tests and sharing observations, including screenshots, through the owner's ChatGPT conversation. Method: **OWNER_REPORTED**; observer: project owner (no further identity supplied). Codex has not independently inspected those screenshots or reproduced these GUI observations. No screenshot path, artifact hash, observation timestamp, runtime build ID, request correlation or numerical GUI measurement is supplied here; those provenance details remain **UNVERIFIED**. This addendum's position records documentation order, not the dates of the manual tests.

The earlier “all UNVERIFIED”/“not yet executed” checklist statements remain historical. This addendum records only the owner-reported portions below; it does not mark whole checklist scenarios PASS or reclassify any automated evidence as GUI evidence.

| Checklist classification | Owner-reported observation | Coverage and remaining limits |
|---|---|---|
| GUI-01 | Incremental response text was visible while Streaming was active. | OWNER-REPORTED for visible incremental streaming. No numerical first-visible-text/total timing or complete final-control observation supplied for this case. |
| GUI-02 — editor context | Editor context from `sample.py` was correctly used; the assistant identified `add` and output `3`. | OWNER-REPORTED for this context case. Whether this was selected text or whole-file context is not supplied; separate coverage of both remains UNVERIFIED. |
| GUI-02 — attachment case | Attaching `sample.py` produced the correct answer and displayed the `read_file` source. | OWNER-REPORTED attachment/context evidence under GUI-02. This is not the GUI-07 refusal scenario. |
| GUI-03 | Clicking Stop displayed `[Stopped]`, stopped visible text growth, hid Stop and re-enabled Send. | OWNER-REPORTED for visible cancellation and control recovery. Repeated Stop, numerical click-to-Stopped timing and actual inference/GPU termination remain UNVERIFIED. |
| GUI-04 | Send was disabled while streaming and restored afterward. | OWNER-REPORTED for the button state. A double-Send/shortcut attempt and exactly one resulting request/reply were not separately reported; those parts remain UNVERIFIED. |
| GUI-05 | Hiding and reopening the assistant retained content while generation continued. | OWNER-REPORTED for retention and continuation. The full ordered/no-duplicate completion and final-control criteria were not separately reported. |
| GUI-06 | A backend connection failure displayed Failed, left controls usable, and recovery succeeded after the owner restarted the backend. | OWNER-REPORTED connection-failure/recovery evidence only. A mid-stream failure was not established. In-band error, malformed/interrupted stream and idle-timeout GUI subcases remain UNVERIFIED. Backend identity and restart details are unavailable; this historical owner action does not authorize or imply any service operation by Codex in B3. |
| GUI-07 | No refusal-scenario observation supplied. | **UNVERIFIED**: local context validation refusal with no valid active editor and subsequent valid retry were not owner-tested in this report. |
| GUI-08 | No qualifying C07 cutoff-display observation supplied. | **UNVERIFIED** in the actual C07 Extension Development Host; see retained transport evidence below. |
| GUI-09 | Reloading the Extension Development Host during streaming restored a usable interface without visible stale output. | OWNER-REPORTED for the reload case. Exact loaded path/build identity, numerical timing and other close/replace variants remain UNVERIFIED. |

### Retained GUI-08 evidence and runtime boundary

`C07_GUI08_LENGTH_VERIFICATION.md` retains the previously executed 16-token provider → adapter → FastAPI SSE → compiled-client evidence: three HTTP cutoff runs and one compiled-client cutoff run reported `length` with provider `eval_count=16`; the HTTP control reported `stop`. Those results keep their original classifications and sample limits and were not rerun for B3. They do not prove the actual C07 webview's cutoff display, normal/cutoff distinction, visible controls or numerical GUI timings. The older installed extension's GUI cutoff result is excluded from C07 acceptance evidence; it cannot identify or verify the C07 development runtime.

The subsequent Codex real-host attempt in this conversation stopped at the environment capability check: GUI inventory identified VS Code, but `cua.getApp("com.microsoft.VSCode")` timed out after 550.6 seconds and reset the automation kernel. It yielded no usable VS Code accessibility state or screenshot and no test-host launch or GUI test execution. Its evidence is limited to the conversation tool results “Check available real GUI surfaces” and “Check VS Code accessibility”; no filesystem screenshot or test evidence was created. That tool timeout is not a GUI or inference timing measurement.

### Provenance, unresolved requirements and review handoff

- **B1 — UNVERIFIED:** actual Ollama inference/GPU termination after Stop, including timing. Visible stopped text and connection cleanup do not establish inference termination.
- **B2 — UNVERIFIED:** real Ollama interruption during streaming. Historical R06 interrupted a temporary backend; GUI-06 reports connection failure/recovery and is not established as mid-stream.
- **GUI-08 — UNVERIFIED:** cutoff display in an identified actual C07 Extension Development Host. Existing transport evidence remains valid only within its recorded scope.
- **Numerical GUI timings — UNVERIFIED:** no missing measurement is filled from backend/client timings, screenshots not inspected by Codex or the automation timeout.
- **B4 provenance/definition — UNVERIFIED:** no separately identified B4 criterion or latest Claude reconciliation report was supplied in the available conversation or found among the repository's C07/task/review records. The owner-specified distinctions above are recorded without inventing Claude finding IDs, verdicts or a B4 disposition. The existing evidence records only the earlier owner-relayed Claude PASS WITH CORRECTIONS and correction history, not final acceptance.

Before this append, `C07_EVIDENCE.md` hashed to `80311fd0157725467999efe24a5ca52dc0b1d11728215025def7e9110f301f40`, differing from `f365d2f741ea696aa4a39f037162ce13b428b4349ea3e91f279ccdff44497970` in the latest historical snapshot. The cause and intervening provenance are **UNVERIFIED**; neither historical value nor record was rewritten. All 14 other entries in that manifest matched their current bytes at B3 inspection, including the frozen contract and source/test identities. Current evidence and the existing GUI-08 record are identified in the appended B3 snapshot.

B3 changes only this evidence file and `C07_SNAPSHOT.md`, append-only. Documentation verification consists of byte-prefix/scope checks, SHA256 comparisons, review of the actual appended diff and `git diff --check`; it does not execute application tests or confer acceptance. No code, permanent configuration, services or VS Code GUI were changed or operated; no stage, commit or push. Historical automated results remain unchanged. **Next gate: independent Claude read-only review of this documentation and identified snapshot, then owner approval. B1/B2/B4 and further card work are not begun. C07 is not accepted; MS-01 remains open/BLOCKED.**

## 2026-11-26 — Durable B1/B2 evidence preservation and review decisions

Authority: owner's “B1/B2 Evidence Preservation” and subsequent “Durable B1/B2 Evidence Preservation” instructions in this ChatGPT conversation. The owner explicitly confirms **independent Claude PASS for B1 and B2**, and **independent Claude PASS followed by OWNER-APPROVED B3**. These review/approval facts are **OWNER_REPORTED**, not a new Codex independent review; separate reviewer artifacts, signatures and review timestamps were not supplied here. B3 approval applies to that documentation scope. Neither the B1/B2 review verdicts nor B3 approval constitute owner acceptance of the entire C07 milestone. Earlier evidence/status statements remain historical; the scoped results below supplement them without rewriting them.

### Approved durable archive and integrity

Durable private local destination, explicitly approved by the owner:

`<PRIVATE_B1_B2_ARCHIVE>/`

Source: `<PRIVATE_B1_B2_SOURCE_BUNDLE>/`. The destination did not exist before preservation. The complete bundle was copied with original file bytes and symlink target strings intact; the source was left untouched. No cloud storage, Git publication, model download or service operation was used.

| Preservation check | Actual result |
|---|---|
| Original `artifact-hashes.json` before and after copying | **44/44** recorded artifact hashes match; the manifest itself is unchanged. |
| Complete original regular-file inventory | **49/49** SHA256 hashes match source and copy, including the original manifest and four model-metadata files excluded from that manifest. |
| Additional model-metadata hashes | Four files independently hashed and recorded in `_preservation/metadata-sha256.json`; copied files match. Both copies' model manifests hash to `7dfe6f7aade842f592945a141a3d4665f07236ee48e19f02ecf383b316b3fe51`; both model metadata JSON files hash to `91a419d425f5e3b48bdeb5a69fc826626d9b7f201b93c5a29dec2d05c62e0731`. The supplemental record does not alter the original manifest. |
| Symlinks | **10/10** preserved as symlinks with exact target strings; none dereferenced for copying or hashing. |
| Original bundle directories | All **18**, including the bundle root, preserved structurally; archive copy permissions are restricted as authorized. |
| Independent post-copy checks | `shasum -a 256 -c -` checked all 44 original manifest entries and all four supplemental metadata entries against the copied files; both checks exited 0. |
| Permissions | Archive directories **0700**, regular files **0600**, owner UID **501**; no ACL entries found. Symlink targets were not chmodded or changed. |

The durable archive additionally contains `_preservation/source-inventory.json` (all original file hashes, link strings and directories), `_preservation/metadata-sha256.json`, and `_preservation/preservation.json` (authority, copy results and limitations). These are clearly separate preservation records; original evidence, including the incomplete first B2 attempt and subsequent retry, is retained unchanged. Snapshot provenance below identifies these records by SHA256.

The ten absolute symlinks depend on **five external blobs** under `<PRIVATE_MODEL_STORE>/blobs/`. Those external model files were **not independently archived**, copied, read/hash-verified or changed by this preservation. Availability and identity of those external targets at future replay remain separate requirements. The evidence also references the original application/build paths, installed dependencies, hardware/runtime capabilities and `/private/tmp` script paths. Preserving bytes and symlinks does not make this a self-contained runnable archive; historical scripts were not rewritten or executed.

### Reviewed B1/B2 execution evidence — original runs, not rerun

**B1 — independent Claude PASS, as confirmed by the owner**, for Ollama **0.40.4** with existing `qwen2.5-coder:7b` in the isolated real-model run. The actual compiled C07 client and unchanged FastAPI/provider path generated text before cancellation. Request `e8bcae0d-0776-4569-a15e-141b4c88446f` correlates by single-slot sequential execution and observer stream sequence 1 with runner task **5**. Isolated server logs show `cancel task, id_task = 5`, release of that same task with `stop processing`, then all slots idle. This is server-side task termination evidence, beyond socket closure. The runner reported **29/29 layers offloaded to GPU**; CPU-only intent was not established as effective.

In that single sample, cancel-to-task-cancel was observed at **101.785 ms**, and cancel-to-slot-release at **206.738 ms**: approximately **≤102 ms** and **≤207 ms** single-sample observed upper bounds. These are log-receipt observations, not universal cancellation guarantees or exact GPU kernel-end measurements. Cross-process values use same-host wall time with Node millisecond granularity and logging/pipe/scheduling uncertainty; Python and Node monotonic epochs were not subtracted. Client cancellation (`AbortError` after **3.095 ms**) and observed upstream close (about **2.895 ms**) remain separately measured boundaries. Primary archived evidence: `retry/b1-isolated-client.jsonl`, `retry/b2-backend.jsonl`, `retry/b2-isolated-ollama.jsonl`, and `results.json`.

**B2 — independent Claude PASS, as confirmed by the owner**, for real isolated Ollama interruption and subsequent recovery using the **compiled C07 transport and ActiveRequest lifecycle helper** under the temporary driver. Only the owned isolated Ollama process group **77025** was terminated after a real token, while temporary backend **77028** remained running. Request `9ea28a2a-a158-4a55-8ff1-dbf8516037dd` received SSE `llm_unavailable`, reached Failed, and the helper accepted another request. After restoring only the isolated service as PID **77236**, the same Node process **77235** completed follow-up request `6fc5e000-0b7d-4561-82f4-98c6b2eb08d6` with provider/client `stop` and provider `eval_count=2`. Primary archived evidence: `retry/b2-interruption-client.jsonl`, `retry/b2-backend.jsonl`, both isolated/restored Ollama logs, and `retry/run.jsonl`.

The first B2 attempt's real interruption/error handling and its incomplete restoration check (`EADDRINUSE`) remain in the top-level original logs; the completed retry remains under `retry/`. No failure was erased or relabelled as full success. Exact environment, commands, timestamps, process identities, temporary observer/driver boundaries and limitations remain in the original `REPORT.txt`, JSON results, logs and hash manifests. These facts were inspected for preservation only; **no tests, inference or services were run in this task**.

### Remaining limits and next gate

- Exact physical **GPU kernel-end timing remains UNVERIFIED**; server task release is a different observation boundary.
- **Shared-Ollama inference termination was not directly verified**. Its earlier client/transport measurements do not fill this gap.
- B2's **complete VS Code GUI/Extension Host behavior was not directly observed**; the reviewed result covers the compiled transport and lifecycle helper driver.
- Actual C07 **GUI-08 cutoff display remains UNVERIFIED**; earlier provider → SSE → compiled-client cutoff evidence retains its original scope.
- Missing numerical GUI timings and other unreported checklist subcases, including GUI-07 refusal, retain their earlier UNVERIFIED status. B3 approval does not silently enlarge owner-reported observations.

Only this evidence file and `C07_SNAPSHOT.md` are appended in the repository. Historical manifests, source/test identities and the frozen contract are preserved. The mandatory contract commit remains outstanding under the current no-commit instruction. Preservation/documentation verification covers SHA256, inventory, permissions, byte prefixes, actual appended diffs and direct whitespace checks including these untracked documents. **Next gate: independent Claude read-only review of these preservation/documentation changes, then owner decision. B4 and the next card remain unauthorized. C07/MS-01 remain OPEN.**
