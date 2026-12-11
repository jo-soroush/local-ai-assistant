# RISE Local AI Coding Assistant — 01 User Interface

**Document ID:** RISE-DOMAIN-01  
**Revision:** 1.0 — rebuilt technical design, 2026-12-10  
**Status:** Proposed for team review; not implementation authorization or executed evidence.  
**Repository destination:** `docs/development-plan/01_USER_INTERFACE.md`

## 1. Purpose and authority

Provide a secure, understandable and responsive VS Code experience for conversational coding assistance, deliberate workspace sharing, bounded read-only Agent activity and explicitly approved single-file changes. Extend the existing TypeScript extension; do not rebuild the application.

This is a technical design for the UI domain, not a separate development plan, API contract, task register or approval process. The following source revisions govern this design:

| Authority | Revision | Responsibility |
|---|---|---|
| `RISE_MASTER_PLAN_v4.md` | v4 | Product scope, architecture, capabilities, decisions and gates |
| `RISE_DEVELOPMENT_CARDS_v3.md` | v3 | Executable scope, dependencies, tests and acceptance |
| `RISE_TEAM_API_V1_v3.md` | v3 | Proposed shared wire, policy and diagnostic contracts; acceptance through T01 |

The frozen `../tasks/C07_TASK_CONTRACT.md` continues to govern existing chat streaming compatibility. `../VERIFICATION.md` holds executed evidence and the approved GUI criteria. The current effective Engineering Harness remains in force until an accepted replacement exists. Use document IDs/revisions and card IDs as references, not deleted per-card file paths. Reconcile canonical repository paths when installing the new baseline. A conflict with an authoritative document blocks affected work until reviewed; this domain does not override it.

## 2. Scope and reported baseline

| Area | Reported existing behavior | Target first-release behavior |
|---|---|---|
| Chat | Composer, chat, incremental streaming and Stop within accepted C07 scope | Preserve compatibility; reliable host-owned presentation and lifecycle |
| Context | Selection, whole-file context, explicit attachment and filename discovery | Accurate consent, source and payload summary; protected search/read |
| Conversation | Existing chat view; no host-owned multi-turn transcript established | Memory-only transcript, New Chat and visible history inclusion/omission |
| Status | Model display and limited connection/error handling | Truthful readiness, admission, authentication/policy status and safe diagnostics |
| Agent | No model-driven tool loop | Bounded read-only activity with real counters, outcomes and Stop |
| Editing | No authorized write workflow | Single existing-file proposal, full native diff, explicit Apply/Reject and verified Undo after gates |
| Accessibility | Complete GUI evidence not established | Keyboard, focus, themes and narrow-layout verification on supported targets |

The table draws on Master Plan §2. Sampled inspection of the [webview](../../vscode-extension/src/webview.ts) and [extension host](../../vscode-extension/src/extension.ts) confirmed the composer, incremental rendering, Stop handling and configured model display in source. It did not exercise the GUI or shared-target cancellation. G01–G11 remain UNVERIFIED.

**Exclusions:** automatic application, new-file or multi-file editing, product shell/terminal/test execution, external AI/telemetry, durable conversation storage, advanced Agent planning, runtime model picker and Web Search in the first release. T29/T30 remain separate later work; no active controls for those capabilities are required here.

## 3. UI architecture and ownership

```mermaid
flowchart LR
    U[Developer] --> W[VS Code Webview]
    W <-->|Typed intents and presentation state| H[Extension Host]
    H --> S[Session and request lifecycle]
    H --> C[Protected context and tools]
    H --> A[Bounded Agent controller]
    H --> E[Native proposal review and approval]
    H --> N[HTTP/SSE client and credential handling]
    C --> F[Workspace]
    E --> D[Native diff and permitted buffer operations]
    N <-->|Approved transport| B[FastAPI backend]
    B --> P[Policy, budgets and provider adapter]
```

