# RISE Local AI Coding Assistant — 04 API & Communication

**Document ID:** RISE-DOMAIN-04  
**Revision:** 1.0 — rebuilt technical design, 2026-12-10  
**Status:** Proposed for team review; not implementation authorization or executed evidence.  
**Repository destination:** `docs/development-plan/04_API_COMMUNICATION.md`

## 1. Purpose and authority

Provide a reliable, bounded and secure communication layer between the VS Code extension host, the existing FastAPI backend and approved local/on-premises inference runtimes. Preserve the implemented chat interfaces while enabling authenticated conversations, read-only Agent turns, manual edit proposals, cancellation and safe operational diagnostics.

This document describes communication responsibilities and integration behavior. It is not a second API specification, a separate roadmap or an authorization record. Exact wire schemas, identifiers, event subsets, status/error mappings and numerical limits belong to the shared contract; exact frozen behavior belongs to the existing accepted contracts and fixtures.

| Authority | Revision | Responsibility |
|---|---|---|
| `RISE_MASTER_PLAN_v4.md` | v4 | Product scope, architecture, capabilities, decisions and gates |
| `RISE_DEVELOPMENT_CARDS_v3.md` | v3 | Executable scope, dependencies, tests and acceptance |
| `RISE_TEAM_API_V1_v3.md` | v3 | Proposed sole shared team API v1 and internal interfaces; acceptance through T01 |

Master Plan §§4, 6, 8–12 and 14; Cards T01, T03a/b, T06, T07a/b, T08a/b, T09, T10, T11b, T12a/b and T15a/b; and Team API §§2–17 are the principal inputs. The frozen legacy `/v1/chat` and C07 `/v1/chat/stream` contracts remain unchanged; preserve `../tasks/C07_TASK_CONTRACT.md` and the relevant evidence in `../VERIFICATION.md`. T01 verifies exact schemas, methods, bounds and compatibility against a pinned source snapshot. Use document revision and card IDs rather than deleted per-card paths; settle canonical document placement during baseline adoption. Conflicts block affected work until explicitly reconciled. Existing effective safeguards and Harness restrictions remain until their accepted replacement exists.

## 2. Scope and reported baseline

| Area | Reported existing behavior | Target first-release behavior |
|---|---|---|
| Public API | `/health`, `/v1/model-info`, `/v1/chat`, `/v1/chat/stream` implemented | Preserve existing accepted compatibility; introduce distinct versioned team routes |
| Streaming and Stop | C07 implemented within accepted transport/lifecycle scope | Preserve C07; common validated parser for new conversation/Agent event subsets |
| Identity and policy | Loopback prototype, no product authentication/project policy | Restricted Local, Authenticated Local and separately gated Approved Remote |
| Endpoint handling | Loopback configuration; existing Ollama adapter | Approved endpoint policy for both hops, provider-neutral selection and TLS when required |
| Errors and diagnostics | Request IDs and limited logging | Typed safe errors and one shared structured diagnostic format |
| Readiness and admission | Existing liveness; readiness and bounded admission absent | Separate bounded readiness, active capacity limits and fail-fast busy outcome |
| Conversation and Agent | No host-owned multi-turn history or structured Agent loop | Versioned conversation/Agent communication with bounded ephemeral backend state |
| Editing | No implemented native write workflow | Bounded proposal/permission/audit interfaces with separate native approval |

This table is a reported baseline, not a fresh source inspection or test execution. In the recorded isolated experiment, legacy non-streaming disconnect did not stop upstream generation. C07 closure does not establish physical GPU termination, actual RISE compatibility or outstanding GUI acceptance.

**Exclusions:** provider-specific public endpoints, direct webview-to-backend/model access, arbitrary URLs or filesystem routes, product shell/terminal execution, cloud inference, new services or brokers, durable conversation/run state, automatic retries/replay of dispatched Agent/edit operations, Auto Mode and Web Search in the first release. Queueing remains conditional under D-15.

