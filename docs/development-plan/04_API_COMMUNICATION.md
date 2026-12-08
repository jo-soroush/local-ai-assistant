# RISE Local AI Coding Assistant
## Section 04 — API & Communication Development Plan

**Document ID:** RISE-DP-04\
**Version:** 1.0 — Planning baseline\
**Status:** Planning baseline; bounded C07/MS-01 status below; remaining section scope proposed\
**Date:** 2026-11-16\
**Related sections:** 01 User Interface · 03 Conversation & Memory · 07 Model & Inference · 08 Security & Governance · 09 Operations & Reliability

> This is a development plan, not a statement that the target features are implemented. Current-state observations are based on the November 2026 static Claude Code review provided by the team. That review did not execute the test suites or verify runtime behaviour. Reinspect the repository and run tests before implementation.

---

**Project authority.** This is the owner’s independent personal Local AI Coding Assistant, distinct from the separate Personal AI Coding Agent project. The owner-adopted [Master Plan](00_MASTER_PLAN.md) governs the working roadmap; CI is mandatory for V1 completion. RISE is not the owner or sponsor. RISE-specific infrastructure, policy and organizational approvals apply only to a proposed future RISE adoption, not ordinary personal development. Existing branding is retained; technical safety gates and individual task authorization remain required.

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27).

## RISE team integration applicability — draft

**Historical/current applicability.** Original 2026-11-16 source assessments, examples and diagrams below are historical, not fresh verification. Streaming/Stop and the bounded [C07 contract](../tasks/C07_TASK_CONTRACT.md) were completed under [owner-approved MS-01 closure, 2026-11-27](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27); G01–G11 remain **UNVERIFIED** mandatory MS-11/V1 checks. The owner-adopted personal roadmap remains distinct from proposed §18: **DRAFT / NOT OWNER-ACCEPTED**, team governance inactive, all 30 cards **PLANNED / NOT AUTHORIZED**. Team interfaces remain proposed pending owner acceptance, T01 freeze and separate card GO; no organizational adoption, infrastructure access or deployment permission is inferred. Historical sequencing does not waive applicable security controls or acceptance criteria.

**PLANNED / NOT AUTHORIZED.** The owner requests team development by John, Sahar and Philip. [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) is the single proposed successor delivery/sequence; [team API v1](../contracts/RISE_TEAM_API_V1.md) owns shared interface details. Current proposed cards: [T03](../tasks/team/RISE-T03.md) · [T06](../tasks/team/RISE-T06.md) · [T07](../tasks/team/RISE-T07.md) · [T08](../tasks/team/RISE-T08.md) · [T09](../tasks/team/RISE-T09.md) · [T10](../tasks/team/RISE-T10.md) · [T12](../tasks/team/RISE-T12.md) · [T15](../tasks/team/RISE-T15.md).

Keep legacy/C07 contracts unchanged; add distinct versioned conversation/agent/edit interfaces, authentication, operation policy, expiry/revocation, limits and safe correlation. All HTTP clients share validated endpoint/auth policy.

The final test policy permits existing mocks/FakeProvider, real local-model development tests and actual RISE verification; no mock/local PASS establishes RISE compatibility. Assignments rotate per card, with separate human reviewer, independent Claude review and owner acceptance. None of those future reviews/acceptances is claimed here. The personal-project origin, source-only observations and older future work packages below remain historical input; their conflicting future order/scope is explicitly reconciled by §18, not a second active sequence. MS-00/MS-01 and G01–G11 remain as recorded.

## 1. Purpose and outcomes

Provide a small, well-defined communication layer between the VS Code extension, the Python/FastAPI backend, and an owner-authorized local inference service. The layer must make long-running model requests understandable, cancellable, reliable, and—if the owner later authorizes gated network deployment—secure for internal users.

**Target outcomes**

1. Clearly versioned, validated API contracts and predictable errors.
2. Incremental response rendering and an explicit Stop action.
3. Reliable cancellation from UI through backend to the inference request.
4. Consistent timeout, disconnect, retry, and concurrency behaviour.
5. No accidental external transmission of source code or prompts.
6. A secure migration path from single-machine loopback to an owner-authorized internal server; RISE hosting is conditional on future adoption.
7. Diagnostics that explain what failed without logging source code or secrets.
8. Compatibility with the current `/v1/chat` endpoint during incremental rollout.

### 1.1 Scope

**In scope:** HTTP API contracts; request identifiers; Server-Sent Events (SSE); client parsing; cancellation; connection policy; concurrency limits; conditional queueing; authentication boundary; HTTPS and certificate trust; service health; operational diagnostics; tests.

**Out of scope for this section:** UI design details (Section 01); conversation persistence (Section 03); agent and tool semantics (Sections 05–06); selection and benchmarking of models (Section 07); enterprise-wide identity policy (Section 08); production monitoring stack selection (Section 09).