| Boundary | Responsibility |
|---|---|
| Webview | Render host-provided state and safe text; send validated user intents; no privileged workspace access, raw tokens, direct inference or write authority |
| Extension host | Own transcript, active operation, routing, context consent, local guards, Agent controller and native approval; enforce lifecycle and policy before actions |
| Native VS Code surfaces | Credential entry, full diff, explicit approval and permitted WorkspaceEdit/Undo; do not substitute a Webview message for native approval |
| HTTP/SSE client | Enforce endpoint/transport and credential handling, parse applicable frozen or team contract, correlate and cancel operations |
| Backend | Authenticate and authorize; enforce resource limits, prompt version and inference contracts; no developer-filesystem access or second Agent loop |

Keep one host-owned source of presentation truth. The Webview is a projection, not the owner of session or permission state. Reuse existing TypeScript/Webview and VS Code APIs; no new UI framework or state-management dependency is required by this design. Exact source paths and module boundaries must be verified and authorized per card. T05 typed routing merges before conflicting T03b/T04/T10 extension changes, with shared-client coordination for T07b/T09/T15b.

## 4. Functional design

### 4.1 Chat and request lifecycle

- Retain the existing chat entry point, composer, Send, incremental response and Stop. Display current user/assistant messages and safe status/error text distinctly. Keep a single active request per view and reject duplicate Send intents at the host even when UI controls are bypassed.
- Disable Send while busy; enable Stop only for active work. Render pending/streaming/terminal states from the host, not timers or model-written claims. Normal completion, failure, stopped and denied outcomes must be distinguishable. Preserve C07 cutoff semantics; do not treat incomplete output as a successful complete answer.
- Accept streaming text incrementally through the appropriate validated parser. Preserve frozen legacy/C07 contracts; consume new conversation/Agent event subsets only through the accepted team contract. Do not create a second wire format in this domain.
- Bind updates to the active session and request/attempt/run/turn identity as applicable. Reject stale, duplicate, malformed and misbound events according to the host lifecycle and contract. Do not append late tokens to a new operation.
- Stop aborts applicable transport and local work, invalidates the active attempt and restores usable controls once. For a known team run, use the contract's bound cancellation procedure through the client. Repeated/inactive Stop is harmless. Display the local stopped outcome without asserting physical inference/GPU termination unless independently evidenced.
- Return controls to usable state on every terminal path, including malformed stream, timeout, cancellation, local refusal, disconnect, unavailable inference and authentication/policy denial. Retry is an explicit new user attempt when permitted, never an automatic redispatch of a possibly executed Agent/edit operation.

A conceptual presentation flow is `idle → pending → streaming/active → terminal → idle`; cancellation may pass through a stopping state. This is a UI abstraction, not a new wire enum or mandatory internal state-machine implementation. Terminal history remains visible where applicable after controls return to idle.

### 4.2 Context and history transparency

- Present selection, whole-file context and explicit attachment as distinct sharing choices. Show source (buffer/disk), allowed local display label and relevant selection scope before sending. Allow removal or disabling before dispatch. No implicit broader attachment or repository scan.
- Generate the pre-send summary from the actual serialized payload/host manifest: context kinds and sources, history counts and included/omitted turns; no file content in the summary. Keep local display labels separate from permitted wire metadata. Do not expose absolute host paths to the backend.
- Use the existing protected context/read path; revalidate before access/transmission. Display a safe actionable reason for no editor, unauthorized scope, protected file, unsafe source, excessive size or unavailable context as applicable. Preserve local defenses; UI controls cannot authorize or bypass file policy.
- Treat D-05/D-06/D-07/D-12 as open where specified. Do not finalize default consent, remote sharing, buffer/disk or dirty-document semantics here. State the actual source; never imply saved content when using a buffer.
- Keep one budget policy across host and backend. Label token estimates as approximate; do not silently clip selected code or current message. Tell the user when older complete history pairs are excluded from the request; retain the visible transcript. On context-limit refusal, require an explicit bounded new attempt with updated summary.
- Previous attachments are not automatically reread or reattached. Search results do not silently enter prompts; model-driven sharing remains within approved root/consent/policy and budget scope.