## 3. Communication architecture and ownership

```mermaid
flowchart LR
    W[VS Code Webview] <-->|Validated UI messages| H[Extension Host]
    H --> C[Typed HTTP/SSE Client]
    S[SecretStorage] --> C
    C <-->|Approved HTTP or HTTPS| A[FastAPI API Boundary]
    A --> P[Identity and Project Policy]
    P --> B[Validation, Admission and Run State]
    B --> V[Provider-neutral Interface]
    V <-->|Approved upstream transport| M[Inference Runtime]
    A -.-> L[Safe Diagnostics]
    V -.-> L
```

The diagram represents the target logical arrangement, not the current deployed topology. These responsibilities do not imply additional deployable services.

| Boundary | Ownership and constraints |
|---|---|
| Webview ↔ host | Presentation and validated messages; no raw credential, trusted approval, HTTP authority or file access in webview |
| Extension host / HTTP client | Session/run correlation, validated serialization/parsing, consent, SecretStorage, approved endpoint and cancellation; no provider protocol or server authority |
| FastAPI | Server-derived identity, operation policy, strict validation, admission, bounded ephemeral observations, versioned prompt, safe errors/diagnostics and provider dispatch |
| Provider adapter | Normalize approved runtime protocol, capability/readiness/token accounting, failures and cancellation observations; no authorization or workspace tool execution |
| Inference runtime | Execute approved profile only; no direct developer filesystem or trusted tool/permission decision |

Workspace access, Agent orchestration and native Apply/Undo stay in the extension host. Ordinary conversation history also stays there. The backend may hold only the approved bounded short-lived run state; it is not a second Agent loop or a transcript database. Request fields, UI messages, model output and tool observations are untrusted data.

## 4. Functional design

### 4.1 API compatibility and evolution

- Inventory the accepted existing route methods, payloads, response/error envelopes, SSE framing, ordering and limits at T01. Do not reconstruct them from the new API draft or change existing wire behavior to simplify the new implementation.
- Preserve the existing authorized clients and C07 parser. New team routes use the proposed `/v1/team/` namespace and JSON/event version `v: 1`; API document revision v3 does not mean protocol version 3.
- Use one shared discriminated parser for new conversation/Agent stream subsets and one reviewed contract revision across Python and TypeScript. Unknown versions/fields/types must not silently widen behavior.
- In authenticated modes, apply identity and policy to applicable existing endpoints as well as new endpoints; compatibility does not grant an authentication bypass. Keep minimal public liveness as defined in the accepted contract. Review any necessary security/error compatibility change explicitly in T01/T07/T08.

The following is a navigation map of the proposed Team API §5, not a new route specification. All route shapes and exact status semantics await T01 acceptance.

| Proposed interface | Purpose | Owning card(s) |
|---|---|---|
| `POST /v1/team/policy` | Effective policy/profile/allowed operations | T08a/b |
| `GET /v1/team/readiness` | Bounded inference readiness and admission status | T10 |
| `POST /v1/team/chat/stream` | Single conversation turn | T12a/b |
| `POST /v1/team/agent/turn` | One initial or continuation model step | T15a/b |
| `POST /v1/team/runs/{run_id}/cancel` | Bound-run invalidation/cancellation request | T12a/b, T15a/b, T17 as applicable |
| `POST /v1/team/edit/propose` | Single-existing-file proposal, no mutation | T19 |
| `POST /v1/team/edit/permission`, `POST /v1/team/edit/audit` | Fresh permission check and safe native audit; proposed interfaces may be consolidated by review | T08a/b, T19–T22 as applicable |

No admin HTTP route, model-picker API, arbitrary tool endpoint or first-release Auto/Web endpoint. T21 supplies a refusing design/stub only; T22 functional Apply/Undo requires G-WRITE. This domain grants no write authorization.

### 4.2 Request validation, correlation and replay