**Architecture rule:** Keep the current *VS Code Extension → FastAPI Backend → Local LLM* structure. The eight subsections below are responsibilities, **not eight separate services**.

---

## 2. Historical planning baseline: architecture as originally reviewed

### 2.1 Observed implementation

**Historical transport snapshot (2026-11-16).** The table and as-is flow below predate C07. Current chat also supports `/v1/chat/stream`, bounded SSE and Stop/disconnect cleanup under the [frozen C07 contract](../tasks/C07_TASK_CONTRACT.md); closure does not imply GPU-end timing or G01–G11 verification.

| Area | Current observation | Evidence to recheck |
|---|---|---|
| VS Code chat | Extension webview communicates with the extension host | `vscode-extension/src/webview.ts`, `extension.ts` |
| Client transport | HTTP JSON request; awaits entire response; timeout-only abort | `vscode-extension/src/client.ts` |
| Backend | FastAPI; request validation; consistent request IDs and error envelopes | `backend/app/main.py`, `schemas.py` |
| Public endpoints | `GET /health`, `GET /v1/model-info`, `POST /v1/chat` | `backend/app/main.py` |
| Prompt flow | Stateless request producing system + one user message | `backend/app/prompt.py` |
| Model access | Provider abstraction and Ollama adapter using non-streaming chat | `backend/app/llm/base.py`, `ollama.py`, `factory.py` |
| Binding | Backend and Ollama addresses constrained to loopback | `backend/app/config.py`, `main.py`, `vscode-extension/src/client.ts` |
| Files | Context read by the extension, not through server filesystem paths | `vscode-extension/src/workspace.ts`, `context.ts` |
| Security | Loopback restrictions and redirects refused; no backend auth/TLS yet | `client.ts`, `config.py`, `docs/LIMITATIONS.md` |
| Concurrent requests | No verified application-level in-flight cap or fair queue | `webview.ts`, `main.py`, `ollama.py` |
| Logging | Limited error logging and no established structured operational metrics | `backend/app/main.py` |
| Testing | Python and TypeScript tests exist, but last audit did not execute them | Existing test directories |

**Important distinction:** Earlier intent to enqueue requests is a *design choice*, not evidence that a functioning queue exists. Verify the current code before claiming implementation.

### 2.2 As-is flow

```mermaid
flowchart LR
    UI[VS Code Webview] --> EX[Extension Host]
    EX -->|POST /v1/chat, HTTP JSON| API[FastAPI on loopback]
    API --> PR[Prompt Builder]
    PR --> AD[Ollama Provider]
    AD -->|/api/chat, stream=false| OL[Local Ollama]
    OL --> AD --> API -->|Complete JSON reply| EX --> UI
```

**Current limitations to resolve:** a blank UI while generation runs; no user Stop; the model may continue running after client abandonment; no protection against overlapping UI sends; little timing visibility; server deployment unavailable until security design is approved.

---

## 3. Target logical architecture

```mermaid
flowchart LR
    subgraph D[Developer environment]
      UI[VS Code Webview\nStream / Stop / Status]
      EH[Extension Host\nRequest state]
      HC[HTTP Client\nSSE parser + AbortController]
      UI <--> EH
      EH <--> HC
    end
    subgraph S[FastAPI service: loopback now; internal host after security gate]
      MW[Request ID / Limits / Auth when remote]
      API[Versioned API\nJSON + SSE]
      PB[Prompt builder]
      PV[LLM provider interface]
      MW --> API --> PB --> PV
    end
    HC <-->|HTTP localhost now; HTTPS internal later| MW
    PV <-->|Controlled private connection| LLM[owner-authorized local inference]
```

**Separation of concerns**

- The **extension** owns user interaction, the active request, client cancellation, and access to local workspace files.
- The **backend** validates API messages, enforces request limits, builds prompts, streams typed events, records safe operational metrics, and propagates cancellation.
- The **provider adapter** translates backend operations to Ollama (or an approved replacement) and must not expose provider-specific details to the extension.
- The **inference server** generates tokens; it does not receive arbitrary developer filesystem paths.
- **Security** is an enforced requirement at every boundary, not an optional feature to add after remote deployment.

---

## 4. Subsystem 4.1 — API Design & Contracts

### 4.1.1 Goal

A minimal, stable, versioned interface that can be safely evolved without breaking the current extension.

### 4.1.2 Required capabilities

- Preserve `POST /v1/chat` response behaviour as a compatibility baseline.
- Keep `GET /health` and `GET /v1/model-info`, with clear meaning and no sensitive disclosures.
- Add a *separate* streaming route (`POST /v1/chat/stream`) only after its event schema has been documented and tested.
- Define strict request/response models, size limits, and validation errors.
- Include a request ID in all responses and stream events where practicable.
- Distinguish client-visible error messages from internal diagnostic details.
- Document API version policy and compatibility rules; avoid speculative `/v2` before needed.
- Generate OpenAPI for JSON endpoints; document SSE event semantics separately.

