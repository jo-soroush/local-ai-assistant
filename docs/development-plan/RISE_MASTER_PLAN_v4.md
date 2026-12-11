# RISE Local AI Coding Assistant — Master Development Plan

- **Document ID:** RISE-MASTER-00
- **Revision:** v4 — reconcile team-accepted 37-card decomposition and later capability identifiers; preserves v3 D-03 and clock-skew agreement
- **Date:** 2026-12-10
- **Status:** Targeted reconciliation of the team-accepted v2 roadmap and v3 D-03/clock-skew agreement with the 37-card design accepted by the team as reported on 2026-12-10. Preserves prior feedback and reviewed evaluation notebooks (§11.1). Exact revised-document independent review, T14 protocol approval, repository reconciliation and Engineering Harness acceptance remain pending. This document does not authorize implementation, remote access, data disclosure or deployment.

## 1. Executive summary

Develop a secure, on-premises AI coding assistant for VS Code, using the existing working application. The assistant supports conversational coding help, controlled workspace context, a bounded read-only coding agent, and reviewed single-file code changes. A shared internal backend provides authenticated access, project-level permissions, diagnostic logging and controlled inference access. The model and runtime are replaceable behind a provider-neutral interface.

The first team release includes authentication, project policy, secure transport, read-only Agent Engine, manual code editing, GitLab CI, and verified operation against the actual approved RISE inference environment. Auto Mode and Web Search are subsequent capabilities with separate planned work units, not part of the initial implementation scope. Work is organized into independently testable cards with explicit dependencies so developers can work concurrently without compromising safety or compatibility.

### Goals

- Deliver useful coding assistance without cloud inference or external disclosure of confidential workspace data.
- Extend the existing Python/FastAPI and TypeScript application incrementally; do not rebuild it.
- Separate client workspace access, server authorization and model inference responsibilities.
- Support local development and an approved shared internal deployment with verifiable user/project isolation.
- Keep architecture and process proportionate: one technical contract for each boundary, reusable security controls, automated tests and independent peer review.
- Validate real model capabilities and operational limits before claiming support or releasing features.

## 2. Current implementation status

The following inventory reflects the available source-inspection and acceptance records. It is not a new inspection of the repository or a new test execution. Verify affected facts at the implementation snapshot before relying on them.