- Serialize and validate closed request/response/event schemas from Team API §6. Reject unknown or duplicate keys, invalid UTF-8/IDs/types, non-finite numbers, excessive nesting and byte/frame limits; bound reads before unrestricted allocation. Keep Python/TypeScript validation consistent and sanitize framework validation errors.
- The host creates local attempt and session identifiers; the backend creates authoritative request, run, turn and call identifiers and assigns stream sequence. Bind returned request IDs to the correct host attempt after response; before response use local correlation only. IDs are not credentials or membership proof.
- Bind every live run to server-derived principal/project, session, mode, effective policy/profile and credential validity. Recheck access and exact identity/turn/call/sequence binding for continuations, results and cancel. Atomically claim/advance a turn before provider dispatch; refuse duplication, concurrent continuation, expired or inaccessible runs and stale policy without leaking other users' state.
- T01 defines finite server-controlled clock-skew and replay settings, accepted window and bounded nonce capacity. Reserve relevant attempts atomically until no longer acceptable; configuration changes must not reopen an existing reservation. Fail closed at capacity, not by evicting valid reservations. Excessive future skew returns distinct safe `clock_skew`; never bypass replay protection. Fixture timing values are not product defaults.
- Keep only bounded minimal replay metadata separately from content-bearing run state; purge run state on terminal, invalidation, cancel or expiry and release associated resources. Worker/restart consistency and revocation behavior require evidence; do not claim durable or distributed replay protection from process-local tests.

### 4.3 Streaming, lifecycle and cancellation

New team streaming uses the accepted Team API §9 event envelope. The host validates UTF-8, framing, event/type agreement, limits, identities, version and contiguous sequence before dispatching untrusted text or staging a tool batch. C07 framing and error semantics remain separate and frozen.

| New event | Intended handling (contract owns exact schema) |
|---|---|
| `turn_start` | Bind the accepted stream/turn to expected request, run and policy/profile/prompt versions |
| `text_delta` | Append bounded untrusted text to the matching active turn |
| `tool_batch` | Agent only; stage validated ordered tool proposals; never execute on receipt alone |
| `turn_end` | One logical turn outcome; chat cannot await observations; Agent awaiting observations ends the HTTP turn, not the run |

- Handle split UTF-8, arbitrary chunk boundaries, CRLF and coalesced frames; reject malformed, unknown, oversized, duplicate, reordered, mismatched and post-terminal events. No automatic reconnect, Last-Event-ID resume or replay. An accepted awaiting-observations terminal is required before dispatch of a staged batch; failed/stopped turns discard it.
- Maintain a single active host operation per view and distinguish HTTP turn termination from logical run termination. Clear busy exactly once at the logical terminal. Partial text on error, Stop or unexpected disconnect must remain visibly incomplete; missing wire terminal must not be fabricated as a server success.
- Host Stop aborts active HTTP/local tool work, invalidates the attempt and ignores late events. For a known bound team run, use the contract cancel request, including observation-wait state; backend rechecks access, signals cancellation and purges state. Before receipt of run ID, abort transport and discard stale output. Repeated local Stop is harmless. No automatic retry of possibly dispatched work.
- Observe connection closure, abort attempt, resource release and actual upstream generation termination as separate facts. Cancel acknowledgement or `run_unavailable` is not proof of GPU stop. Record upstream stop as yes/no/unverified using appropriate evidence. Preserve separate legacy disconnect limitations.
- Enforce independent connect, idle, total and applicable absolute-run deadlines with finite validated limits. Heartbeats, if approved, do not fake progress or extend total deadline. D-11 evaluated limits and T01 schema govern new work; do not invent defaults.

### 4.4 Authentication, authorization and approved transport