### 4.3 Sessions and New Chat

- Keep the active transcript in extension-host memory, with no default persistence. Only completed user/assistant pairs enter reusable history; stopped, failed or denied partials remain visibly incomplete and excluded from subsequent history.
- New Chat clears transcript, pending context/session-associated proposal state and active work as applicable. Logout, identity/project/endpoint change and extension deactivation clear affected memory and cancel work. Never retain one principal/project's history in another context.
- Re-resolving a Webview reconstructs the correct current presentation from host state without duplicate messages. View disposal cancels active work without erasing the host transcript. Late events must not resurrect old state.
- Keep session identity separate from authorization. The backend validates history and effective policy; the UI cannot manufacture trusted system roles or prompt versions.

### 4.4 Authentication, policy, model and connection status

- Distinguish Restricted Local (explicit synthetic read-only loopback), Authenticated Local (real credential/policy, loopback) and Approved Remote. Render only actual host-confirmed mode/permission and readiness state. Authentication failure must never fall back to Restricted Local.
- Use native credential input/replacement/logout and SecretStorage under T07b. Never put tokens in Webview, settings, URLs, logs, errors or packaged artifacts. Server-issued identity and policy—not UI text—control permissions. On expired/revoked/forbidden access, refuse affected work and clear/cancel according to the accepted lifecycle and revocation policy.
- Distinguish live-but-not-ready, unavailable, model missing and busy states using validated client/backend outcomes; show approved model identity only when established. Never advertise unknown/unverified model capability or internal URLs. Do not infer readiness from liveness alone.
- Use safe actionable errors for invalid input, context overflow, connection, timeout, provider, authorization/policy, clock-skew and admission failures as defined by the accepted contract. Do not echo raw exceptions or payloads. Server request ID is a diagnostic detail only; before a response use the actual local attempt ID, not an invented server ID.
- Remote configuration and use remain gated by approved topology, transport and G-REMOTE. Disabling a UI control is not a security control: host/backend must independently refuse prohibited operations.

### 4.5 Agent activity and permissions

- Render actual proposed/running/completed/denied/failed steps, permission status and real counters from the bounded host controller. Display configured effective limits only when supplied by trusted runtime state; no fixed step number is established here. D-11/T01/T14 govern evaluated limits, and G-AGENT governs activation.
- Differentiate a model's requested operation from executed host evidence. Show permitted local tool labels and outcomes without expanding consent or exposing sensitive data through diagnostics. Read-only Agent tools are restricted to the accepted registry and effective permission subset (Team API §8). No editable tool schemas or parallel tool registry in the UI.
- Show bounded limit exhaustion, cancellation and safe denial/failure truthfully. Stop is available during model waiting and local tool work. Ignore late events after invalidation. Do not claim that a tool ran merely because text resembles a tool command.
- Presentation work may proceed with deterministic fixtures within authorized T18 scope; successful rendering does not establish model reliability or permission to activate Agent execution.

### 4.6 Native single-file review and edit workflow

1. User explicitly selects an eligible existing file/range; host validates current scope and permissions. A proposal requires authenticated `edit.propose` permission; Restricted Local cannot grant it.
2. Host requests and validates a structured proposal against the exact base snapshot. Display an explain-only fallback only when permitted by D-10; malformed/denied proposals must never cause a write.
3. Display the entire original snapshot and in-memory candidate in read-only native VS Code diff. Do not truncate the change or create temporary workspace files. Proposal identity and hashes must match the reviewed content.
4. Reject or close discards without modification. Native approval—not chat wording or a Webview message—binds proposal ID, target URI, base SHA-256, document version and candidate SHA-256. Before Apply, require current authenticated policy permission and independent local revalidation; refuse stale/dirty/changed/unauthorized state. T21 refusing-stub evidence and written G-WRITE are prerequisites to T22 Apply.
5. Apply only through the authorized single-file WorkspaceEdit path; verify resulting buffer and permit verified Undo without overwriting unrelated user changes. D-09 buffer-only/user save is proposed, not an approved final save policy. Surface failed/partial application or unsafe undo accurately; no implicit save or fallback overwrite.