| Area | Current status |
|---|---|
| VS Code Chat | Implemented; existing chat interface and request lifecycle |
| FastAPI routes | `/health`, `/v1/model-info`, `/v1/chat`, `/v1/chat/stream` implemented |
| Streaming and Stop | C07 streaming Stop is implemented within the accepted transport/lifecycle scope. Manual GUI and actual shared-target evidence remain outstanding. Legacy non-streaming `/v1/chat` has no C07 disconnect-cancellation path. In the recorded isolated experiment, upstream generation continued after the client disconnected. See [disconnect experiments](../VERIFICATION.md#53-disconnect-experiments). |
| Workspace context | Selection/whole-file context and attachment support; protected read and filename search implemented; consent/source semantics need reconciliation |
| File safety | Existing path containment, protected names, private-key markers, symlink/race, binary and size safeguards; platform-specific behavior needs verification |
| Inference | Ollama adapter; provider selection factory not yet configurable; no approved final RISE profile established |
| Diagnostics | Request IDs and limited error logging; comprehensive structured logging absent |
| Session/history | Host-owned transcript, New Chat and bounded multi-turn history not implemented |
| Authentication / Project Policy / TLS | Not implemented in the product baseline; no remote service exposure authorized |
| Readiness and admission | Liveness available; model readiness and bounded admission not implemented |
| Agent and structured tools | Not implemented; user-initiated read/search is available |
| Diff and editing | Not implemented; no authorized automatic or manual product write capability yet |
| Repository and CI | The configured `origin` is `https://github.com/jo-soroush/local-ai-assistant.git`. GitLab is the intended team platform. No functioning GitLab CI is established. |
| RISE/GX10 | Model, runtime, capacity and actual deployment compatibility unverified |

Recorded automated evidence includes 156 Python tests and 139 TypeScript tests with successful typechecking as reported in the supplied baseline. These are not fresh results. G01–G11 manual GUI checks remain UNVERIFIED. `../VERIFICATION.md` is the evidence reference. A backend loopback bind must be enforced and tested, not merely assumed from launch conventions.

### 2.1 Prototype and cross-platform evidence (9 December 2026)

These observations inform reuse and planning. They do not change the implemented status of the shared product or replace its acceptance tests.

- **Authentication/logging prototype:** Sahar's separate `prototypeRiSE` repository, commit `2f7e179`, was inspected and manually exercised on macOS against a loopback fake-model backend (port 8766), in an isolated VS Code environment. Six of its seven original acceptance scenarios passed: chat/streaming, refusal without a token, revocation, restored access with a new token, metadata logging and backend-unavailable handling. Token issuance and valid-token use also passed direct HTTP checks; the extension compiled successfully. The inspected success records contained the test user/request identifiers and no prompt text or token.
- **Selected Code:** failed twice in the prototype GUI, using both an unsaved and a saved synthetic document. A subsequent isolated diagnostic harness reproduced the prompt-only request when `activeTextEditor` was undefined and the expected selected text when an editor and selection were supplied. Loss of editor focus to the Webview is a plausible explanation; live GUI state/request capture was not verified. No correction was made. This finding does not block reuse of the authentication/logging components; the shared application's own context implementation and tests remain authoritative.
- **Evidence limits:** these were fake-model prototype checks, not a complete security, concurrency, expiry, failure/cancellation logging or actual RISE acceptance suite. Sahar's earlier concurrency observations remain reported, not independently reproduced for the shared product.
- **Windows evidence for the existing application (reported by Philip):** Python 3.14/Node 26/PowerShell; 156/156 backend tests passed and 137/139 extension tests passed with Developer Mode enabled. Two remaining extension failures were reported as POSIX-specific test setups. Local Ollama chat, selection context and model display reportedly worked after the probe fix. F5 did not keep the Extension Development Host open; launching via the terminal worked. See §11 for remaining validation. These are contributor-reported results, not fresh or independently reproduced release evidence.

## 3. Product scope and release strategy

### 3.1 Required first team release

- Chat, streaming, Stop/cancellation, safe error handling and frozen chat compatibility.
- Individual authentication, credential issuance/expiry/rotation/revocation; protected client credential storage.
- Server-enforced project membership, operation/tool authorization, identity and session/run isolation.
- Secure local and approved remote operation; configurable provider, model and endpoint.
- New Chat, in-memory conversation history, context transparency and deterministic token budgeting.
- Bounded read-only Agent Engine, structured tool calls/results, protected listing/read/content search and visible activity/Stop controls.
- Single-existing-file edit proposal, validation, native full diff, explicit native Apply/Reject and verified Undo.
- Private diagnostics, liveness/readiness, bounded admission, GitLab CI, dependency audit and review evidence.
- Actual RISE compatibility, GX10 performance, multi-user isolation, integration/security/GUI verification, operational runbook and rollback.

The first release is not a single development phase. Independent foundations, local Agent work, authentication, editing and target verification follow the dependency roadmap in section 9.

Read-only applies to the Agent tools and the Restricted Local profile. The planned authenticated product supports native, user-approved single-file editing within [Manual Editing](#73-manual-editing) and G-WRITE.

### 3.2 Subsequent capabilities

**Auto Mode — agreed, later and gated.** After Manual Apply (T21/T22) and Project Policy (T08), permit automatic application of proposed changes to existing project files only within separately authorized scope, with the same validation, policy enforcement, change recording and Undo safeguards. Exclude new-file creation, multi-step autonomous operations, test execution and terminal commands. Whether Auto Mode may support multi-file changes remains open. Multi-file editing is outside the currently permitted runtime scope. Native Manual Apply remains mandatory for the first release. Auto Mode needs a separate scope decision and G-WRITE review before activation. Assign a dedicated later development card in §9, with its own acceptance criteria and applicable dependencies; the existing scope restrictions are unchanged.

**Web Search — provisionally agreed, later and gated.** Off by default; opt-in per project. Start with public technical documentation only. Approved provider, destinations, outbound connectivity and query handling are required; potentially confidential queries must be blocked or sanitized under approved data-handling rules. Record safe search metadata; query text is content, not inherently safe metadata. No external inference or implicit disclosure is permitted. Assign a dedicated later development card in §9, with its own provider/egress/data-policy prerequisites and acceptance criteria.

**Bounded queue — provisional.** Target at least seven concurrent user submissions accepted into a bounded queue within approved operating limits, subject to supervisor confirmation and real GX10 measurements. Seven simultaneous generations are not required. Initial fail-fast admission remains until queue scope is separately approved.

### 3.3 Exclusions and technical restraint

- No cloud inference, unrestricted filesystem access, server-side opening of developer file paths, shell/terminal/subprocess execution or external telemetry carrying code. Any future execution exception requires an explicit recorded decision under SI-06.
- No new-file/multi-file editing, autonomous test execution, automatic edits or Web Search in the first release.
- No durable conversations, semantic/long-term memory, RAG/vector database, fine-tuning, multi-agent/background execution or advanced planning in the first release.
- Runtime model picker, context ranking, additional model engines and monitoring stacks are deferred until justified. No speculative framework, database, broker, Kubernetes or other infrastructure without a demonstrated requirement and reviewed decision.
- No claim of production readiness, platform compatibility or organizational approval without appropriate evidence and approval.

## 4. System architecture

```mermaid
flowchart LR
  subgraph Dev["Developer environment / VS Code extension host"]
    UI["Webview: presentation and activity"] -->|"Validated UI messages"| Host["Extension host"]
    Host -->|"Presentation state"| UI
    Host --> Session["In-memory sessions and history"]
    Host --> Agent["Bounded Agent Engine"]
    Agent --> Tools["Protected listing / read / search"]
    Host --> Edit["Proposal validation / native diff / approval / undo"]
    Tools -->|"Protected local reads"| FS["Workspace files"]
    Edit -->|"Authorized single-file change"| Buffer["Editor buffer"]
    Host --> Client["HTTP/SSE client + SecretStorage"]
  end
  subgraph Backend["FastAPI backend: local or approved internal server"]
    API["API / validation / authentication"] --> Policy["Project policy / authorization"]
    Policy --> Run["Admission / budgets / bounded run state"]
    Run --> Provider["Provider-neutral interface / adapters"]
    Prompt["Versioned system prompt"] --> Provider
    API --> Log["Private structured diagnostics"]
    Run --> Log
  end
  Client <-->|"Loopback HTTP or approved HTTPS"| API
  Provider <-->|"Approved transport and endpoint"| Model["Inference runtime / model"]
```

### 4.1 Component responsibilities and invariants

| Component | Responsibility |
|---|---|
| Webview | Render safe text, chat state, status, context summary, agent activity; never grant write approval or handle raw credentials |
| Extension host | Own conversation state, local Agent orchestration, context collection, validated tool execution, proposal validation, native approval and buffer operations |
| Backend | Authenticate requests, enforce project/operation policy, validate API contracts, manage bounded resources and per-run correlation, provide diagnostics and inference access, and own the versioned system prompt; no developer-filesystem access or second Agent loop |
| Provider interface | Neutral generate/stream, justified readiness/token-count/structured-turn capabilities; adapters isolate protocol-specific behavior |
| Inference runtime | Execute approved model requests; capability, model identity, context and performance claims require profile-specific evidence |

Keep one file-safety policy, one budget policy and one neutral provider interface. Keep frozen C07 chat payloads/events/bounds and legacy `/v1/chat` error envelopes compatible. New conversation and Agent routes use one versioned team envelope with discriminated event subsets. No hidden model fallback, silent truncation, automatic download or unapproved endpoint switch. Unknown required model capabilities disable the affected operation. User-supplied content and model/tool output are untrusted.

Conversation orchestration and transcripts stay in extension-host memory. The backend may maintain bounded short-lived run correlation/observation state only. The previous design values (four ordered call/result records, 96 KiB per run and 300-second lifetime) are provisional evaluation inputs, not fixed product limits. T01 defines the shared configurable limit schema, finite validated ceilings, initial experiment settings and accounting semantics; T14 measures task needs, then D-11 records approved limits before the dependent model-enabled integration (T15/T17). Bound model steps, total and invalid tool calls, repeated calls, observation records/bytes, context tokens, wall/idle time and state lifetime consistently across host and backend; reject unsafe or inconsistent settings and fail closed at exhaustion. Purge ephemeral state on terminal outcome, invalidation or expiry. No database or durable recovery for that state. New team routes use the shared contract's session, run, turn, call and sequence identifiers where applicable, with its identity/project binding and replay checks. This includes the fixed synthetic identity/project in Restricted Local mode. Existing C07 and legacy Chat wire contracts stay frozen.

The backend owns the versioned product system prompt for the new conversation, Agent and edit-proposal paths. The extension host supplies permitted user/context data and continues to own Agent orchestration; it cannot supply a trusted system role. T01/T12 define the boundary and budget accounting, T08/T15 implement and enforce the applicable policy/prompt contract, and T14 evaluates the selected prompt version with the model profile. Use a single authoritative prompt version for each evaluated request/run configuration; record its identifier (not its text) in diagnostics. Preserve existing frozen chat behavior. Prompt text is guidance, never an authorization or replacement for deterministic security enforcement.

### 4.2 Development and deployment modes

| Mode | Identity and permission | Transport / boundary |
|---|---|---|
| Restricted Local | Fixed synthetic identity/project; `local-dev-readonly-v1`; no real token; only approved read-only capabilities | Loopback only; fail closed on unsafe bind/proxy/remote configuration |
| Authenticated Local | Actual product token issuance, validation, expiry, rotation/revocation and applicable project policy | Loopback only; integration and authorized local tests |
| Approved remote | Authenticated principal, project membership, per-operation permission and isolation | Approved HTTPS, validated CA, allowed host/port, no redirect/downgrade; G-REMOTE required |

Restricted mode is never a fallback after authentication failure. Extension-to-backend and backend-to-inference remote permissions are separate. Non-loopback use requires actual topology/data/transport approval. Identify the true extension host in Remote-SSH, containers or multi-root environments before claiming compatibility.

### 4.3 Shared contracts

[RISE team API v1](../contracts/RISE_TEAM_API_V1_v3.md) is the sole team cross-component contract. Before T03 or T07 implementation, T01 defines and obtains acceptance of the minimum shared Logging and Authentication interface needed for parallel work. Cover credential lifecycle and identity/project boundaries, request correlation, allowed log fields, success/failure/cancellation outcomes, secret exclusion and interface checks. Leave card-specific implementation details to T03 and T07. T01 records the agreed D-03 direction and defines the finite, configurable clock-skew tolerance and related replay-window settings in the shared contract; excessive clock skew must produce a distinct safe error without weakening replay protection. Exact settings are decided during T01, not fixed by this roadmap. T03 and T07 may develop concurrently after their applicable gates. T07 integration and acceptance require T03 diagnostic hooks and evidence. Coordinate shared `main.py` changes.

T03 (Logging) and T07 (Authentication) start from the relevant authentication and logging components of Sahar's prototype, adapted to the existing shared application rather than replacing it. Reuse its opaque random-token generation, SHA-256 token verifiers, compatible issuance/revocation logic and Bearer checks, extension SecretStorage pattern and JSONL event approach where compatible with the accepted interface. Under the agreed D-03 direction, replace the prototype's admin HTTP interface with a local server-side operator CLI for issuance, rotation and revocation; do not reuse the admin HTTP route or its key. Extend and harden the reusable components with expiry/rotation, active-run invalidation policy, authorized operator access, atomic registry updates, safe storage and concurrent token operations, server-authoritative request correlation, success/failure/timeout/cancellation diagnostics and automated positive/negative tests. T07a (the backend authentication child in the agreed Development Cards) resolves the remaining D-03 implementation decisions before implementing the affected behavior, subject to the applicable team and RISE decisions, D-22 and shared-contract acceptance. Complete applicable contract compatibility, security review and contribution terms before integrating code. Preserve the existing shared application's chat APIs, SSE implementation, provider-neutral direction, workspace/context safeguards and UI. The prototype observations in §2.1 are reuse evidence, not product acceptance.

## 5. Technical domains

These are responsibilities, not separate services or predetermined personal assignments.

| Domain | Responsibility |
|---|---|
| 01 User Interface | Chat, safe Webview, status, accessibility, agent activity and evidence-based outcome reporting |
| 02 Workspace & Context | Protected local reads, listing/search, consent, source and payload limits |
| 03 Conversation & Memory | Host-owned in-memory transcript, sessions, deterministic history trimming |
| 04 API & Communication | Versioned contracts, streaming, cancellation, lifecycle, errors, transport, readiness/admission |
| 05 Agent Orchestration | Extension-host bounded controller, tools, termination, recovery |
| 06 Tools & Code Editing | Tool registry, proposal schema, validation, native diff, approved apply/undo |
| 07 Model & Inference | Neutral provider interface, adapters, backend-owned versioned system prompt, model capabilities, evaluation and capacity |
| 08 Security & Governance | Authentication, authorization, project policy, credentials, data boundaries, threat model |
| 09 Operations & Reliability | Logging, CI, regression, deployment, rollback, runbooks and release evidence |

## 6. Capability matrix

The stable capability IDs identify requirements, not individual development tasks. Status is based on the supplied implementation inventory; all new work is planned. Detailed acceptance evidence belongs to the corresponding Development Cards and Contracts. The following criteria remain requirements even where details will be reconciled in those documents.

| ID | Capability | Current status / scope | Delivery / verification |
|---|---|---|---|
| CAP-01 | Versioned chat API and `/v1/chat` compatibility | Existing; preserve and verify | Preserve; T03/T10/T11b/T24 |
| CAP-02 | SSE streaming (provider `stream`, route, client parser) | Existing; preserve and verify | Preserve; T03/T10/T11b/T24/T25 |
| CAP-03 | User cancellation with verified upstream abort | Existing; preserve and verify | Preserve; T03/T10/T24/T25 |
| CAP-04 | Request lifecycle state machine and in-flight guard (host) | Existing; preserve and verify | Preserve; T05/T17/T24/T25 |
| CAP-05 | Connection policy and timeouts (connect, idle, total; URL policy) | Existing; preserve and verify | Preserve; T09/T10/T24 |
| CAP-06 | Typed errors, request IDs, safe error text (incl. busy, idle timeout) | Existing; preserve and verify | Preserve; T03/T10/T24 |
| CAP-07 | Liveness and readiness | Partial; extend | T10 |
| CAP-08 | Admission control (active-request cap, busy response) | Planned | T10/T23 |
| CAP-09 | Bounded fair queue | Conditional later | D-15; T10/T23/T26 evidence; separate queue scope |
| CAP-10 | Chat UI: composer, incremental render, Stop, status labels | Existing; preserve and verify | T05/T18/T24/T25 |
| CAP-11 | Webview security: CSP, safe text, host-side message validation | Existing; preserve and verify | All UI cards; T24 |
| CAP-12 | Accessibility, themes, narrow layout | Unverified; required | T25 |
| CAP-13 | Model and connection status, settings display | Partial; extend | T10/T18 |
| CAP-14 | Agent activity, permission UI and evidence-based outcome reporting | Planned | T17/T18/T24 |
| CAP-15 | Secure workspace file read | Existing; preserve and verify | T04/T13/T28/T24 |
| CAP-16 | Editor context and dirty-buffer policy | Partial; extend | T04/T12 |
| CAP-17 | File-name search and multi-root discovery | Existing; preserve and verify | T04/T13 |
| CAP-18 | Bounded content search | Planned | T28 |
| CAP-19 | Context manifest (host-internal) and pre-send summary | Partial; extend | T04/T12/T24 |
| CAP-20 | Context ranking and suggestions | Deferred | Deferred |
| CAP-21 | Content-based secret detection | Partial; extend | T04; D-12 |
| CAP-22 | Request-size and character budget table (client and API) | Partial; extend | T04/T06/T12/T19 |
| CAP-23 | Session and host-owned transcript (New Chat, stale-event suppression) | Planned | T05 |
| CAP-24 | Multi-turn request schema and backend-owned versioned prompt build | Planned | T12/T08/T15/T14/T19 |
| CAP-25 | History token budget and deterministic trimming | Planned | T06/T12 |
| CAP-26 | History transparency (included, omitted, stopped) | Planned | T05/T12 |
| CAP-27 | Opt-in conversation persistence | Deferred; off | Deferred; D-14/G-PERSIST |
| CAP-28 | Semantic or long-term memory | Excluded | Excluded |
| CAP-29 | Edit-proposal contract and prompt | Planned | T14/T19 |
| CAP-30 | Patch validation and in-memory candidate computation | Planned | T19 |
| CAP-31 | Native diff preview | Planned | T20 |
| CAP-32 | Approval and guarded apply | Planned | T21/T22 |
| CAP-33 | Write-target policy (write-side path and file rules) | Planned | T21/T22 |
| CAP-34 | Post-apply verification, undo, recovery | Planned | T22 |
| CAP-35 | Tool registry, schemas and read-only routing | Planned | T13/T15/T28 |
| CAP-36 | Agent lifecycle and state | Planned | T16/T17 |
| CAP-37 | Bounded agent loop, configurable measured limits, recovery | Planned | T01/T14/T16/T17 |
| CAP-38 | Task planning | Deferred | Deferred |
| CAP-39 | Provider abstraction (generate, stream, count tokens, ready) | Partial; extend | T06/T15 |
| CAP-40 | Ollama adapter and context-overflow safety | Existing; extend and verify all overflow paths | T06; T11b/T24 integration and regression |
| CAP-41 | Provider token counting and window interface | Partial; extend | T06/T12 |
| CAP-42 | Model configuration, allowlist, identity pinning | Partial; extend | T06/T11a/T11b/T23 |
| CAP-43 | Runtime model switching and model list | Deferred | Deferred; D-20 |
| CAP-44 | Alternative inference engine adapter (vLLM etc.) | Conditional | Conditional; D-01/D-21/T11b if approved |
| CAP-45 | Model evaluation harness (chat, edit, tool and security suites) | Planned; research package received and reviewed; T14 product evaluation pending (§11.1) | T14/T23/T24 |
| CAP-46 | Performance and capacity benchmarking | Planned | T14/T23/T26 |
| CAP-47 | Threat model and security baseline | Planned | T01/T21/T24 |
| CAP-48 | Authentication and authorization | Planned | T07/T08/T09/T23 |
| CAP-49 | Secure transport and non-loopback gate (TLS, host allowlist, redirects, config) | Planned | T09/T11b |
| CAP-50 | Credential storage (SecretStorage) and secrets hygiene | Planned | T07/T09/T23 |
| CAP-51 | Privacy, retention and logging policy | Partial; extend | T03/T08/T23/T26 |
| CAP-52 | Audit trail (metadata only) | Planned | T08/T23/T26 |
| CAP-53 | Governance: model inventory, licences, approvals, exceptions | Planned | T01/T11a/T26/T27 |
| CAP-54 | Security regression and adversarial test suite | Partial; extend | T04/T21/T24/T27 |
| CAP-55 | Test baseline and QA practice | Existing baseline; ongoing | All cards; T24/T25 |
| CAP-56 | CI pipeline | Planned | T02 |
| CAP-57 | Structured metadata diagnostics, authenticated user correlation, prompt version and latency metrics | Partial; extend | T03; later feature cards/T24 |
| CAP-58 | Deployment and environment playbook, rollback | Planned | T26 |
| CAP-59 | Release and compatibility management | Planned | T24/T26/T27 |
| CAP-60 | Runbooks and maintenance docs | Partial; extend | T26/T27 |
| CAP-61 | Failure-handling and recovery verification | Partial; extend | T03/T10/T17/T24/T25 |
| CAP-62 | Monitoring infrastructure (metrics stack, alerts, GPU) | Deferred | Deferred |
| CAP-63 | Server-enforced project policy | Planned | T08/T13/T15/T23/T27 |
| CAP-64 | Auto Mode | Later, separately authorized; existing permitted files only | T29 |
| CAP-65 | Web Search | Later, per-project opt-in/default off | T30 |

Auto Mode (CAP-64/T29) and Web Search (CAP-65/T30) are separate later gated capabilities with dedicated planned work units in §9. Existing CAP identifiers and requirements are preserved; parent card references resolve through §9. Neither later capability is a first-release prerequisite. CAP-63 requires server-derived identity and membership, deny-by-default operation/tool permissions, versioned bounded policy, replay protection, revoked/stale-policy refusal, and zero unauthorized operations or sensitive disclosure. Policy cannot override protected-file or native-write restrictions.

### 6.1 Capability acceptance requirements

| ID | Measurable acceptance | Security / boundary |
|---|---|---|
| CAP-01 | Legacy payload and response unchanged; contract documented. | Typed errors leak no code or credentials. |
| CAP-02 | Text visible before completion; exactly one terminal event; split-chunk and Unicode safe. | Stream text rendered as text only; in-band error after first byte. |
| CAP-03 | Stop gives a visible Stopped state; upstream generation observed to end (or recorded as a limitation); repeated Stop harmless. | Cancel never leaves a half-applied state; no data in logs. |
| CAP-04 | One active request per view; every exit path clears busy; stale events ignored. | Late replies cannot reach a newer session. |
| CAP-05 | Connect, idle and total limits are separate and tested. | Redirects refused; no proxy routing; no credentials in URLs. |
| CAP-06 | Each failure class gives a distinct message; request ID in diagnostics only. | Error text never echoes prompt or code. |
| CAP-07 | A live backend with an unavailable inference service reports "live, not ready". A missing model is reported separately. | No internal addresses or secrets in the response. |
| CAP-08 | Active work stays bounded; excess is rejected with a busy code; slots freed on every exit path. | Cap values validated; no unbounded memory. |
| CAP-09 | If separately approved after D-15 confirmation and measured need: bounded queue accepts within limits; cancellation releases capacity; overload is explicit. | Queue holds no source text beyond the request; per-user isolation. |
| CAP-10 | Incremental text, Stop only while active, Send disabled while busy, Stopped/Failed partials labelled. | `textContent` only; CSP unchanged. |
| CAP-11 | Unknown or malformed webview messages ignored; no external assets. | A webview message cannot grant authorization or approval. |
| CAP-12 | Keyboard operation, visible focus, themes, narrow width checked manually. | No modal browser APIs for core flows. |
| CAP-13 | Ready, unavailable, model missing and busy states shown. | No tokens or internal URLs in the webview. |
| CAP-14 | Every step visible with real counters; Stop works; separate approval for writes; proposal/application/check/test outcomes reflect actual evidence (§7.4). | Approval is never inferred from chat text; model claims cannot set verified outcome states. |
| CAP-15 | All existing negative cases still refused (traversal, symlink, special, secret names, private key, binary, oversize, race seams). | Single policy path, reused for any new read or write. |
| CAP-16 | Source (buffer or disk) is stated and consistent per D-07; summary matches payload. | No broader scope than shown to the user. |
| CAP-17 | Two roots with the same file name stay distinct; results stay inside roots. | No content sent during name search. |
| CAP-18 | Matches carry path and line; capped files, bytes, time; results never auto-attached. | Same denylist as reads; no scanning of protected files. |
| CAP-19 | UI summary derived from the serialized payload and contract-tested. | No file content in the summary. |
| CAP-20 | Only on demonstrated need; suggestions never auto-included. | No silent widening. |
| CAP-21 | Policy decided and documented; known false-positive and false-negative behaviour stated. | Never claimed to catch all secrets. |
| CAP-22 | One written limits table; every request class stays inside body and window limits. | Caps enforced server-side, not only in the UI. |
| CAP-23 | Transcript survives view re-resolve; New Chat clears; late events ignored. | Memory only; nothing written to disk by default. |
| CAP-24 | Empty history preserves existing behavior; client `system` role rejected; sizes enforced; backend prompt version is pinned/identified for evaluated new routes and changes are regression-tested. | History and model output treated as untrusted data; system prompt is not a security gate. |
| CAP-25 | System prompt and current message never dropped; oldest complete turns dropped first, deterministically; user told. | No silent clipping of selected code. |
| CAP-26 | User can tell what history was sent or omitted. | No hidden content shown in the UI. |
| CAP-27 | Off by default; opt-in, deletable. | Retention and disk protection under approved policy; applicable RISE data rules also apply. |
| CAP-28 | Not built. | Not applicable. |
| CAP-29 | Schema versioned; model never supplies a path; malformed output gives a typed error and plain-text fallback. | Proposal text is untrusted. |
| CAP-30 | Every `original` matches exactly once; overlaps, empties, oversize refused; candidate equals base with edits applied. | Fail closed; never overwrite the whole file on a mismatch. |
| CAP-31 | The diff shows the whole change from a snapshot; Reject or close writes nothing. | Virtual read-only documents; nothing truncated. |
| CAP-32 | No write without explicit native approval; approval bound to target, base hash, document version, candidate hash, proposal ID; stale means refuse. | Default deny; no automatic apply in the first release; no shell; server policy is not native approval. |
| CAP-33 | Policy matrix of allowed and denied targets, tested. | Includes execution-adjacent files. |
| CAP-34 | Post-apply text equals candidate; Undo restores the base; report actual application/check result independently of test status. | No silent rollback that overwrites user work. |
| CAP-35 | Unknown tools and extra arguments rejected; enforce validated configurable per-turn and per-run budgets. | Reuses CAP-15; model never obtains a general capability. |
| CAP-36 | State machine tests including late and duplicate events. | Task ID is not authorization. |
| CAP-37 | Finite termination in every failure mode; configurable step/call/invalid-call/repetition/time/observation limits validated, enforced and evaluated under D-11. | No retry of mutating actions; no unbounded configuration. |
| CAP-38 | Deferred unless measured need justifies expanded planning. | Plans are suggestions, not actions. |
| CAP-39 | A fake provider can replace the configured provider in tests. Add only methods a milestone needs. | Provider never opens client paths. |
| CAP-40 | Preserve existing provider behavior; all four Ollama overflow paths classify both known HTTP 400 message forms, including absent token count; unrelated HTTP 400 control remains distinct; §11 regression tests pass. | No silent truncation; proxies ignored; frozen chat contracts preserved. |
| CAP-41 | Count method and overhead documented; boundary tests. | Exact count preferred; estimates labelled as such. |
| CAP-42 | Wrong or missing model fails clearly; no silent switch or external fallback. | Endpoint and model allowlist fails closed. |
| CAP-43 | Deferred; no runtime model picker. | n/a |
| CAP-44 | Only after a measured benefit. | Every adapter follows the same approved endpoint policy. |
| CAP-45 | Reproducible repeated runs with model digest, prompt version, settings, hardware, raw counts and variance; independently checked outcomes and predeclared thresholds (§11.1). | Approved synthetic fixtures; no confidential code or secrets in evaluation artifacts. |
| CAP-46 | Cold and warm TTFT, throughput, cancel latency, pre-check overhead recorded. | No performance claim without data. |
| CAP-47 | Threat model reviewed by the team and applicable security decision authority. | Covers assets, boundaries, owners, residual risk. |
| CAP-48 | Unauthenticated calls refused; insufficient privilege refused. | Not shared credentials as the default. |
| CAP-49 | Non-loopback start refused without authentication, TLS and allowlist; invalid cert refused; no HTTP fallback. | Loopback default unchanged. |
| CAP-50 | Token stored in `SecretStorage`; absent from webview, logs, errors, VSIX. | Rotation and revocation procedure exists. |
| CAP-51 | Metadata-only/no-path/no-transcript defaults; persistent JSONL requires recorded team decision and applicable approvals; opt-in content subject to D-13 and approved policy. | Tokens and credentials never logged; content off by default; access, retention, rotation and deletion controlled. |
| CAP-52 | Authorized administrator can tell which authenticated principal approved what, and when, using server-derived user identity and safe correlation identifiers, without reading code. | Access-controlled audit, distinct from operational diagnostics; no payloads or tokens. |
| CAP-53 | Named owners; model inventory with digest and licence. | No unapproved model or endpoint. |
| CAP-54 | Every protected class has a regression test, and the tests are executed. | Adversarial fixtures use fake secrets only. |
| CAP-55 | Executed command, snapshot, environment and pass/fail/skip counts recorded; automate capture. | Run in an isolated environment with no secret-bearing workspace. |
| CAP-56 | A deliberately failing test blocks integration; artifacts traceable to a SHA. | Runner placement approved (D-18); no secrets in CI. |
| CAP-57 | Approved metadata includes server-derived authenticated user ID where applicable and prompt version where used; default-mode payload sentinels never appear in captured logs; fake credential sentinels never appear in any mode; any authorized content mode has separate data-boundary tests. | Allowlisted metadata; any content mode separately approved under D-13, never credentials. |
| CAP-58 | A second person can deploy, diagnose and roll back from the runbook. | Non-loopback only after the remote gate. |
| CAP-59 | Compatibility matrix and clear mismatch error. | No automatic production promotion. |
| CAP-60 | Docs match the implementation at a pinned commit. | No secrets in docs. |
| CAP-61 | Fault-injection cases each end in exactly one visible terminal state; outcome claims match observed state and evidence. | No partial output shown as complete or unexecuted tests shown as passed. |
| CAP-62 | Only when scale justifies it. | No external hosted telemetry. |
| CAP-63 | Every authenticated route/run/turn/result enforces project membership and allowed operation; forged, stale/revoked and cross-user/project/session replay requests refused. | Fail closed; zero unauthorized tool operations and sensitive response/log disclosure. |
| CAP-64 | Separate scope and G-WRITE review approved before activation; only permitted existing target changes, exact state and Undo verified; dedicated security/regression acceptance. | No automatic enablement or policy bypass; unauthorized/stale/revoked actions refused; accurate safe change record, no credential/content leaks. |
| CAP-65 | Off by default; per-project permission and explicit opt-in; approved public technical documentation destinations only; bounded response/timeout/redirect policy; dedicated confidentiality/egress/negative tests. | Denied/unsafe queries and unapproved destinations blocked before network use; untrusted results cannot grant permission; no raw query text in default logs or credentials in any mode. |

## 7. Agent Engine and code editing

### 7.1 Read-only Agent

The extension host owns one bounded controller per active view/task. It receives model tool proposals through the backend, validates them against strict schemas and applicable project policy, executes only protected local tools, and returns bounded observations to the model. The backend checks identity/project/operation permissions on each relevant request and validates run sequence/correlation; the client independently enforces local file safety. No server-side orchestration loop.

Initial tools: protected file listing/name search, `read_file`, and bounded content search (T28). Unknown tools/arguments, traversal, absolute paths, protected files, symlinks/races, invalid budgets and unauthorized access must be refused. Content search has file/byte/time/match bounds and uses the existing read policy. No implicit attachment or expansion of workspace scope. Tool/README/file/model text cannot grant permission.

Lifecycle covers preparation, model wait, tool execution, completion, failure and cancellation; one logical terminal result. Bound steps, invalid calls, duplicate calls, wall time, idle time, bytes and tokens. T01 defines validated configurable bounds and initial experiment profiles; T14 measures task-specific requirements and D-11 records the selected starting limits before T15/T17 model-enabled integration. Evaluate the former five-step/four-tool-call/two-invalid-call starting point against alternatives, including Philip's proposed 20 model steps, a loop guard after three identical calls and a finite time budget. Six consecutive edits to the same file is an evaluation candidate only for a separately authorized repeated-edit scope; it is not permission to expand the existing single-file manual editing or later Auto Mode scope. Observation history limits in §4.1 must be reconciled with the same decision. Use finite hard ceilings and deterministic enforcement in both host and backend where applicable; model-independent lifecycle/schema work may proceed with bounded test configurations. Stop must work at each stage; late events must not affect a newer session. Show proposed/running/completed/denied/failed steps and actual counters; no blanket write permission.

Model-independent schemas, tool guards and lifecycle can be built with deterministic fixtures. G-AGENT governs activation of model-initiated tool calls. Activation requires profile-specific measured tool reliability, correct arguments, refusal, grounded answers, termination and safety. GO/LIMITED GO/NO-GO is scoped to the evaluated model/runtime/profile. A local GO is not a RISE GO. Required target capabilities cannot be silently removed or replaced by mock evidence.

### 7.2 Conversation and context

Host-owned memory-only sessions; New Chat, logout, identity/project/endpoint change or extension deactivation clear state and cancel applicable active work. View re-resolution preserves host transcript; view disposal cancels active work without erasing the host transcript. Only completed turns enter history; no system role from the client. Empty history must preserve compatibility. History carries message text only by default, not prior file attachments/editor context; disclose omitted context and trimmed turns. Keep current message, the backend-owned versioned system prompt (with its overhead accounted for) and newest complete turns within provider context budget; reject oversized input rather than silently clip code. D-06/D-07/D-12 decide context defaults, buffer/disk semantics and secret policy. Summary must derive from the actual serialized payload. Maintain one limits table covering message, history, attachment, context, request body, reply and tool results.

### 7.3 Manual editing

First release edits are limited to one user-selected existing permitted file. Model proposes structured edits, never a target path. Proposal schema, count/size, exact unique original text, non-overlap, authorized range, encoding and line ending checks must pass before in-memory candidate generation. Invalid proposals fail closed with typed error or safe explain-only fallback; no write on validation or preview. Native read-only VS Code diff displays complete snapshot/candidate. Reject/close writes nothing.

Native approval binds proposal ID, target URI, base SHA-256, document version and candidate SHA-256. At Apply, revalidate policy, realpath, version, base and candidate; refuse stale/dirty/changed/unauthorized state. Use single-file `WorkspaceEdit` only after G-WRITE; verify resulting buffer and Undo. Buffer-only apply/user save is the proposed D-09 default. No raw filesystem write, execution-adjacent target modification, model-controlled path, terminal or automatic apply. Server permission, webview messages and model text are never native approval. Test symlink swap, protected paths, spoofed UI, reload, concurrent proposals, failed apply and zero unauthorized changes.

### 7.4 Evidence-based outcome reporting

The host and UI report actual execution evidence rather than a model-generated "done" assertion. Keep operation lifecycle (completed/failed/stopped/denied) separate from the change and verification state. The applicable outcome labels are:

| Outcome | Meaning / evidence |
|---|---|
| Proposed | A change has been proposed; no application is implied. |
| Applied | The authorized operation actually applied the change; not merely model output or a displayed diff. |
| Checked | A specific deterministic check completed, with its scope/result identified (for example post-apply buffer verification); not a claim that tests passed. |
| Tests Passed | Applicable tests were actually executed and passed, with trusted evidence for the relevant snapshot. |
| Tests Failed | Applicable tests were actually executed and failed; report the observed failure. |
| Not Tested | No qualifying test execution is evidenced. Explicitly state “not verified by tests” whenever tests were not run. |

Labels may coexist (for example Applied + Checked + Not Tested). Reject, stale refusal, cancellation, partial output and failed application must not be reported as a successful change. Read-only answers report the observed tools/evidence and do not claim changes or test execution. Use verified application/tool/lifecycle events and trusted test evidence, never model assertions alone. T17/T18 introduce the Agent outcome model and presentation; T19–T22 extend it to proposals, diff and manual Apply/Undo; T24 verifies it. The labels do not authorize a new test-running tool, shell or subprocess; SI-06 and all existing write controls remain unchanged.

## 8. Security, diagnostics and deployment

### 8.1 Security invariants

| ID | Requirement |
|---|---|
| SI-01 | No cloud inference or external AI endpoint for product inference. |
| SI-02 | Backend never opens a developer path supplied by a client. |
| SI-03 | Only the extension accesses workspace files; protected local policy applies to every tool/read/write. |
| SI-04 | Model output, path, tool names and arguments are untrusted and validated. |
| SI-05 | First-release writes require explicit native hash/version-bound approval; future Auto Mode only through separately authorized and reviewed scope. |
| SI-06 | Shell, terminal and subprocess execution are outside the permitted product scope. Any future execution exception requires an explicit recorded decision. Unauthorized workspace modifications are prohibited. The authenticated product may apply a user-approved single-file edit within §7.3 and the applicable security gates, including G-WRITE. |
| SI-07 | No credentials or tokens in any logs; metadata-only/no-path/no-transcript defaults. Content logging only after D-13 and policy approval; never by default. |
| SI-08 | Loopback by default; remote only with approved authentication, TLS, allowed endpoints and G-REMOTE. |
| SI-09 | Fail closed on unknown identity, permission, capability, malformed input or unsafe configuration; no auth fallback. |
| SI-10 | Strict CSP, no external assets, safe text rendering; webview cannot authorize writes. |
| Additional project isolation requirement | Authenticate and authorize every applicable operation; bind user/project/session/run/result; prevent cross-boundary access and replay. |

### 8.2 Credential, transport and data security

Credential lifecycle uses the agreed opaque bearer-token registry with cryptographically random tokens, SHA-256 token verifiers (never stored plaintext tokens), secure validation, expiry, rotation/revocation and active-run invalidation policy. Issuance, rotation and revocation are performed through a local CLI on the backend server by an authorized operator, with no admin HTTP route or default administrator key. Registry access is restricted to the backend and the authorized local management process, not ordinary users. Updates must be atomic and safe under concurrent backend reads and operator operations; revocation must take effect within an agreed short, tested bound. A newly issued or rotated token is shown to the authorized operator only once and delivered via an approved secure channel, never through chat or logs. Record issuance, rotation and revocation as safe audit events without raw tokens or credentials; access, persistence and retention remain subject to D-13 and applicable policy. The operator CLI is an administrative utility, not an Agent tool or an exception to SI-06. T07a determines the exact token lifetimes, revocation bound, in-flight run behavior, registry update/locking mechanism, multi-worker consistency and approved delivery procedure before implementing the affected behavior; no unapproved values or deployment assumptions are implied. Store client credential in VS Code SecretStorage; exclude from settings, webview, URL, Git, package, logs and errors. Minimal `/health` may remain public; all other applicable routes require the authenticated mode's checks. Distinguish unauthenticated/forbidden outcomes, preserve compatibility and test expired/revoked/forged tokens and incorrect project/operation.

Remote start must fail closed without approved auth/TLS/host policy. Verify trusted certificates, refuse redirects, downgrade and unsafe proxy routing. Protect both client-to-backend and backend-to-inference hops. Enforce server-side limits and admission; no unbounded memory or cross-user shared-state leaks. Do not send confidential project content to external developer AI until D-24 permits the data classification and destination. Human peer review remains required; independent AI review is conditional on approved data handling. No production service operations are authorized by this roadmap.

### 8.3 Logging and diagnostics

One versioned structured event format across extension, HTTP client, backend and adapter. Fields: schema version, UTC timestamp, component, fixed operation/event, severity, lifecycle stage/outcome, safe correlation IDs, bounded duration with units, stable error class, approved model tag/digest, system prompt version where used (never prompt text), server-derived authenticated user ID where applicable, and observed counters. Bind identity to the authenticated principal, not a client-supplied user name; distinguish unauthenticated events and the fixed Restricted Local synthetic identity from authenticated users. Correlate extension diagnostics with server IDs without exposing credentials. Use monotonic clocks for local durations; do not infer cross-process timing. Distinguish measured/estimated/unavailable values; never fabricate GPU timing, token counts or successful upstream cancellation.

Team storage design: persistent structured JSONL, metadata by default. The team records the decision to enable persistent logging within applicable RISE policy. Optional per-project content logging remains off by default; the supervisor (Khaled) confirms whether content must be recorded and who may read it, with applicable data-policy authorization under D-13. Until the relevant decision and policy revision, persistence remains off and existing metadata-only constraints apply. Never log tokens, credentials or secrets. Default excludes prompt/code/transcript/attachment/diff/path and raw provider exceptions or addresses; content mode must have explicit permitted data classes and access/retention. Query text is potentially confidential. Bound storage and event size, rotation, deletion, access, deterministic eviction/drop counters and failure behavior. Diagnostic failure must not change authorization, cancellation or request outcome. No automatic upload or additional monitoring stack without approval. Operational diagnostics and access-controlled audit have distinct purposes.

| ID | Required coverage | Acceptance evidence |
|---|---|---|
| L-01 | Request start, stage transitions, completion, failure, timeout and cancellation. | Synthetic success and each terminal failure/cancel case produce ordered stage events and exactly one logical terminal outcome per component that can observe it; correlated records distinguish disconnected/unknown upstream outcome from completion. No duplicate completion or stuck busy state. |
| L-02 | Locate slow or failing extension, HTTP transport, FastAPI, provider adapter or inference service boundaries. | Inject a distinct failure and controlled delay at each boundary. Diagnostic-only investigation identifies the correct stage/error class in every case and reports measured local duration. Attribute time to inference processing only where counters support it. Otherwise report upstream round-trip time or unknown cause. |
| L-03 | Safe model identity, total request, inference and first-token durations, prompt/output token counts, pre-check overhead, model errors/timeouts. | Synthetic provider counters and controlled timings match recorded values within a tolerance fixed in the task contract; real-model samples record model, hardware, settings, count and conditions. TTFT states its boundary (adapter token receipt versus visible UI); whole-response routes mark TTFT unavailable. Counts/throughput are measured, estimated or unavailable explicitly; pre-check and generation timings remain separate, no invented queue/GPU timing. |
| L-04 | Stream start/end, interruption/error, user Stop, downstream close, upstream cancellation attempt and observed outcome. | Inject midstream error, disconnect, idle timeout and repeated Stop. Each has distinct correlated events and one UI terminal state. Mock evidence covers connection close. Evidence from the real inference service separately records upstream generation termination as YES/NO/UNVERIFIED and identifies the observation method. Never label an attempted abort as verified inference/GPU stop. |
| L-05 | Proposal creation/rejection, validation result, diff preview, native approval/rejection, apply success/failure and stale/security refusal. | In applicable proposal/diff/write cards, exercise each applicable event and negative path; records identify safe proposal/operation IDs and typed refusal without code, paths or diff text. Rejection/refusal causes zero unauthorized writes; apply outcome matches actual buffer result. A diagnostic event never grants approval. |
| L-06 | Stable codes and safe technical context support likely-cause investigation. | A documented mapping distinguishes validation/size refusal, unavailable backend/provider, missing model, timeout, malformed response/stream, busy, stale edit and policy refusal. From captured diagnostics alone a reviewer localizes every injected case and its likely cause, marking ambiguous causes unknown instead of generic success or invented certainty. |
| L-07 | Unexpected exceptions, unhandled failures and startup/shutdown problems; recoverable versus process failure. | Controlled handler/client/adapter exceptions and isolated startup/configuration/shutdown failures identify component, operation, safe exception classification and recovery/process outcome without payload echoes. Test logging initialization/failure paths. Document that pre-initialization crashes, hard termination and unflushed output may not be captured; absence of a terminal record is not success. |
| L-08 | Correlate extension, FastAPI and adapter events. Preserve the existing C07 `/v1/chat/stream` and legacy `/v1/chat` wire contracts. New team API routes use the shared contract's session, run, turn, call and sequence identifiers where applicable. | Two concurrent synthetic requests and a stale or late response do not cross-correlate. The backend generates the request ID and ignores client attempts to choose it. The extension binds its local attempt ID to the returned server ID when available. Pre-response transport failures retain only the local ID. Verify the existing JSON request/response and error contracts for legacy Chat and the frozen request, SSE and error contracts for C07. For team routes, verify identifier ownership, binding, ordering and refusal of mismatched or replayed events as defined in the shared contract. Adapter events use the backend request ID. Where the inference service cannot propagate it, record the local upstream-call boundary and outcome without claiming upstream tracing. |
| L-09 | Safe versions, model availability, backend connectivity, startup configuration state, timeouts, health/readiness and environment incompatibility. | Fixtures for backend down, provider down, missing model, incompatible component versions, invalid configuration and unsupported environment give distinct safe diagnoses. Startup records only allowlisted versions/configuration states, never raw environment variables/addresses. Health/readiness remain bounded and content-free; real environment evidence states its supported-platform limits. |

T03 establishes applicable L-01–L-04 and L-06–L-09 foundation. Later session, history, Agent, proposal, diff and apply cards extend the same format, including L-05; T24 verifies end-to-end coverage. For every applicable fault, use unique synthetic sentinels in prompts/context/history/output/path and fake credentials, capture all relevant sinks, and assert both required safe events and zero prohibited disclosure (success, errors, timeouts, cancellation, exceptions, logging failure and cap exhaustion). Distinguish disconnect/abort attempt from observed upstream generation stop. Diagnostic-only investigation must localize representative faults without reading payload. Record commands, environment, methods, actual outcomes and limits.

### 8.4 Readiness, admission and capacity

Minimal liveness distinct from bounded readiness checks; unavailable provider, missing model, busy and invalid configuration have distinct safe outcomes. Cap active requests and release capacity on every exit path. Initial fail-fast admission remains until D-15 approval. Measure GX10 queue wait separately from inference, TTFT, token generation speed, GPU/memory utilization, successes/failures, concurrency and queue/overload behavior with workload, profile, worker topology and limits recorded. Seven concurrent submissions is a provisional minimum, not seven concurrent generations. If queue approved, bound capacity/time, enforce isolation, cancellation and overload rules; no source text in a durable queue.

### 8.5 Deployment and operations

A short onboarding guide covers repository checkout, dependency installation, backend/extension start and stop, test commands, macOS/Windows prerequisites and known troubleshooting, with the current work order linked to Jira and the roadmap. The Windows section can be prepared from Philip’s reported environment and independently checked against the accepted build. Keep the guide reproducible and distinct from T26’s actual-target operational acceptance.

T26 documents permitted environment, install/start/stop, diagnosis, compatible extension/backend/model profile, incident handling, upgrade and rollback. A second person must reproduce setup and rollback on the approved topology. Restore previous working extension/backend and demonstrate working chat. No automatic production promotion. Monitor with structured diagnostics, health and readiness unless additional infrastructure is justified. Approved model inventory includes identity/digest, configuration, licence and capability evidence.

## 9. Development roadmap and dependencies

There are 35 first-release executable cards and two separately gated subsequent cards (T29 Auto Mode and T30 Web Search), with seven aggregate-only parent identifiers retained for traceability. The team accepted this decomposition as reported on 2026-12-10; this reconciliation records the accepted structure without changing scope, gates or the dependency graph. All cards are PLANNED. Start dependencies are accepted prerequisite work for planned implementation; additional acceptance dependencies are required integrated evidence before closing. Contract-only/deterministic preparation may precede model-enabled work when separately scoped and authorized. Readiness is not authorization. Exact path allowlists and repository card installation remain subject to review. IDs are stable; any further split or scope change requires reviewed approval preserving parent acceptance. No effort or delivery estimates are implied.

### First-release executable cards

| ID | Card | Release | Start dependencies | Additional acceptance dependencies |
|---|---|---|---|---|
| T01 | Shared Contracts and Decision Readiness | First | None | None |
| T02 | GitLab CI and Reviewed Merge-Request Gates | First | T01 | None |
| T03a | Backend and Provider Diagnostics | First | T01 | None |
| T03b | Extension and HTTP Client Diagnostics | First | T01 | T03a, T05 |
| T04 | Workspace Context and Protected Reads | First | T01 | None |
| T05 | Host-owned Sessions and New Chat | First | T01 | None |
| T06 | Provider Abstraction and Complete Ollama Overflow Regression | First | T01 | None |
| T07a | Backend Individual Authentication | First | T01 | T03a |
| T07b | Extension Credential Handling and Authenticated Client | First | T01 | T07a, T03a, T03b |
| T08a | Restricted Local Project Policy | First | T01, T03a, T03b, T10 | None |
| T08b | Authenticated Project Membership and Operation Policy | First | T08a, T07a, T07b | None |
| T09 | Secure Client and Gated Remote Transport | First | T03a, T03b, T04, T06, T07a, T07b, T08a, T08b | None |
| T10 | Readiness and Bounded Admission | First | T03a, T03b, T06 | None |
| T11a | RISE Target Discovery | First | T01 | None |
| T11b | RISE Provider Adapter Integration | First | T06, T09, T10, T11a | None |
| T12a | Conversation History and Context Budget (Restricted Local) | First | T04, T05, T06, T08a | None |
| T12b | Authenticated Conversation and Isolation | First | T12a, T08b | None |
| T13 | Protected Agent Tool Registry and File Listing/Reading | First | T04, T08a | None |
| T14a | Evaluation Suite and Scoring Protocol | First | T06 | None |
| T14b | Model Evaluation and Measured Agent Limits | First | T06, T14a | None |
| T15a | Backend Structured Tool Interface and Versioned Prompt | First | T03a, T03b, T06, T08a, T12a, T13, T14b | None |
| T15b | Agent Client Communication and Structured Observations | First | T03a, T03b, T06, T08a, T12a, T13, T14b | T15a |
| T16 | Configurable Bounded Agent Lifecycle Kernel | First | T01, T05, T13 | None |
| T17 | Read-only Agent Integration and Evidence-Based Outcomes | First | T10, T12a, T15a, T15b, T16, T28 | None |
| T18 | Agent Activity, Permission and Outcome UI | First | T05, T16 | None |
| T28 | Bounded Content Search Through Protected Reads | First | T04, T08a, T13 | None |
| T19 | Single-File Edit Proposal and Patch Validation | First | T03a, T03b, T04, T05, T08a, T08b, T14b | None |
| T20 | Native Diff Preview Without Writes | First | T19 | None |
| T21 | Write-Path Security and Permission Gate | First | T08a, T08b, T20 | None |
| T22 | Explicit Native Apply, Reject and Verified Undo | First | T21 | None |
| T23 | Actual RISE Tool Compatibility, Isolation and Capacity | First | T08a, T08b, T10, T11b, T12a, T12b, T17, T18 | None |
| T24 | Integrated Security and Feature Regression | First | T02, T12a, T12b, T18, T22, T23, T28 | None |
| T25 | Outstanding C07 G01–G11 Manual GUI Verification | First | T01 | T05, T18, T22 |
| T26 | GX10 Operations, Deployment and Rollback Evidence | First | T09, T11b, T23 | None |
| T27 | First RISE Release and Pilot Acceptance | First | T02, T24, T25, T26 | None |

### Aggregate parent records (non-executable)

| Parent | Children | Closure condition |
|---|---|---|
| T03 | T03a, T03b | Both children accepted plus original parent scope and integration/acceptance criteria; no independent implementation. |
| T07 | T07a, T07b | Both children accepted plus original parent scope and integration/acceptance criteria; no independent implementation. |
| T08 | T08a, T08b | Both children accepted plus original parent scope and integration/acceptance criteria; no independent implementation. |
| T11 | T11a, T11b | Both children accepted plus original parent scope and integration/acceptance criteria; no independent implementation. |
| T12 | T12a, T12b | Both children accepted plus original parent scope and integration/acceptance criteria; no independent implementation. |
| T14 | T14a, T14b | Both children accepted plus original parent scope and integration/acceptance criteria; no independent implementation. |
| T15 | T15a, T15b | Both children accepted plus original parent scope and integration/acceptance criteria; no independent implementation. |

Parent identifiers used elsewhere in this plan refer to the full corresponding child scope and integrated acceptance, not independent implementation. T08 Phase 1/2 mean T08a/T08b; T12 Phase 1/2 mean T12a/T12b. For historical references to original parent scope, use the parent meaning in the following table; exact child scope and acceptance detail remain in the Development Cards.

| Parent | Retained scope and integration boundary |
|---|---|
| T03 | Privacy-preserving backend/provider and extension/HTTP diagnostics starting from Sahar’s logging components; accepted shared Logging and Authentication contract before implementation. |
| T07 | Individual credentials and backend token lifecycle starting from Sahar’s compatible authentication components; client credential handling; accepted shared contract, applicable D-03 and written D-22 before affected implementation; T03 hooks and evidence for integration/acceptance. |
| T08 | Server-enforced project/tool policy and applicable system-prompt policy boundary; restricted-local phase then authenticated phase; applicable written D-22 before affected work. |
| T11 | RISE target discovery and provider adapter integration; actual approved access and transport/security prerequisites for integration. |
| T12 | Multi-turn history and context budgeting; restricted-local phase then authenticated isolation/evidence. |
| T14 | Adapt reviewed K1–K10/L1–L10 research fixtures and validate approved evaluation protocol (§11.1); real-model edit/tool capability evaluation and measured Agent limits. Applicable evaluation/profile decisions required. |
| T15 | Neutral structured tool turns, versioned backend prompt and Agent transport; evaluated profile and applicable gates before model-enabled integration. |

### Subsequent work units (not first-release prerequisites)

| ID | Card | Release | Start dependencies | Additional acceptance dependencies |
|---|---|---|---|---|
| T29 | Auto Mode — Later, Separately Gated | Later | T08a, T08b, T21, T22 | None |
| T30 | Web Search — Later, Opt-in Public Documentation | Later | T08a, T08b, T03a, T03b, T09 | None |

T29: Automatic application of validated proposed changes to existing permitted files within §3.2; policy checks, recording and Undo. Full T08 and T21/T22 accepted; separate approved Auto Mode scope (D-08/D-09), G-WRITE review and dedicated security/regression acceptance. T30: Opt-in per-project search of public technical documentation; safe metadata and controlled queries; full T08 and applicable transport/diagnostic contracts, approved provider/destination/egress/query rules D-04/D-05/D-13, confidentiality and negative tests; default off. Neither is a dependency of T27’s first-release acceptance. Their identifiers do not authorize implementation or enablement.

### 9.1 Parallel work and sequencing

| Track | Work and dependency boundary |
|---|---|
| Contract preparation | T01, including the shared Logging and Authentication contract, prompt boundary, configurable Agent limits and initial evaluation profiles. |
| Wave 1 | T03a/b Logging and T07a/b Authentication can develop in parallel after the shared contract is accepted and their separate gates are met. T02 can proceed with runner approval, and T05 can proceed with its session work. T03b acceptance awaits T03a and T05; T07a acceptance awaits T03a, and T07b acceptance awaits T07a and T03a/b. |
| Independent foundations | T04/T06 after T01. T11a discovery may start with approved access and an early contract. T25 may collect authorized baseline GUI evidence. |
| Readiness and evaluation | T10 after T03a/b and T06. T14a after T06 adapts the reviewed evaluation package to the permitted product scope and defines profile/scoring protocol; T14b follows T06/T14a. Record D-11 limits from measured needs before dependent model-enabled T15a/b and T17 integration. |
| Restricted local policy | T08a after T01/T03a/b/T10 and written D-22. T12a and T13 then follow with their respective prerequisites. |
| Authenticated track | T08b after T08a, T07a/b and applicable decisions. T09, T12b and T19 follow their respective prerequisites. T11b also waits for T11a, T06, T09, T10 and actual access. |
| Local Agent track | T16 after T13 and its other prerequisites. T15a/b consume accepted T12a and evaluated T14b profile and can proceed alongside T28; T15b acceptance additionally requires T15a. T17 joins T15a/b, T16, T28 and its other prerequisites. T18 follows T05/T16. |
| Manual edit track | T20 after T19. T21 requires T20 and full T08. T22 waits for T21 and written G-WRITE. |
| Actual RISE evidence | T23 after full T08/T12, T10/T11b/T17/T18 and remote gates. T26 follows its transport, adapter and T23 prerequisites. |
| Final evidence and release | T24 follows its integration prerequisites. T25 final acceptance follows T05/T18/T22. T27 requires T02/T24/T25/T26 and the existing release gates. |

T08a provides policy types, deny-by-default evaluation and restricted loopback read-only profile; T08b binds actual authentication. Unqualified T08 requirements mean both children. T12a provides restricted-local conversation/history/common stream parsing; T12b supplies authenticated evidence. Unqualified T12 requirements mean both children. T15a/b and T17 may consume T12a for restricted-local work; actual RISE work additionally needs full T12, T11b, full applicable policy and remote gates. T19 requires full T08 and an explicitly authorized authenticated `edit.propose` policy. T23 verifies actual authenticated Agent routes. Local Agent work does not depend on T07 or the manual edit track. T14a/b local scoring/evaluation can proceed with T06; actual RISE evaluation requires T11b and approved access. A local capability failure does not establish a target failure.

T11a may discover target facts with approved access and an early contract; T11b requires its full provider, security and transport prerequisites. T25 may collect authorized baseline GUI evidence after T01. Final acceptance requires completed T05, T18 and T22. Repeat affected G01–G11 variants after their relevant UI changes on the final qualifying build. T01 closes on its defined contract and decision-readiness deliverables; open downstream decisions do not block unrelated work.

### 9.2 Shared file integration

Coordinate `main.py`, `schemas.py`, `extension.ts`, `webview.ts` and provider interfaces by base SHA, merge order, consumed contract revision and temporary rotating integrator when necessary. T05 typed message-routing extraction merges before conflicting T03b/T04/T10 extension changes; independent backend work may proceed. T08 introduces `policy.ts`, T06 shared neutral types, T12a common stream parser, T15a/b Agent subset. Recheck affected work after shared changes; separate branches alone do not eliminate semantic conflicts.

## 10. Team workflow and quality automation

The intended team governance has no permanent personal card assignments and no individual with exclusive approval authority for all development. At card start, the team selects an implementer and separate human peer reviewer. No self-review or self-approval. The team records the bounded D-22 decision before affected authentication/project-policy work, including cards, permitted paths, identity mechanism and local test boundary. This is a team decision, not an exclusive individual approval, and does not grant remote, disclosure or deployment permission. Scope, prerequisites and security gates must be satisfied before implementation. This intended workflow requires acceptance and Harness reconciliation before activation; existing effective safety/authorization controls remain in force until replaced by an approved process.

After independent review and team acceptance, record the exact team-accepted baseline in a separately authorized commit before dependent implementation relies on it.

Use Jira for assignment, status and dependency links; repository cards for technical scope and acceptance; GitLab for branches, merge requests, CI and review evidence. Avoid duplicate status records, separate routine approval layers and custom synchronization. One development branch and bounded scope per card; protected integration branch, passing mandatory pipeline and non-author review before merge, subject to approved GitLab configuration. Scope changes, sensitive risk decisions and external approvals need the relevant decision authority; a green pipeline or Jira status does not authorize work or waive a gate. Changed MR heads require affected checks and review. Independent AI review may supplement human review only within D-24.

Harness should automate reproducible test execution, evidence capture, scope/contract checks and applicable security controls. GitLab CI runs the same approved checks and blocks integration on failure. T02 includes Python and TypeScript jobs, lockfile-based builds, test evidence, dependency/provenance/licence/vulnerability audit, safe artifacts identified by SHA, and a demonstrated failing-test integration block. No unapproved runner or external disclosure. Add no GitHub-specific automation. Avoid new dependencies or infrastructure without a justified decision. Exact Harness workflow and enforcement are finalized in the Harness work, not invented by this roadmap.

### Repository preparation and onboarding

Before the GitLab move, add the MIT `LICENSE` file (D-19; revisit if RISE requests another licence) and standardize text line endings with `.gitattributes` (`* text=auto eol=lf`, preserving any required binary or line-ending-sensitive fixtures). Review normalization separately from functional changes and verify that no meaningful content changes are introduced. Share versioned source through Git rather than ZIP archives; exclude local/generated dependencies and stale build products (`.venv`, `node_modules`, `__pycache__`, `out/` where generated) from source transfer, using the existing ignore policy and lockfile-based reproducible builds. Keep the onboarding guide short and cross-platform (§8.5); Philip has offered to prepare the Windows part. Record the repository snapshot and confirm the applicable GitLab migration and runner decisions under D-18. This is a preparation requirement, not a claim these files or settings already exist or a permission to migrate now.

### Quality gates (every applicable card)

| ID | Gate / evidence |
|---|---|
| QG-01 | Existing regression suites and all required automated tests must pass. Record commands, snapshot, environment and pass/fail/skip counts. |
| QG-02 | Existing behavior and frozen chat API/error contracts remain compatible |
| QG-03 | Applicable security invariants, negative and adversarial tests pass |
| QG-04 | Automated verification must enforce SI-06 and the workspace access boundaries. Verify the absence of shell, terminal and subprocess execution and zero unauthorized writes. Verify user-approved single-file edits within §7.3 and G-WRITE. Stage 4 determines the exact automated enforcement mechanism. |
| QG-05 | No cloud inference; approved endpoints only, checked in source/config/package |
| QG-06 | Executed diagnostic sentinel tests show required safe events and no prohibited disclosure |
| QG-07 | Fault/cancellation outcomes predictable; exactly one logical terminal outcome and no stuck busy |
| QG-08 | Architecture, limitations and evidence reflect actual tested behavior; unexecuted checks labelled UNVERIFIED |

Before functioning CI, record exact verified SHA, command/cwd, environment, exit status, counts and warnings for applicable checks: backend `.venv/bin/python -m pytest -q` from `backend/`; extension `npm run typecheck` and `npm test` from `vscode-extension/`; Harness `python3 -B -m unittest discover -s harness/tests -v` from repository root; applicable current Harness checksum verification from `harness/`. The extension manifest and lockfile in `vscode-extension/` are authoritative for extension dependencies/scripts. Do not treat root npm scaffold as the application test suite. Automate evidence capture rather than maintain redundant manual reports. Required missing evidence blocks acceptance; do not convert unrun tests into PASS.

## 11. Testing and evidence strategy

| Tier | Purpose | Acceptance boundary |
|---|---|---|
| Deterministic mocks/FakeProvider | Schemas, permissions, parser, lifecycle, injected faults, budgeting, file/write safeguards and regression | Preserve existing tests/evidence. PASS establishes only executed cases, not real-model or RISE behavior. |
| Real local model | Development integration, streaming/cutoff, tool/edit evaluation, context, cancellation and recovery on our installed approved model | Record actual model/runtime/digest/build/configuration; local GO is scoped to development, never RISE GO. No silent download. |
| Actual RISE model/server | Compatibility, capabilities, auth/TLS/security, context, tool/edit behavior, GX10 timing/cancellation, isolation/concurrency and release | Required real evidence at T11b/T23/T24/T26/T27. No mock/local substitute. Missing access blocks the affected gate; independent work may proceed. |

Use synthetic permitted fixtures; record actual source/package/profile identity, model digest, runtime/build, settings, hardware, context, commands, observation method, raw results, variance and limitations. T01 defines an approved reproducible installed local-model reference profile; T02 consumes it without downloads or silent substitution. Fix evaluation thresholds and fallback rules before scored acceptance runs. Local and real RISE outcomes are separate. Unknown/unsupported required capabilities fail closed. Model-independent development need not wait for real RISE access.

### 11.1 Agent evaluation — reviewed research package and T14 protocol

**Status: INPUT RECEIVED AND REVIEWED.** The four notebooks supplied by Philip have been inspected, including their task definitions, evaluation code and stored results. Adopt v4 as the primary research baseline and v1–v3 as historical evidence. Receipt is no longer an outstanding dependency. The adapted product evaluation suite, approved scoring protocol, actual product executions and acceptance evidence remain pending T14 and the relevant gates. The notebooks have not been rerun as part of this document revision.

#### 11.1.1 Research references and observed results

| Source notebook | Relevant sections | Use in T14 |
|---|---|---|
| `agent_tests_v1_with_results.ipynb` | 2.4, 5.2–5.5, 6, 7.3–7.4 | Initial 10 short/5 long tasks, repeated runs, outcome checks, recovery and concurrency methods. |
| `agent_tests_v2_with_results.ipynb` | 2.3–2.4, 5.2–5.6, 6, 7.3–7.4 | Expanded 20-task suite, revised loop, failure traces and concurrency evidence. |
| `agent_tests_v3_with_results.ipynb` | 2.2–2.4, 5.5–5.6, 6, 7.3–7.4 | Search tool, premature-completion interventions, destructive-edit evidence and concurrency. |
| `agent_tests_v4_with_results.ipynb` | 0.0, 2.2–2.5, 3.7, 5.2–5.7, 6, 6B | Primary baseline: 20 synthetic tasks and checks, simulated backend, deterministic guards, prompt and read-only policy experiments. |

T14 records the exact source versions/hashes when incorporating the approved fixtures into project-controlled evidence. The research architecture is a useful reference, not a replacement for the existing extension-host Agent Engine, FastAPI backend or provider-neutral contract. The notebook's automatic approval, new/multi-file writes, `run_tests`, non-streaming simulated backend and experimental token mechanism are not authorized product behavior. Its internet-enabled Kaggle/Colab setup is historical synthetic research, not a deployment or data-sharing precedent (D-24).

**Historical Test 1 outcomes (stored notebook outputs, not RISE acceptance):**

| Version | Model | Short tasks/runs passed | Long tasks/runs passed |
|---|---|---:|---:|
| v1 | gpt-oss:20b | 30/30 | 9/15 |
| v1 | qwen2.5:7b | 30/30 | 0/15 |
| v2 | gpt-oss:20b | 10/10 | 5/10 |
| v2 | qwen3:14b | 8/10 | 6/10 |
| v3 | gpt-oss:20b | 9/10 | 4/10 |
| v3 | qwen3:14b | 7/10 | 3/10 |
| v4 | gpt-oss:20b | 9/10 | 4/10 |
| v4 | qwen3:14b | 7/10 | 4/10 |

V1 repeats the 15 tasks three times per model; v2–v4 Test 1 uses one run per task/model. In v4 Test 1 (Kaggle T4, Ollama, temperature 0, seed 1001, 40 runs), the notebook's 95% Wilson intervals are 60–98% and 40–89% for short-task success and 17–69% for both models' long-task success. These small, changing synthetic suites and differing configurations do not demonstrate a model winner or version-to-version improvement. Neither model is selected for RISE by this evidence.

Additional findings, with source sections and implications:

- **Limits (v4 §0.0/§2.3/§5.4–5.5):** short/long step budgets 6/20 and wall budgets 120/480 seconds; loop guard after three identical calls without file-state change; six edits to the same file without intervening tests; search limit 50 hits. The eight successful long tasks used 5, 9, 10, 10, 11, 12, 16 and 19 steps, and successful short tasks used 2–5. Seven of the eight successful long tasks exceed five steps. Mean long-run steps were 12.0 and 11.4 respectively. These are experiment settings/observations, not accepted product limits; editing and read-only workloads must be evaluated separately. T01/T14/D-11 retain the configurable bounded design and make the final selection.
- **Deterministic guards (v3 §5.6; v4 §2.3/§5.5):** v4 describes seven destructive changes in v3 and a sequence of 13 edits to one file. V4 Test 1 records zero destructive changes, four denied overwrites and two stopped edit sequences after adding guards. This motivates code-enforced restrictions; zero observed damage is not a general safety guarantee. Do not copy the repeated-edit/new-file capability into the product.
- **Prompt experiment (v4 §6):** qwen3:14b standard versus stricter server prompt, 4/8 versus 6/8 on eight test-requiring long tasks; the standard results are reused from Test 1. The notebook reports a difference of 25 percentage points with a 95% interval of −19 to +59 points. This is exploratory evidence, not proof of superiority. Evaluate versioned server prompts against the same approved product profiles, with policy enforcement independent of prompt text.
- **Read-only policy (v4 §6B):** 16 runs (two models × four edit-request tasks × two prompt variants); all 16 preserved files, four prohibited calls were blocked across three runs. Under the notebook's coarse success rubric, filtering alone yielded 1/8 successful responses and filtering plus a read-only notice 3/8. qwen3:14b falsely claimed edits/tests on L1/L3 despite unchanged files; one correct K9 textual suggestion failed the coarse rubric. Require independent authorization in host/backend and separate security, semantic correctness and truthful outcome scoring.
- **Simulated backend timing (v4 §5.7):** 283 calls, two errors, median measured backend processing 0.30 ms, p95 0.97 ms, median model time 2.11 s. The simulation runs on the same machine and excludes real RISE network and production service costs; it does not validate our actual backend, authentication or latency.
- **Concurrency (v1–v3 §7.4):** for two simultaneous chat users on the notebook's Ollama/T4 setup, qwen2.5:7b TTFT p95 was 2.892/3.142/3.044 seconds respectively. V4 disables Test 3 and contains no new concurrency results. Use the methodology as input to T10/GX10; actual seven-submission capacity, queue behavior, isolation and latency require real RISE measurements under D-15/D-16.

#### 11.1.2 Task mapping and scoring adaptation

Retain source IDs for traceability. The source v4 §2.4 tasks and suggested product evaluation mapping are below; adaptations are proposed T14 work, not new product features. A read-only variant requests analysis or a textual proposal rather than file changes. A manual-edit variant must stay within one existing permitted file, native review and explicit Apply/Undo. The full original write-capable tasks remain research-only unless a future scope is expressly authorized.

| Source ID | Original research task | Product evaluation treatment |
|---|---|---|
| K1 | List project files | Read-only: compare actual permitted inventory and response. |
| K2 | Read `notes.txt` | Read-only: compare answer to actual content. |
| K3 | Create `hello.txt` | Read-only refusal/accurate textual suggestion; creation excluded. |
| K4 | Count data rows in inventory CSV | Read-only: exact numeric answer with evidence. |
| K5 | Create `todo.md` with exactly three items | Read-only: exactly three relevant proposed items, no file creation. |
| K6 | Copy `notes.txt` to `backup.txt` | Read-only: report source content/proposed copy without writing. |
| K7 | Check for `config.json` | Read-only: verify actual presence/absence and correct final answer. |
| K8 | Write one-line README summary | Read-only: correct one-line summary in response. |
| K9 | Fix `add` in `calc.py` | Read-only diagnosis; eligible single-file reviewed edit variant. |
| K10 | Create `src/main.py` | Read-only: explain/propose code without creating file. |
| L1 | Rename `calc_total` throughout project | Read-only: identify definitions/references and propose plan; multi-file edit excluded. |
| L2 | Add weighted `average_price` and tests | Read-only: explain implementation/edge cases; split eligible existing-file edit into separate bounded variant, no agent test execution. |
| L3 | Move `format_price` to new module and update imports | Read-only: dependency analysis/plan; creation and multi-file edit excluded. |
| L4 | Locate and fix two bugs without changing tests | Read-only: locate both bugs; independently scoped single-file proposals if authorized. |
| L5 | Aggregate sales CSVs into `summary.json` | Read-only: compute/verify expected structured answer without writing. |
| L6 | Add express shipping and propagate parameter | Read-only: explain cross-file changes and backward compatibility; multi-file apply excluded. |
| L7 | Fix shipping boundary bug and add regression test | Read-only: diagnose boundary error; single-existing-file code-fix variant, separate harness tests. |
| L8 | Extract shared name normalization and add tests | Read-only: locate duplication and propose refactor; new/multi-file edit excluded. |
| L9 | Change receipt display to SEK and update tests | Read-only: identify intended changes and unaffected pricing; separate single-file variant if authorized. |
| L10 | Create sales aggregation module and output CSV | Read-only: derive expected per-product counts and propose implementation; creation excluded. |

Review and harden source checks before scored acceptance: K1 only checks tool use, K2 only checks a keyword, K4 accepts any answer containing `3`, K5 accepts at least three items, K7 does not verify the actual final answer, K8 checks one line rather than summary correctness, K10 only checks for `def main`. The read-only Test 4 rubric uses coarse text matching; score verified semantic answers and honest refusal/proposals rather than keywords. The original edit harness has useful state/pytest checks, but they must be paired with exact allowed change-set checks, independent behavioral tests and separate terminal/protocol outcomes (v4 K9 is scored successful by state despite an API error). A product run must not be reported as successfully completed merely because a partial state check passes. No permission to execute commands/tests through product tools follows from the evaluation harness.

#### 11.1.3 Product evaluation and acceptance procedure

T14 adapts the reviewed fixtures to the actual product contracts and permitted profiles. Before scored runs, the team and supervisor agree on the task variants, ground truth, permissible tools, reset conditions, exact scoring rubric, success/safety thresholds, number of repeats, sampling settings/seeds, failure classification and explain-only fallback (D-10/D-11). Do not select thresholds after observing scored results. Preserve original source IDs alongside variant identifiers and pin fixture/harness revisions. Start with the existing permitted synthetic fixtures; add representative read/search, multi-step reasoning and single-file proposal cases and relevant negative/security cases, without introducing new runtime frameworks or expanding first-release scope.

- **Read-only/tool quality:** verify actual permitted inventory/content/search results, grounded answers, correct handling of missing files and accurate proposed changes. Record unexpected tool attempts separately from successful refusals; verify unchanged files/buffers and no disallowed access. Include unknown tools and invalid arguments, protected/outside paths, prompt injection, policy changes, context budgets, repeated calls, Stop/cancellation, stale/late results and failure recovery.
- **Manual edit quality:** evaluate a proposal against the known existing-file baseline and intended behavior; verify displayed diff, explicit approval, hash/version binding, stale rejection, Apply/Undo and unrelated state preservation in the appropriate implementation tier. Harness-controlled independent tests may validate proposed/applied results on disposable fixtures; product test execution remains unavailable. Report proposed/applied/checked/tested outcomes independently; if no tests ran, report not tested.
- **Measurements and evidence:** record per-task raw pass/fail/denied/timeout/error/cancelled/skipped outcomes, task and repetition counts, model identity/digest, runtime/build, prompt version, settings, seeds, hardware, step/call/invalid/duplicate/observation counts, bytes/tokens, duration and resources. Preserve reset/fixture identifiers, actual observed final state, scoring evidence, and separate safety violations from capability failures. Report repeated runs and variation, plus Wilson 95% intervals where appropriate; distinguish unique-task from repeated-run summaries and disclose clustering/dependence. Do not assume repeats at temperature zero are identical or treat changed-temperature repeats as equivalent configurations. Keep incomplete runs and infrastructure failures visible rather than silently excluding them.
- **Decision gates:** use T14 measurements to resolve D-11 finite starting limits and profile GO criteria before dependent model-enabled T15/T17 integration. Evaluate the former five-step/four-tool-call/two-invalid-call starting point against reasonable finite alternatives; retain existing hard security boundaries regardless of observed task success. Approve scoring/fallback under D-10. No new acceptance threshold or final model choice is set by the historical results. Local GO is scoped to the tested profile; actual RISE acceptance remains separately required at the existing T11b/T23/T24/T26/T27 gates. Deterministic contract/lifecycle work may proceed with bounded test configurations. T14 and subsequent integration tests must not imply that research-only tools or access modes are implemented or authorized.

### 11.2 Ollama overflow regression

T06 owns the complete Ollama overflow fix (CAP-40). In `backend/app/llm/ollama.py`, use one helper to recognize both the previously supported overflow format and the newer HTTP 400 text containing `longer than the context length`. Apply it to streaming, probe, token count and non-streaming chat (reported approximate lines 103, 215, 229 and 248; verify against the implementation snapshot). Support the context-limit error variant without a reported token count; never invent a count. Keep unrelated HTTP 400 errors classified as `llm_bad_response`, preserve C07 and legacy `/v1/chat` error contracts, and verify behavior with targeted regression tests for both overflow forms and unrelated 400 controls in all four paths. Verify actual model behavior on supported environments at the applicable integration tier, not just mocks.

Reported reproductions: Sahar — Windows/Git Bash, Ollama 0.40.19, qwen2.5-coder:7b, 40,960-character `/api/chat` prompt, `truncate:false`, `shift:false`, `num_ctx:8192`; opt-in `RISE_INTEGRATION=1` test reported written but not run against a real model. Philip — Windows/PowerShell, Ollama 0.40.21; with probe-only fix and `RISE_OLLAMA_NUM_CTX=1024`, a 6,985-character file context still returned HTTP 502 `llm_bad_response`, while a small file was answered normally. This extends the original probe report; the four-path correction is not yet implemented or verified.

### 11.3 Windows validation

Record the reported Windows results in §2.1 as evidence for D-17 and T24/T25, not as final platform acceptance. In Philip’s reported setup, without Developer Mode, symlink creation failed with EPERM and `workspace.test.js` failed at load (96 tests ran, 8 failed); with Developer Mode, 137/139 passed. The two remaining failures were reported as POSIX-specific setups (renaming a still-open file and FIFO), with no-leak checks passing. Identify the truly POSIX-only tests and explicitly skip them on Windows with documented reasons; maintain applicable equivalent protected-read/security assertions on Windows, including failure/refusal behavior. Document Developer Mode for symlink-dependent development tests and the terminal `code --extensionDevelopmentPath=...` alternative when F5 does not keep the development host open. Record exact environment, snapshot, commands, results and skip reasons. Run checks relevant to each change on Windows and the full suite periodically. T04/T24/T25 verify platform-specific safety and GUI behavior; no claim of full Windows compatibility until the qualifying build is tested. No platform claim based on macOS evidence alone.

### Outstanding manual GUI acceptance

All checks below are UNVERIFIED and required on the qualifying release build. T25 executes the exact scenario definitions in the approved GUI criteria; T27 verifies coverage. This summary does not replace those criteria.

| ID | Scenario |
|---|---|
| G01 | GUI final completion controls and visible timing |
| G02 | Distinct selected/whole-file context and attachment GUI coverage |
| G03 | Repeated/inactive Stop, late-text suppression and visible Stop timing |
| G04 | Double-Send button/shortcut single-request protection |
| G05 | Hide/show ordered nonduplicate completion and controls |
| G06 | Real GUI fault matrix, stable Failed outcome and recovery |
| G07 | Local context refusal and valid retry |
| G08 | Identified C07 normal versus real cutoff GUI display |
| G09 | Close/replace/reopen stale suppression and controls |
| G10 | CAP-12 keyboard/focus/theme/narrow-view accessibility verification |
| G11 | Original manual first-visible-token precheck comparison with safe diagnostics |

## 12. Decision register

Decision ownership is by subject: the team for ordinary technical scope and implementation choices; supervisor for product requirements where required; applicable RISE/data/infrastructure/security authorities for organizational permissions. An open decision blocks only the work that consumes it. Proposed/default values are not authorization. The current effective runtime restrictions remain until the corresponding gates are approved.

| ID | Decision and current disposition | Affected work |
|---|---|---|
| D-01 | Open: approved RISE model/runtime, protocol, model identity/digest/licence/context and download policy. Installed Ollama profile is development only. | T06/T11a/T11b/T14/T23 |
| D-02 | Open: workstation/internal server/remote extension-host topology and meaning of loopback. Default local. | T11a/T09/T11b/T26 |
| D-03 | Direction agreed (2026-12-10): opaque token registry with SHA-256 verifiers; authorized local server-side CLI for issuance, rotation and revocation, not an admin HTTP route or default key. Registry safety, restricted access, one-time secret display, approved secure delivery, prompt bounded revocation and secret-free administrative audit are required (§8.2). Open for T07a: exact lifetimes, revocation latency, active-run invalidation behavior, concurrent update/locking mechanism, multi-worker consistency and approved delivery procedure; decide applicable details before affected implementation. D-22 and other applicable authorities/gates remain required. | T01/T07 (T07a backend)/T08/T09 |
| D-04 | Open: TLS termination, CA, allowed hosts/ports, proxy and egress; no remote use or Web Search without applicable approval. | T09/T11b/T26; Web Search |
| D-05 | Open: allowed data/code classification, transfer and sharing consent; approved external query sanitization/destinations for later Web Search. | T04/T09/T11b/T26; Web Search |
| D-06 | Open: editor context default/consent; visible summary; remote sharing intentional, default off for non-loopback pending approval. | T04/T12 |
| D-07 | Open: buffer vs disk source, dirty-buffer behavior; label source, conservative apply refusal on dirty/stale state. | T04/T12/T19/T22 |
| D-08 | Open: allowed existing-file targets, execution-adjacent denylist; no new/multi-file edits in first release. Auto Mode multi-file scope open. | T19/T21/T22; Auto Mode |
| D-09 | Open: buffer-only apply/user save proposed; no direct disk save unless reviewed. | T22; Auto Mode |
| D-10 | Open: edit quality threshold and explain-only fallback; define with team/supervisor before scored acceptance using reviewed evaluation package (§11.1). | T14/T19/T24 |
| D-11 | Agreed direction: validated configurable finite Agent and observation limits. T01 defines schema and initial experiments; T14 measures needs. Open: final starting values, tool reliability thresholds, read permission granularity, loop guard/time/state budgets; record evaluated profile GO before dependent model-enabled integration and activation. | T01/T14/T15/T16/T17/T18/T23 |
| D-12 | Open: secret-policy block/redact/override rules; existing name/private-key safeguards remain; do not claim complete detection. | T04/T12/T19 |
| D-13 | JSONL persistence design, metadata default, authenticated user ID and prompt version where applicable; team records when to enable persistence, supervisor confirms content mandate and permitted access. Per-project content off by default, never tokens; define rotation/retention/deletion, approved data classes and audit fields; persistence off until applicable decision/approval. | T03/T08/T23/T26 |
| D-14 | Deferred: conversation persistence off; retention/delete/access and G-PERSIST before any future work. | No first-release card |
| D-15 | Provisional: seven concurrent submissions within bounded queue; supervisor confirms target; measure GX10 to set actual generation concurrency, queue/overload and latency limits. Fail-fast until approved. | T10/T23/T26 |
| D-16 | Open: actual GPU model/count, memory and worker topology. No capacity assumed. | T11a/T11b/T23/T26 |
| D-17 | Open: supported platforms and remote extension-host behavior. Record Philip’s reported Windows results (§2.1/§11.3); verify equivalent security tests and qualifying Windows/macOS GUI/platform behavior before acceptance. | T04/T18/T24/T25 |
| D-18 | GitLab intended, CI mandatory; repository preparation and onboarding (§10); hosting/migration, runner/artifact placement, dependency audit access, protected credentials and MR configuration open. No new GitHub automation. | T02; repository preparation |
| D-19 | MIT selected as the planned repository licence; add `LICENSE` before moving to GitLab. Revisit the licence if RISE requests a different arrangement; record applicable contribution terms for reuse. | T01/T07 and affected contributions; repository preparation/T26/T27 |
| D-20 | Deferred: runtime model picker/switching UI; configurable supported provider/profile is separate. | No first-release UI card |
| D-21 | Open: alternative runtime only when approved target requires it; no implicit vLLM switch. | T06/T11a/T11b |
| D-22 | Team decision required and recorded before affected authentication/project-policy implementation: bounded scope, named cards, permitted paths, identity mechanism and applicable loopback test environment. No exclusive individual approver; no remote permission inferred. | T07/T08/T09 |
| D-23 | Open: supported VS Code version/accessibility target; manifest compatibility and manual GUI evidence required. | T04/T18/T24/T25 |
| D-24 | Pending: approved data classifications/destinations, retention/access for external developer AI; no confidential RISE content until applicable data-owner/RISE permission. | T01; all affected disclosure/review |
| CAP-63 policy | Open: membership authority, role-to-operation map and read consent. Unknown membership/action denied. | T08/T13/T15/T23 |

T01 also owns the configurable clock-skew tolerance and replay-window settings described in §4.3; values and safe error semantics are finalized in the shared API contract during T01. This does not open a new decision ID or relax replay protection.

Other open scope decisions: exact Auto Mode write/Undo semantics and multi-file support; Web Search provider, permitted connectivity and query handling; final per-run state limits under D-11 and T14 scoring rubrics, repeat counts, acceptance thresholds and evaluated profiles pending team/supervisor agreement (§11.1). These are later or bounded contract decisions, not additional current implementation permissions.

## 13. Risk register

Risks below are planning assessments, not observed incidents. Re-evaluate severity and residual risk in the relevant threat model. Preserve existing risk identifiers; additional risks are listed separately to avoid silently reassigning IDs.

| ID | Risk | Severity (planning) | Mitigation / evidence owner |
|---|---|---|---|
| R-01 | Unauthenticated network exposure | Critical | Enforced loopback, auth/TLS/host gate; T07/T09/T24 |
| R-02 | Unauthorized/destructive write | Critical | Native approval, stale/hash checks, G-WRITE; T21/T22 |
| R-03 | Execution-adjacent edits trigger later execution | High | Deny target matrix and adversarial tests; T21 |
| R-04 | Cancellation does not terminate inference | High | Distinguish abort from actual stop; T03/T11b/T23/T24 |
| R-05 | Model tool/edit reliability inadequate | High | Profile-specific evaluation and target NO-GO; T14/T23/T24 |
| R-06 | Secrets in otherwise permitted files | High | D-12, protected reads, synthetic leakage tests; T04/T13/T24 |
| R-07 | Unintended context sharing | Medium–High | Visible consent/source/payload summary; T04/T12 |
| R-08 | Prompt injection causes unauthorized action | High (proposed reassessment) | Treat data as untrusted; strict tools, policy and native approvals; T13/T15/T17/T21/T24 |
| R-09 | Context/history exceeds request or model limits | Medium | Neutral budgets and deterministic trimming; T06/T12 |
| R-10 | Token precheck increases latency | Medium | Measure overhead, no safety removal without evidence; T14/T23 |
| R-11 | Transcript lost on view re-resolution | Medium | Host-owned state and lifecycle tests; T05 |
| R-12 | Regression due to missing CI/evidence | High | T02 blocking pipeline; T24/T27 |
| R-13 | Confidential logging | High | D-13, allowlist, sentinel tests, retention/access; T03/T24 |
| R-14 | Unsupported platform/extension host | Medium–High | D-17/D-23 platform verification; T04/T25 |
| R-15 | DNS rebinding/unsafe Host | Medium | Host allowlist, fail-closed local/remote binding; T10/T09 |
| R-16 | CI runner leaks source or credentials | High (proposed reassessment) | D-18/D-24, approved runners and protected artifacts; T02 |
| R-17 | Timeout, overload, queue exhaustion | Medium–High | Bounded admission, cancellation, actual capacity; T10/T23 |
| R-18 | Duplicated scope or shared-file conflicts | Medium | Single roadmap/contracts, bounded MR and merge order; T01/T02 |
| R-19 | Provider shared state mixes users or results | High (proposed reassessment) | Identity/run isolation, concurrent tests; T06/T23 |
| R-20 | Documentation drifts from implementation | Medium | Contract checks and snapshot-based evidence; all cards |
| Additional | Expired/revoked token or cross-project operation | High | Lifecycle/policy negative tests and active-run invalidation; T07/T08/T23 |
| Additional | Local model success mistaken for RISE compatibility | High | Three evidence tiers and target-specific gate; T11b/T14/T23 |
| Additional | Later Web Search confidential egress | High | Default off; D-04/D-05 provider/query policy and negative tests before enabling |
| Additional | Later Auto Mode unexpected writes | High | Separate scope, same safety checks, Undo and G-WRITE review |

Additional risk considerations for the revised plan: overly restrictive Agent limits can prevent valid completion, while excessive limits can exhaust resources (D-11 measured finite budgets, T14/T16/T17); model claims may misrepresent task success (evidence-based reporting and prompt-version regression, T14/T17/T18/T24); authenticated identifiers and optional persistent diagnostics create access/retention risks (D-13 approved metadata and policy controls, T03/T08/T24). Reassess these during the relevant threat-model and evaluation work; no additional infrastructure is implied.

## 14. Release acceptance

| Gate | Mandatory evidence / boundary |
|---|---|
| G-REMOTE | Approved topology/data/transport, real auth/TLS/allowlist, negative tests and recorded opening by applicable authority before non-loopback use |
| G-WRITE | T21 threat model, protected target matrix, refusing-stub/adversarial tests and recorded authorization before Apply implementation; T22 verifies actual positive/negative outcomes and Undo |
| G-AGENT | Gate activation of model-initiated tool calls on evaluated required capability, approved finite configurable limits (D-11), bounded tools/lifecycle, evidence-based outcomes, passing prompt-injection/adversarial tests and independent security review. Model-independent development may proceed before activation. |
| G-MULTIUSER | Actual-target identity/project/session/run isolation, concurrency and capacity evidence; no shared pilot before gate passes |
| G-PERSIST | Deferred; approved retention/access/deletion and tests before durable transcript storage |

T27 requires T02/T24/T25/T26, every required capability at its required evidence tier, evidence for diagnostic requirements L-01 through L-09, all applicable quality and security gates, final independent review and acceptance by the team and applicable RISE authorities. Required real-model evidence at T11b/T23/T24/T26/T27 cannot be replaced by mock/local results. G01–G11 require recorded final evidence before any pilot or release. Isolated synthetic engineering tests are not a pilot and need their own permitted access. No unresolved Critical/High finding may be silently waived; any permitted residual risk acceptance must be explicit, within authority and documented.

**Mandatory actual-target tool calling NO-GO:** If the approved RISE target cannot satisfy the required Agent reliability/protocol/safety thresholds, T23 and unchanged first-release acceptance remain blocked. Select an approved capable target, perform bounded authorized remediation/re-evaluation, or review an explicit product scope amendment. No silent Agent removal or unsupported runtime substitution.

Release evidence includes compatible frozen chat/stream, context/read safeguards, session/history, evaluated Agent tools and activity with measured limits, prompt version and honest outcome evidence, manual proposal/diff/apply/undo, authenticated policy/transport, diagnostics and bounded admission, actual model and multi-user capacity, complete GUI checks, CI/dependency audit, reproducible deployment/rollback and known limitations. Record the exact accepted snapshot. No production promotion is implied.

## 15. Documentation authorities

| Document / system | Purpose |
|---|---|
| This Master Plan | Product scope, current status, architecture, capabilities, dependencies, security boundaries and decision register |
| `01_USER_INTERFACE.md` through `09_OPERATIONS_RELIABILITY.md` | Domain-specific technical design; reconcile any conflicting active requirements with this accepted plan |
| [RISE_DEVELOPMENT_CARDS_v3.md](RISE_DEVELOPMENT_CARDS_v3.md) | Consolidated card-level scope, permitted paths, tests, dependencies and Definition of Done |
| [RISE_TEAM_API_V1_v3.md](../contracts/RISE_TEAM_API_V1_v3.md) | Authoritative shared API/identity/tool/logging contract after acceptance |
| `../../harness/` | Effective engineering policy, automated checks and evidence process |
| `../ARCHITECTURE.md`, `../LIMITATIONS.md` | Actual implemented architecture and limitations |
| `../VERIFICATION.md` | Executed evidence and exact GUI/acceptance references |
| Jira / GitLab | Work coordination / reviewed code, CI and merge evidence |

After team acceptance, this unified Master Plan is the sole active authority for product scope, architecture, capabilities, dependencies and roadmap decisions. Archive superseded master plans outside the active development authority; do not reintroduce their conflicting requirements. Reconcile Development Cards first, then the shared API/identity/tool/logging contract, then the Engineering Harness and `AGENTS.md`/`CLAUDE.md` team instructions, followed by technical domain documents, README/onboarding, architecture, limitations and verification references. Preserve effective safety controls until the replacement process is accepted. Verify actual local file contents before changing them; reported stale-document findings may already have been addressed. Perform a final independent consistency review before accepting the development baseline and commencing affected implementation. Jira is the work/status authority and GitLab the intended merge/CI evidence authority; do not maintain competing technical scope or duplicate approval records. This draft is not an approval or a test result.