| Mode | Effective authority | Transport |
|---|---|---|
| Restricted Local | Explicit fixed server synthetic identity/project; approved read-only profile; no real token or edit grant | Enforced loopback on applicable hops |
| Authenticated Local | Real individual token, current project membership and allowed operation | Enforced loopback, approved credential lifecycle |
| Approved Remote | Real identity/policy plus independently approved topology and data/transport controls | HTTPS, trusted CA, allowlisted host/port, G-REMOTE before non-loopback use |

- Mode is trusted configuration, not a client payload privilege switch. Failed/missing/expired/revoked authentication never falls back to Restricted Local. No credential override of synthetic identity. Cached policy is a UI hint, not a grant. Intersect server permissions with host file/consent/native-approval restrictions.
- T01 accepts the common Logging/Authentication interface before T03/T07 implementation. Reuse compatible Sahar prototype components under approved contribution terms: opaque random tokens, SHA-256 verifiers, Bearer validation and host SecretStorage. Replace admin HTTP issuance with the agreed authorized local operator CLI for issue/rotate/revoke; no default admin key, plaintext stored tokens or CLI exposure as Agent tool.
- Registry access restricted to backend/authorized management process; atomic concurrent updates, one-time secret display, approved secure delivery and secret-free administrative audit. T07a resolves exact token lifetime, bounded revocation latency, active-run invalidation, locking, worker consistency and delivery before affected implementation. No invented timing or topology. Recheck authorization at applicable operations, invalidate revoked/stale runs and reject new calls/results; host discards late outputs and refuses new local actions after known invalidation.
- Retrieve bearer from host SecretStorage only for approved authenticated requests. No raw bearer in settings, URLs, workspace, Git, VSIX, webview, errors or logs; reject ambiguous credentials. Verify credential replacement/removal and project/account/endpoint invalidation; no automatic insecure fallback.
- Apply endpoint policy independently to extension→backend and backend→inference. No redirects, TLS verification bypass, downgrade, unapproved proxy/egress, arbitrary URL/model override, hidden cloud fallback or runtime download. Validate actual bind and host placement, including remote extension hosts; do not infer loopback from UI machine. G-REMOTE and actual topology/CA/data approval precede remote activation.

### 4.5 Readiness, admission and provider communication

- Keep `/health` minimal liveness and separate from bounded, non-mutating readiness. The proposed readiness route is `/v1/team/readiness` (Team API §5), not an additional `/v1/ready` contract. T01 reconciles any earlier shorthand and accepts the exact route; T10 owns implementation and evidence. Distinguish backend unreachable, provider unavailable, model missing, invalid configuration, required capability unavailable and busy. Avoid raw upstream addresses/errors or expensive unbounded readiness probes; bounded caching only if justified.
- Reserve active capacity atomically, enforce finite global/per-principal/request/session limits and release resources on every exit. Bound live run state separately from generation slots; awaiting observations does not hold a generation slot. Initial admission is fail-fast `busy`; a queue is not assumed to exist. D-15 seven concurrent submissions is provisional, not seven concurrent generations. No durable source queue; actual approved GX10 measurements determine capacity/overload/fairness/cancel behavior.
- Use the existing provider abstraction; add only required neutral generation, stream, counting/readiness and structured-turn capabilities as owning cards require. Server chooses approved profile/configuration; no client-supplied runtime, model or endpoint authority. Unknown required capability refuses the operation rather than switching models. Keep vendor-specific parsing/errors/IDs in adapters.
- T06 verifies all four Ollama context-overflow paths (stream, probe, token count, non-stream chat), old and newer error form including missing count, unrelated HTTP 400 control and exact frozen mappings. No invented counts or silent truncation. T11b adapts approved actual RISE protocol after applicable gates; local/FakeProvider success cannot establish target compatibility.

### 4.6 Errors, diagnostics and recovery

Use Team API §§10 and 14 as the sole new error/event vocabulary. Preserve frozen route errors separately. Before stream headers use safe typed JSON failure; after headers use the applicable safe terminal where possible. Map provider faults inside the adapter and never forward raw provider exceptions or framework request echoes. Host-only failures are classified locally, not falsely attributed to backend responses.