Invalidate pending proposals on reload, New Chat, identity/project/endpoint change, stale/changed/dirty state or policy invalidation. Exact proposal/permission binding, lifetime and validation rules remain in Team API §13 and T19–T22; UI does not create its own permission mechanism.

### 4.7 Outcome reporting

Operation lifecycle and change/test evidence are separate. Use the Master Plan §7.4 labels from trusted host events or independently evidenced tests for the relevant snapshot:

| Label | Meaning |
|---|---|
| Proposed | Valid proposal presented; no application implied |
| Applied | Authorized change actually applied |
| Checked | Specific deterministic check completed; scope/result identified |
| Tests Passed / Tests Failed | Trusted actual applicable test results for the relevant snapshot |
| Not Tested | No qualifying test execution evidenced; explicitly state not verified by tests |

Labels may coexist (e.g. Applied + Checked + Not Tested). Reject, stale refusal, partial output, cancellation and failed application are not successful changes. Read-only answers report observed evidence and cannot claim writes or test execution. Do not add a product test-running tool. Model text cannot set these states.

### 4.8 Accessibility and secure presentation

- Preserve strict nonce-based CSP, safe text rendering (`textContent` for untrusted text), no external assets, and typed host-side message validation. Do not insert model/tool/file/error text as executable HTML; refuse unknown or malformed messages. No raw credentials, internal endpoint URLs or permission authority in Webview.
- Use VS Code themes, visible focus, meaningful labels, keyboard navigation and a usable narrow view. Avoid modal browser APIs for core flows. Provide readable status and error feedback without relying on color alone. Verify actual interaction and supported VS Code/platform behavior rather than claiming accessibility compliance.
- Keep model content, source, paths, prompts, diffs, tokens and transcripts out of default diagnostics as required by the shared contract. Safe local presentation is not permission to log or transmit the same data. T03b measures local first-visible-token timing and correlates only permitted metadata; D-13 governs additional approved logging.

## 5. Delivery traceability

This table maps UI responsibilities to existing card IDs; it creates no new cards, dependency edges, path permissions or assignments. Use Development Cards §2–4 and the appendices for exact acceptance.

| UI responsibility | Relevant CAP IDs | Cards |
|---|---|---|
| Chat, lifecycle, session and safe rendering | CAP-01–06, CAP-10–11, CAP-23, CAP-26 | T05; T03b/T09/T10 integration; T24/T25 |
| Context visibility and protected sharing | CAP-15–19, CAP-21–22, CAP-25–26 | T04, T12a/b, T13, T28; T24/T25 |
| Credential, policy and readiness presentation | CAP-07–08, CAP-13, CAP-48–50, CAP-63 | T07b, T08a/b, T09, T10; T18/T23/T24 |
| Read-only Agent presentation | CAP-10–14, CAP-35–37 | T15b, T16, T17, T18; T24/T25 |
| Proposal, native diff, approval and outcome | CAP-29–34, CAP-14 | T19, T20, T21, T22; T24/T25 |
| Safe diagnostics, failure recovery and accessibility | CAP-06, CAP-11–13, CAP-51, CAP-55, CAP-57, CAP-61 | T03b, T05, T10, T18; T24/T25 |

SI-10 applies throughout; also enforce relevant SI-01–SI-09, project isolation, QG-01–08, diagnostic requirements and release gates from the governing documents. The mapping is not a substitute for their exact criteria.

## 6. Verification and acceptance boundary

### 6.1 UI-focused verification

Use existing extension tests and accepted contract fixtures, actual local integration and actual approved RISE target evidence at the required tiers. Do not treat simulated events or static inspection as final GUI/model evidence.