### 4.1.3 Proposed non-streaming contract (illustrative)

```http
POST /v1/chat
Content-Type: application/json
```

```json
{
  "message": "Explain this function",
  "context": null,
  "tool_results": []
}
```

```json
{
  "request_id": "server-generated-identifier",
  "reply": "Explanation text"
}
```

This example shows the *shape*, not a verified exact schema. Keep current field constraints and names when implementing; do not widen the accepted context or tool payloads silently.

### 4.1.4 Event contract candidate

**Historical, non-normative illustration:** neither this candidate table nor its framing example defines the completed C07 wire format. C07 uses its frozen `version:1` envelope (`start`, `token`, `done`, `error`); proposed new conversation/Agent routes use one distinct [shared team envelope](../contracts/RISE_TEAM_API_V1.md#shared-team-stream-envelope-v1), including its applicable event subsets. That proposal awaits acceptance/T01 freeze. Do not mix the examples into either parser or change C07 compatibility.

| Event | Fields | Meaning |
|---|---|---|
| `start` | `request_id` | Stream accepted; request identity established |
| `token` | `request_id`, `text` | Append text in receipt order |
| `done` | `request_id`, `finish_reason` | Terminal success (possibly a declared model cut-off) |
| `error` | `request_id`, `code`, `message` | Terminal failure; do not treat partial text as complete |

Use `Content-Type: text/event-stream; charset=utf-8`. A *versioned* envelope is recommended, but the exact version field is an implementation decision for AC-P0. Stream text must be treated as **data**, never as trusted HTML.

```text
 event: start
 data: {"request_id":"r-123"}

 event: token
 data: {"request_id":"r-123","text":"Hello"}

 event: done
 data: {"request_id":"r-123","finish_reason":"stop"}
```

Actual framing uses `event:` and `data:` lines followed by a blank line. Above is an example, not current backend output.

### 4.1.5 Acceptance criteria

- Existing `/v1/chat` tests remain passing.
- Invalid payloads receive stable, typed errors without leaking code or credentials.
- The stream contract is written down and covered by schema tests.
- Exactly one terminal event (`done` or `error`) is emitted on a normal connected stream.
- The extension ignores events for a request that is no longer active.

---

## 5. Subsystem 4.2 — Request & Response Management

### 5.1 Goal

Maintain identity and lifecycle state for each request, from pressing Send to success, error, or cancellation.

### 5.2 Required capabilities

- Allocate or validate a unique server request ID; attach it to safe logs and error responses.
- Maintain exactly one active request in the chat UI for the initial release.
- Reject or disable overlapping Send actions instead of letting responses interleave.
- Define lifecycle states: `idle → connecting → streaming → completed | failed | cancelled`.
- Ensure UI controls always return to a usable state on terminal completion or failure.
- Avoid blindly retrying non-idempotent or streamed requests.
- Continue enforcing backend request size and schema constraints.

### 5.3 Recommended error classes

| Category | Client behaviour |
|---|---|
| Validation failure | Explain invalid request; no retry |
| Backend unavailable | Connection error, manual retry available |
| Provider unavailable | Show model/backend error without internal stack trace |
| Busy / concurrency cap | Show busy state; no hidden automatic retry |
| Idle timeout | Explain stream stopped receiving data |
| User cancellation | Mark as cancelled, not as a generic failure |
| Truncated or malformed stream | Mark partial output as incomplete |
| Unauthorized / forbidden (remote) | Ask for approved sign-in/configuration; do not reveal tokens |

### 5.4 Acceptance criteria

- Exactly one active request per initial chat view.
- Correlation ID is included in backend logs and user-facing diagnostics where appropriate.
- Stale replies cannot be appended to a newer conversation.
- Every exit path clears busy state.

---

## 6. Subsystem 4.3 — Streaming & Cancellation

### 6.1 Goal

Show useful model output as it arrives and let the user stop an expensive or unwanted request.

### 6.2 Design

- Add `stream()` to the provider protocol without removing `generate()`.
- Implement streaming using Ollama's streaming HTTP interface in the Ollama adapter.
- Expose an SSE endpoint on FastAPI that relays *structured events*, not raw Ollama frames.
- Parse SSE incrementally on the extension side using streaming `fetch` response-body reads and a UTF-8 streaming decoder.
- Support arbitrary transport chunk boundaries (including split UTF-8 code points and split `data:` lines).
- Add user Stop with one `AbortController` per active request.
- On disconnect or cancellation, release server work and close the upstream Ollama request; verify that this actually stops generation on the deployed Ollama version.
- Separate **idle timeout** from **total request timeout**; avoid cutting off a healthy stream just because a fixed wall-clock deadline elapsed.
- Keep partial text visible but visibly mark `cancelled`, `error`, or `truncated` rather than falsely showing a complete answer.

### 6.3 Design constraints

- The stream route must not allow redirect-following that bypasses endpoint policy.
- Do not send prompt text to logs, telemetry or external services.
- Prefer SSE over WebSockets while the communication is server-to-client token output plus ordinary HTTP requests.
- Do not introduce agent events yet; reserve protocol extensibility without implementing them prematurely.
- A user cancellation should not silently cancel unrelated requests or reset unrelated UI states.

### 6.4 End-to-end test scenarios

1. Normal streaming with many token events followed by `done`.
2. One event split across several network chunks.
3. Two events coalesced in one chunk.
4. A Unicode character split across byte boundaries.
5. Connection drop before `done`; partial answer marked incomplete.
6. Provider emits an error after some tokens; partial answer marked failed.
7. User stops midstream; extension aborts and backend terminates upstream work.
8. Client disconnects without clicking Stop; server cleans up upstream work.
9. Silent upstream stalls; idle timeout triggers safely.
10. Existing non-streaming route remains functional.

### 6.5 Acceptance criteria

- Visible text updates *before* full generation finishes.
- Stop changes the UI to a cancelled state promptly and **measurably** stops upstream inference (not just rendering).
- No cross-request message mixing.
- No unhandled promise rejections or orphaned request state.
- Stream parsing works under randomized chunk splitting.
- Existing tests for `/v1/chat` continue to pass.

---

## 7. Subsystem 4.4 — Connection Management

### 7.1 Goal

Make connection problems diagnosable and prevent unsafe failovers or accidental external traffic.

### 7.2 Required capabilities

- Use one validated backend base URL policy across all extension requests.
- Default to loopback for local prototype development.
- Reject credentials embedded in URLs and reject unwanted redirects.
- Avoid accidental proxy routing for owner-authorized local model requests; document trust policy for extension-side fetch and backend HTTP clients.
- Make connect, read-idle and overall budget policies explicit rather than a single opaque timeout.
- Show whether a failure occurred before model generation or during it.
- Retry only safe, explicitly idempotent operations (for example a health check) where justified.
- Ensure connection cleanup runs on success, errors and cancellation.

### 7.3 Acceptance criteria

- A stopped, disconnected or timed-out request releases client resources.
- No automatic switch to an external AI endpoint.
- User sees distinct messages for backend unreachable, model unavailable and timed-out generation.
- Local loopback behaviour does not regress.

---

## 8. Subsystem 4.5 — Concurrency & Queue Management

**Proposed team scope:** the stage/queue ideas below are historical options, not a finalized general inference queue. The [team numeric limits](../contracts/RISE_TEAM_API_V1.md#proposed-numeric-limits) separately bound Agent runs and single-worker admission; T10 owns readiness/admission, with actual capacity evidence in T23. Limits remain proposals subject to T01 freeze and profile clamps; a queue needs its separate D-15 need/policy decision and authorization. C07 already supplies one active request per view, not a backend fair queue.

### 8.1 Goal

Avoid GPU overload and misleading timeouts while preserving fair access when multiple users share an owner-authorized server.

### 8.2 Two deployment stages

**Stage A — Current single-user prototype**

- Adopt one in-flight chat request in the extension immediately.
- Add a small configurable backend cap if measured load requires it.
- Prefer explicit `busy`/`429` or `503` results over an unbounded hidden wait.
- Measure inference latency and queue delay separately when the provider exposes sufficient signals.

**Stage B — RISE shared backend (conditional on proposed future RISE adoption)**

- Determine expected concurrent developers, GPU capacity and per-model throughput.
- Specify an admission policy: maximum running requests, bounded pending queue, maximum wait, and cancellation of queued requests.
- Implement fair treatment across users only when the actual identity and usage model is known.
- Return an explicit queued/busy status; do not disguise time in queue as inference timeout.
- Keep queues and request state isolated; avoid storing source code in a durable queue unless approved.

### 8.3 Owner policy decisions; RISE input only for proposed adoption

- Is **enqueue** mandatory, or is backpressure with a busy response acceptable for the first pilot?
- Per-user and global concurrency caps?
- Maximum queue depth and wait time?
- Priority for interactive chat vs automated tasks?
- How is cancellation handled for waiting vs running requests?

### 8.4 Acceptance criteria

- No unbounded growth in pending work.
- Running and waiting counts are observable without collecting prompt content.
- Queue cancellation frees the reserved slot and does not start cancelled jobs.
- Load tests demonstrate expected behaviour for the chosen policy.

---

## 9. Subsystem 4.6 — Authentication & Secure Transport

### 9.1 Non-negotiable deployment gate

**Never expose FastAPI on a non-loopback interface until authentication, authorization, trusted TLS and network policy are tested and approved by the owner under G-REMOTE; RISE approval is additional only for a proposed RISE deployment.** The present localhost-only policy is a deliberate safety boundary.

### 9.2 Required capabilities for remote deployment

- The owner decides whether a future deployment uses per-user tokens, an internal identity proxy, or SSO/OIDC.
- Validate every non-public API request, not only chat; `/health` may have a separate minimal policy.
- Store client credentials using VS Code `SecretStorage`, not ordinary workspace settings or webview HTML.
- Use HTTPS to internal hostnames with a trusted certificate chain approved for that deployment (RISE’s CA only for proposed RISE adoption); **do not disable certificate verification** as a workaround.
- Enforce an approved host allowlist and prevent redirecting secrets to another host.
- Apply server-side identity and authorization; browser-origin restrictions and CORS do not replace authentication.
- Avoid wildcard CORS. Configure only required origins, if any; a VS Code extension host may not require broad browser CORS at all.
- Ensure secrets never appear in log records, errors, query strings or diagnostics.
- Set sensible binding defaults; remote binding must be an explicit, gated configuration.
- Verify whether Remote-SSH and dev containers change where the extension host runs and what `127.0.0.1` refers to.

### 9.3 Acceptance criteria

- Unauthenticated requests are rejected on the remote service.
- Insufficient privileges are rejected even with a valid token.
- Invalid certificates and unapproved destinations fail closed.
- Tokens are inaccessible to the webview and never copied to output logs.
- Redirects are blocked where they could leak context or credentials.
- Default installation remains securely loopback-only until authorized deployment.

### 9.4 Explicit exclusions

- No production SSO design before the target identity requirements are known; RISE infrastructure is relevant only for proposed RISE adoption.
- No accepting arbitrary certificates, self-signed trust bypasses or plaintext HTTP over the LAN.
- No use of commercial cloud API gateways without explicit authorization and on-prem compatibility.

---

## 10. Subsystem 4.7 — Service Health & Discovery

### 10.1 Goal

Clearly distinguish that the API process is alive from whether it is ready to perform inference.

### 10.2 Recommended endpoints

| Endpoint | Semantics | Release choice |
|---|---|---|
| `GET /health` | Liveness: FastAPI process responsive | Preserve existing route; confirm existing semantics |
| `GET /v1/model-info` | Current configured provider/model metadata | Preserve; minimize sensitive server details |
| Readiness check | Backend can reach configured inference provider and required model | EVALUATE dedicated route or explicit readiness field |

### 10.3 Design rules

- Do not execute expensive model inference on every liveness probe.
- Cache or bound readiness checks to avoid creating load storms.
- Authentication requirements for readiness depend on infrastructure, not on convenience.
- Avoid disclosing internal addresses, access tokens, configuration secrets or confidential filenames.

### 10.4 Acceptance criteria

- A live API with disconnected Ollama reports **live but not ready**.
- The extension can display an actionable, non-sensitive status.
- Health probes are cheap and do not create model jobs.

---

## 11. Subsystem 4.8 — API Monitoring & Diagnostics

### 11.1 Goal

Collect enough performance and failure data to debug the pilot **without** collecting code or confidential prompts.

### 11.2 Minimum telemetry fields

| Allowed operational metadata | Never log by default |
|---|---|
| Timestamp | Raw prompts or responses |
| Request ID | Source-code excerpts or file contents |
| Route and status | Authorization headers and tokens |
| Total duration and first-token latency | Full workspace paths where not necessary |
| Provider name/model ID if approved | Attached file names if considered confidential |
| Error category | Unredacted stack traces returned to users |
| Running/queued counts | Conversation transcripts |

- Make logs structured and redact sensitive values.
- Separate connection time, model wait, first token and total generation time where measurable.
- Add tests proving request payloads and credentials are not logged.
- Define log retention and access controls with Section 08 and Section 09.
- Add backend and extension tests to CI; include static/type checks already established in the repo.

### 11.3 Acceptance criteria

- Each failed request has enough metadata to correlate extension and backend diagnostics.
- Privacy tests confirm bodies and secrets are absent from logs.
- Metrics have controlled cardinality (do not use full path/prompt/user message as labels).
- A documented support procedure exists for backend unreachable, provider unavailable, slow first token and broken stream.

---

## 12. Delivery roadmap: AC-P0 through AC-P7

**Historical section packages.** AC-P0–AC-P7 and their original dependency/priority labels are retained as planning history, not a second active roadmap or implementation GO. Proposed team scheduling uses [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) and T03, T06, T07, T08, T09, T10, T12 and T15 (linked above), with separate owner authorization and the existing acceptance/security gates. Recorded MS-00/MS-01 completion is not reopened, and unrelated packages are not declared complete.

> **P0 / P1 in subsection tables represent priority; AC-P0…AC-P7 below are delivery milestones.** Milestones are sequenced for dependency management, not necessarily calendar weeks.

### AC-P0 — Contract inventory and design freeze (P0, ADOPT)

**MS-00 reconciliation:** Existing endpoint/source/test baseline verification is COMPLETE. The bounded C07 stream/error contract and Streaming/Stop implementation are owner-accepted under MS-01 (verification §6); broader AC-P0/AC-P1/AC-P2 scope is not thereby marked complete.

**Goal:** Record existing API and message schemas before changing transports.

**Tasks**

1. Reinspect `backend/app/main.py`, `schemas.py`, `llm/base.py`, and extension `client.ts` to capture actual behaviour.
2. Run existing test suites and record baseline pass/fail results.
3. Document `/v1/chat` compatibility guarantees and typed error envelope.
4. Specify the SSE event schema, terminal-event rules and request state model.
5. Identify explicit bounds for event size, request size and safe error text.

**Acceptance:** documented contract; tested baseline; no production feature changed; known open design decisions recorded.

**Files likely affected:** documentation and tests initially; implementation files only in subsequent milestones.

**Out of scope:** new frameworks, changes to model selection, changing backend networking.

### AC-P1 — Incremental streaming (P0, ADOPT)

**Goal:** Visible partial output while the model runs.

**Tasks**

1. Extend `LLMProvider` with `stream()` while retaining `generate()`.
2. Add Ollama streaming adapter and bounded error handling.
3. Add `POST /v1/chat/stream` using the AC-P0 SSE schema.
4. Implement an incremental UTF-8/SSE client parser.
5. Show progressive text without injecting untrusted HTML.
6. Keep the existing non-streaming route unchanged.

**Acceptance:** partial output visible before completion; correct event ordering; strict terminal handling; split-chunk tests; existing route tests pass.

**Files likely affected:** `backend/app/llm/base.py`, `ollama.py`, `main.py`, `schemas.py`, `vscode-extension/src/client.ts`, `extension.ts`, `webview.ts`, tests.

**Risks:** buffering in intermediary layers; malformed frames; timeout decisions; extra token-count pre-check delays.

### AC-P2 — Cancellation and in-flight state (P0, ADOPT)

**Goal:** Reliable Stop behaviour and no overlapping messages.

**Tasks**

1. Add one in-flight guard in extension/webview.
2. Couple Stop to the active request's `AbortController`.
3. Abort the provider stream on client disconnect and release resources.
4. Distinguish `cancelled`, `failed` and `completed` in UI state.
5. Check actual Ollama cancellation rather than assuming disconnect frees GPU.

**Acceptance:** Stop visibly works and upstream inference stops in a measured manual test; requests do not interleave; multiple stop clicks are harmless.

**Dependencies:** AC-P1.

### AC-P3 — Timeouts and connection reliability (P0, ADOPT)

**Goal:** Consistent lifecycle on slow links, model failure and disconnect.

**Tasks**

1. Separate connection, idle and optional hard deadline policies.
2. Map provider exceptions to typed client errors without secret leakage.
3. Confirm redirect and host restrictions remain enforced.
4. Handle malformed streams, reconnect assumptions and explicit retry rules.
5. Measure token-count pre-check overhead, but do not remove it without evidence.

**Acceptance:** deterministic timeout and disconnect tests; no invisible failed or half-finished chats; no unexpected external traffic.

**Dependencies:** AC-P1/AC-P2.

### AC-P4 — Admission control and bounded queue policy (P1, EVALUATE)

**Goal:** Prevent overload while supporting the desired concurrent-user experience.

**Tasks**

1. Record local load measurements and initial limits.
2. Choose fail-fast vs bounded enqueue based on owner-approved capacity and user expectations.
3. Introduce configurable running/pending limits and cancellation semantics only if required.
4. Expose queue/busy outcomes with request IDs and safe metadata.
5. Test load and cancellation under saturation.

**Acceptance:** no unbounded waiting; fair policy documented if multi-user; clear errors; benchmark results included.

**Dependencies:** AC-P2/AC-P3; Owner concurrency and infrastructure decisions.

### AC-P5 — Remote-server security gate (P0 *before any network exposure*, ADOPT)

**Goal:** Owner-approved secure connection to a separate internal backend; RISE hosting additionally requires organizational adoption approval.

**Tasks**

1. Confirm server topology, allowed hostnames, TLS/internal CA and identity provider.
2. Design and test authentication/authorization for all sensitive routes.
3. Store credentials in SecretStorage and prevent webview exposure.
4. Apply strict HTTPS and destination validation for non-loopback.
5. Restrict bind interfaces, redirects, allowed hosts and network access.
6. Test negative paths: missing/expired token, wrong host, untrusted certificate, privilege mismatch.

**Acceptance:** no unprotected non-loopback bind; security tests and owner approval; RISE approval additionally for proposed RISE adoption; localhost defaults still work.

**Schedule:** May be developed in parallel once requirements are confirmed. **Must finish before remote deployment irrespective of its numeric position.**

### AC-P6 — Health, readiness and diagnostics (P1, ADOPT)

**Goal:** Support troubleshooting without code leakage.

**Tasks**

1. Preserve liveness and model-info contracts.
2. Add readiness with bounded/cached provider checks if needed.
3. Expose actionable statuses in extension.
4. Document basic troubleshooting steps.
5. Define authentication and exposure policy for diagnostic endpoints.

**Acceptance:** live vs ready distinguished; health checks are cheap; no leaked host/secret data.

### AC-P7 — Observability, CI and verification (P1, ADOPT)

**Goal:** Repeatable confidence in API behaviour and performance.

**Tasks**

1. Structured request logs with IDs, durations and error codes, no content.
2. Instrument first-token latency and total duration.
3. Add CI for backend and extension test suites, static checks and basic dependency validation.
4. Test that logs never contain prompt bodies, API keys or file contents.
5. Record performance baselines and publish a concise verification checklist.

**Acceptance:** clean CI; redaction tests pass; correlation across client/backend works; measured latencies reported (no invented targets).

---

## 13. Dependencies and work boundaries

| Other section | Shared responsibilities | Primary owner |
|---|---|---|
| 01 User Interface | Stop button, progressive display, user-visible connection status | Section 01 owns presentation; 04 owns transport/lifecycle |
| 02 Workspace & Context | Request-scoped context fields, size and privacy validation | Section 02 owns file permissions; 04 owns envelope/limits |
| 03 Conversation & Memory | Multi-turn message schema and request identity | Section 03 owns transcript; 04 owns delivery and versioning |
| 05 Agent Orchestration | Future tool events and long-running steps | Section 05 owns agent semantics; 04 owns transport |
| 06 Tools & Code Editing | Approval messages and non-idempotent operations | Section 06 owns edits; 04 guarantees message integrity |
| 07 Model & Inference | Streaming adapter, cancellation propagation, provider failure map | Section 07 owns inference; 04 owns API/client protocol |
| 08 Security & Governance | Identity, access policy, TLS, audit rules | Section 08 sets policy; 04 enforces it at interfaces |
| 09 Operations & Reliability | Limits, metrics, health, deployment, CI | Section 09 owns deployment and ops standards |

**Avoid duplicated ownership:** A feature may involve multiple sections, but its validation logic should have one canonical implementation.

---

## 14. Security and privacy threat checklist

| Threat | Control to design/test | Phase |
|---|---|---|
| External prompt exfiltration | Endpoint allowlist; no cloud fallback; inspect redirect/proxy behaviour | AC-P0, AC-P3, AC-P5 |
| Unauthenticated LAN access | Mandatory remote auth, fail-closed bind | AC-P5 |
| Credential interception | HTTPS with trusted internal CA; never disable verification | AC-P5 |
| Token exposure in UI/logs | SecretStorage and redact all headers | AC-P5, AC-P7 |
| Event content rendered as script | Treat model text as text, not HTML | AC-P1 |
| Infinite/stalled stream | Idle timeout and bounded cleanup | AC-P1–P3 |
| GPU starvation | In-flight/queue limits and cancellation | AC-P2, AC-P4 |
| Cross-user data confusion | Correlation IDs and future per-user authorization | AC-P2, AC-P5 |
| Sensitive log content | Explicit no-body logging tests | AC-P7 |
| Misleading user approval | Keep edit permissions independent of transport | Section 06 |

**Fail closed:** If remote host trust, authorization, or certificate policy is unclear, retain the current loopback-only mode.

---

## 15. Test plan and evidence requirements

### 15.1 Unit tests

- Pydantic request and response limits, bad types and unexpected fields.
- SSE serialization: `start`, `token`, terminal `done`/`error`, special characters, Unicode and empty chunks.
- Client parsing with arbitrary chunk boundaries and malformed events.
- State machine transitions: started, streaming, cancelled, error and completed.
- Abort idempotence and stale-response rejection.
- Read-idle vs total timeout behaviour.
- Auth negative cases once AC-P5 is introduced.

### 15.2 Integration tests

- Streaming from mocked Ollama to FastAPI to a client test.
- Provider failure before first token and after several tokens.
- Stream disconnect closes upstream transport.
- Non-streaming `/v1/chat` backward-compatibility.
- Model unavailable while FastAPI stays live.
- Queue saturation and cancellation if AC-P4 is adopted.
- Remote HTTPS and invalid-certificate behaviour in an approved test environment.

### 15.3 Manual acceptance tests

- Run against the actual approved local model and record time to first visible token.
- Generate a long response, press Stop, and verify inference stops (using supported provider observability or measured server activity).
- Disconnect backend during generation and check user-visible failure state.
- Switch between visible and hidden webview while stream is active; ensure no lost or wrong-order messages.
- Confirm sensitive source text does not appear in logs or diagnostic panels.
- Test on approved macOS, Linux and Windows extension-host environments if selected by the owner.

### 15.4 Evidence format

For each milestone, report **commit/branch**, commands executed, tests **passed/failed/skipped**, measured results, unsupported claims, residual risks and a go/no-go decision. A code review alone is not runtime verification.

---

## 16. Owner deployment decisions; conditional RISE requirements

1. **Deployment location:** local machine, internal GPU server, Remote-SSH or dev container? Where does the extension host actually execute?
2. **Approved inference server:** Ollama, vLLM or another; exact model tags and supported cancellation/streaming capabilities.
3. **Transport requirements:** internal DNS, HTTPS, corporate/internal CA and allowed ports.
4. **Identity:** per-user tokens, SSO/OIDC, reverse proxy or an existing organizational identity solution only if such adoption is proposed.
5. **Concurrent usage:** expected number of users, acceptable waiting time, GPU capacity, model-instance count.
6. **Queue policy:** bounded enqueue vs fail-fast, fairness, per-user limits and cancellation semantics.
7. **Logging and data retention:** which operational metadata may be stored and for how long?
8. **Client environments:** macOS, Linux, Windows, Remote-SSH and development containers in scope?
9. **Security review process:** who approves opening the backend beyond loopback?

These are **open questions**, not blockers for the local Streaming + Cancellation milestone.

---

## 17. Prioritized acceptance checklist

### First delivery: local Streaming + Cancellation

- [ ] Baseline source/contract and tests verified.
- [ ] Versioned SSE event contract agreed.
- [ ] Ollama adapter streams incrementally.
- [ ] Backend exposes stream route and leaves `/v1/chat` intact.
- [ ] Extension parser handles split UTF-8/events.
- [ ] User sees text incrementally.
- [ ] Stop aborts current request and provider work.
- [ ] UI blocks overlapping sends and correlates request IDs.
- [ ] Mid-stream failures and cut-offs are explicitly labelled.
- [ ] No prompt/secret logging; security bounds preserved.
- [ ] Automated tests pass and manual inference results documented.

### Deployment gate: separate server (RISE only if adoption is proposed)

- [ ] Network placement and approved inference host documented.
- [ ] HTTPS and certificate trust verified.
- [ ] Identity and authorization implemented and tested.
- [ ] Non-loopback binding requires explicit secure configuration.
- [ ] Destination and redirect restrictions tested.
- [ ] Credential storage and redaction reviewed.
- [ ] Concurrency/admission policy agreed for expected load.
- [ ] The personal project owner signs off under G-REMOTE; RISE security/infrastructure sign-off is additional only for proposed RISE adoption.

---

## 18. Decision register

| Decision | Status | Rationale / trade-off |
|---|---|---|
| Keep FastAPI and HTTP JSON baseline | **ADOPT** | Proven current separation; low migration risk |
| Add SSE stream endpoint beside existing chat | **ADOPT** | Minimal new transport, preserves compatibility |
| Propagate cancellation to inference | **ADOPT** | Saves resources; requires measured validation |
| One active request per chat view initially | **ADOPT** | Prevents cross-request UI corruption |
| Run backend remotely without auth/TLS | **AVOID** | Breaks security boundary |
| Bounded enqueue for shared model | **EVALUATE** | Depends on owner-approved capacity and fairness requirements |
| New WebSocket stack | **AVOID for now** | Not justified for one-way token streams |
| Enterprise SSO implementation before identity decision | **WATCH** | Do not invent an identity architecture |
| Agent/tool protocol now | **WATCH** | Keep stream extensible; do not implement speculative events |
| Persist prompts for debugging | **AVOID by default** | Confidential data exposure with little demonstrated benefit |

---

## 19. Definition of Done for Section 04

Section 04 is **not** complete merely because SSE is added. The section's baseline is considered delivered when:

1. API contracts and error semantics are documented and version-safe.
2. Streaming and cancellation work in automated and real-model tests.
3. Client request identity, disconnection and timeout handling are reliable.
4. Load behaviour is bounded for the intended environment (or a documented single-user limit remains).
5. Health/readiness and safe diagnostics are adequate for the pilot.
6. Tests and CI guard against regressions.
7. **If deployed off-loopback:** secure transport, authentication, authorization and infrastructure sign-off are complete.
8. No sensitive source code or user secrets leave owner-authorized local/on-premises infrastructure.

**Current disposition:** bounded C07 stream-contract, transport and cancellation work is owner-accepted under MS-01 on 2026-11-27 (verification §6). The original AC-P0 → AC-P1 → AC-P2 sequence above remains historical planning scope; broader API work, MS-02 and later milestones are not started or authorized by this decision. Do not start with an Agent framework, a database, or a network-facing server.

---

## 20. Document maintenance

- Owner: Personal project owner.
- Status: supporting plan under the owner-adopted Master Plan; any future RISE deployment requires separate organizational review.
- Update after every implemented milestone with commit references, measured results and any changed assumptions.
- Keep this plan in `docs/development-plan/04_API_COMMUNICATION.md`.
- Do not mark a planned feature as implemented until source code and tests support the claim.