Distinguish schema/size/context/limit failure, clock skew and replay, identity/policy denial, stale or unavailable run, busy versus budget exhaustion, connection/model/readiness failure, malformed stream and timeout. Provide actionable safe UI descriptions. Do not reveal existence of another principal's run, auto-retry a possibly dispatched operation or use log failure as permission.

One versioned allowlisted diagnostic envelope spans host, HTTP client, backend and adapter; administrative CLI uses the agreed safe audit interface. Record component/stage/terminal, safe error, server-owned correlation and identity where applicable/authorized, model/profile/prompt version and bounded metrics. Use local monotonic durations; distinguish first upstream token versus first visible token, roundtrip versus measured inference, estimated/unavailable counts and actual cancel observation. No cross-clock latency inference or fabricated upstream trace. Required coverage L-01–L-04 and L-06–L-09 starts in T03a/b; L-05 extends through feature cards. JSONL persistence and content logging remain off pending applicable D-13 decisions; no credentials in any mode, raw paths, request bodies, prompts, source, transcript, diff, query or raw exception/configuration in default logs. Logging failures must not alter authorization or request outcomes. No external monitoring upload.

## 5. Delivery traceability

| Card | Domain contribution |
|---|---|
| T01 | Frozen compatibility, shared API, schemas, identifiers, error mapping, initial bounded limits and clock-skew/replay settings |
| T03a/b | Shared safe diagnostics and request correlation across backend, adapter, host and HTTP client |
| T06, T11a/b | Provider abstraction, overflow regression, approved target discovery and adapter compatibility |
| T07a/b, T08a/b | Credential lifecycle, server policy, isolation and authenticated client |
| T09, T10 | Approved transport on both hops; readiness and bounded admission |
| T04, T05, T12a/b | Protected context, typed host routing, session/history and common conversation stream parser |
| T13, T14a/b, T15a/b, T16–T18, T28 | Protected tools, evaluated limits, structured Agent turns/observations and bounded host lifecycle |
| T19–T22 | Manual proposal and permission/audit communication, native approval boundary |
| T23–T27 | Actual RISE compatibility, security/regression, GUI, deployment and release acceptance |

Relevant capabilities include CAP-01–03, CAP-06, CAP-09 (conditional queue), CAP-11, CAP-22/24/25, CAP-35/37, CAP-39–42, CAP-48–51, CAP-55/57/61/63, applicable security invariants, isolation, quality gates and logging criteria. Master Plan and card-specific lists control exact acceptance; this mapping does not change dependencies or assignments. T03 and T07 share T01 contract before parallel work; T07 integration requires T03 hooks. T05 typed routing merges before conflicting extension changes; T15b consumes the T12a parser and T15a interface. Use exact reviewed path allowlists and coordinate shared `main.py`, `schemas.py`, `extension.ts`, `webview.ts` and provider interfaces. No new module layout is mandated.

## 6. Verification and acceptance

The following navigation checklist derives from the governing documents and supplements, not replaces, exact card acceptance and Team API §15 fixtures. Use synthetic data, deterministic FakeProvider, approved installed local model and actual approved RISE target at the required evidence tiers.