| Verification focus | Expected evidence |
|---|---|
| Routing and lifecycle | Duplicate Send, repeated Stop, late/wrong identity events, disposal/re-resolve, terminal state and recovery; frozen chat compatibility |
| Context and history | Actual outgoing payload matches summary; denied read, no editor/dirty policy, removal, history trimming, isolation and valid retry |
| Auth and connection | Missing/expired/revoked credentials, failed policy, no fallback, readiness vs liveness, busy/timeout/clock-skew, safe error/ID correlation |
| Agent | Host-derived counters and outcomes, bounded stop/denial, no model-written success state, required evaluated-profile/real-target evidence |
| Native editing | Full diff equals exact candidate, reject/close no change, spoofed/stale/revoked approval refusal, authorized apply/verification/undo after G-WRITE |
| Security and usability | Malicious text/message fixtures, secret/content sentinel checks, keyboard/focus/theme/narrow view and supported-platform manual observations |

### 6.2 Outstanding manual GUI evidence

All eleven scenario IDs are required under T25 and final T27 acceptance. The following is a navigation summary from Master Plan §11, **not** replacement test definitions:

| ID | Focus | Baseline status |
|---|---|---|
| G01 | Final completion controls and visible timing | UNVERIFIED |
| G02 | Selection, whole-file context and attachments | UNVERIFIED |
| G03 | Stop repetition/inactive Stop, late text and visible timing | UNVERIFIED |
| G04 | Double-Send button/shortcut protection | UNVERIFIED |
| G05 | Hide/show ordered nonduplicate completion and controls | UNVERIFIED |
| G06 | Real GUI faults, stable Failed outcome and recovery | UNVERIFIED |
| G07 | Local context refusal and valid retry | UNVERIFIED |
| G08 | Normal completion versus real cutoff | UNVERIFIED |
| G09 | Close/replace/reopen stale-event suppression | UNVERIFIED |
| G10 | Keyboard, focus, theme and narrow-view accessibility | UNVERIFIED |
| G11 | Original first-visible-token precheck comparison | UNVERIFIED |

Obtain the exact approved G01–G11 definitions and variants from `../VERIFICATION.md` and the preserved C07 closure amendment before execution. Early T25 baseline is not final acceptance. Repeat affected scenarios on the final qualifying build after T05/T18/T22. Record actual snapshot, versions, model/profile, OS, steps, timing/observations and safe evidence; missing evidence remains UNVERIFIED. Do not assert physical generation termination from client abort alone.

## 7. Decisions and review constraints

- D-03/T07a: credential lifecycle, revocation and active-run effects; T01 defines clock-skew/replay settings. UI consumes stable safe outcomes; no fixed tolerance introduced here.
- D-05/D-06/D-07/D-12: data handling, consent, buffer/disk source and secret policy. Do not broaden effective access while unresolved.
- D-08/D-09/D-10 and G-WRITE: exact editable targets, save semantics, model proposal thresholds/fallback and native write gate.
- D-11 and G-AGENT: finite measured limits, permissions and evaluated profile before model-enabled activation.
- D-13: approved metadata fields and persistence/content policy. Default restrictions remain.
- D-17/D-23: supported platforms, extension-host placement, VS Code version and accessibility evidence; no blanket Windows or remote-host compatibility claim.
- D-22/D-24: applicable written authorization for affected auth/policy work and confidential external developer-AI disclosure; no implicit approval from this document.

**Design decision:** ADOPT the existing VS Code Webview/TypeScript host with typed routing, native privileged actions and host-owned state. AVOID a separate UI framework, duplicate API schema or permission engine without demonstrated need and reviewed change. The trade-off is that lifecycle and native-host integration require careful regression and GUI evidence; complexity is addressed by the existing cards rather than new infrastructure.

**Review status:** This document was newly authored from the three specified planning revisions, not by revising the superseded domain plan. No source changes, tests, builds, inference, exact repository path validation or independent acceptance were performed. Canonical document placement, actual source/contract compatibility and effective replacement Harness remain to be verified before adoption. The three governing documents are unchanged.