| Verification focus | Expected evidence |
|---|---|
| Frozen compatibility (F01) | Exact legacy/C07 method, payload, response/error, stream bounds and parser behavior; authorized clients work; no legacy auth bypass |
| Closed schemas and replay (F02/F04) | Cross-language positive/negative fixtures; malformed/duplicate/oversized fields, forged IDs, stale binding, concurrent continuation and skew/replay/window/configuration boundaries fail safely |
| Authentication/policy (F03) | Missing/expired/revoked/forged tokens, unauthorized operation, synthetic identity/no fallback, CLI/registry/delivery/revocation safeguards and isolation |
| Conversation/Agent (F05/F06) | Actual bounded payload/observations; strict event/ID/sequence checks; no server filesystem, uncontrolled tool execution or stale output |
| Provider (F07) | Neutral fake substitution; all four overflow paths and unrelated HTTP 400; absent capability/model refusal; no hidden fallback |
| Streaming/Stop (F08) | Split UTF-8, missing/malformed terminals, Stop/close/timeout/races, waiting-state cancellation, slot release and honest upstream-stop evidence |
| Manual proposals (F09) | No mutation at proposal; policy/permission denial, stale binding and safe native gate boundaries |
| Diagnostics (F10) | L-01–L-09 applicable evidence; synthetic sentinels absent in all relevant sinks, including fault and logging-failure paths; accurate correlation/metrics |
| Transport/admission (F11) | Actual loopback bind, approved TLS/CA/host/port, redirect/proxy/downgrade refusal, no readiness/liveness confusion, finite state/slots and release on every exit |
| Actual target/release (F12) | Real RISE protocol, multi-user isolation/capacity, approved profiles, qualifying GUI evidence, CI and rollback; no local/mock substitution |

Use exact approved G01–G11 criteria from `../VERIFICATION.md` and preserved C07 closure amendment under T25; these remain UNVERIFIED in the reported baseline. Exercise relevant normal, failure, cancellation, overload and confidentiality regressions at T24. Use pinned snapshot, actual commands/results, applicable OS/runtime/profile and safe evidence under the accepted common Definition of Done. Do not treat successful HTTP close, mock transport or historical pass counts as current actual-RISE or GUI verification. Actual-target tool NO-GO blocks T23 and unchanged first release unless an approved capable target, bounded remediation/retest or explicit scope amendment is accepted.

## 7. Decisions and review constraints

- D-01/D-02/D-04/D-05/D-16/D-21: actual model/runtime/protocol, endpoint topology, TLS/CA/host/proxy/egress, permitted data and worker/capacity decisions; do not infer remote permission or provider availability.
- D-03/T07a and T01: agreed opaque-registry/local-CLI direction, remaining credential lifetime/revocation/active-run/locking/worker/delivery decisions, finite clock-skew/replay settings and exact frozen security mapping. CAP-63 membership/role/consent authority remains open. D-22 written team authorization precedes affected authentication/policy work.
- D-11/T01/T14: finite validated schema and measured limits/profile approval before consuming model-enabled work; G-AGENT before activation. D-15 queue target provisional, fail-fast until approved. G-REMOTE and G-MULTIUSER require applicable actual-target evidence before remote activation/shared pilot.
- D-13: safe diagnostics, persistence/retention/access and any approved content policy; default metadata only, persistence/content off, never credentials. D-17/D-23 platform/VS Code support requires evidence; D-24 governs confidential external developer-AI disclosure.
- D-08/D-09/D-10 and G-WRITE: proposal, permission and audit interfaces do not grant writes. No execution or later Auto/Web capability is authorized by this design.

**Design decision:** ADOPT the existing FastAPI and TypeScript HTTP/SSE architecture, with frozen compatibility, a single new shared contract/parser, deterministic validation, provider-neutral adaptation and bounded lifecycle controls. AVOID duplicate protocols, WebSocket migration without demonstrated need, unbounded automatic retries, external telemetry or speculative infrastructure. Benefit: compatibility, explicit trust boundaries and lower operational complexity. Trade-off: frozen and new parsers must coexist and independently pass regression; ephemeral state and replay/worker guarantees need deliberate testing. EVALUATE only a bounded queue or alternative transport/runtime if approved requirements and measurements justify it.

**Review status:** Newly authored from the three specified planning revisions, following the new Domain 01–03 format. No source changes, tests, builds, inference, exact repository path validation or independent acceptance were performed. Canonical document placement, actual frozen interface comparison, contract acceptance, applicable decisions and replacement Harness remain to be verified before adoption. The three governing documents are unchanged.
