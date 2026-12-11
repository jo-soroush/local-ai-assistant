# RISE Local AI Coding Assistant — Team API v1

**Document ID:** RISE-TEAM-API-V1  
**Revision:** v3 — 2026-12-10 — reference metadata only; Team API v1 protocol unchanged from v2  
**Status:** Team-agreed direction and feedback incorporated; exact revised contract baseline, repository compatibility, fixture validation and independent reconciliation remain pending. NOT IMPLEMENTED.  
**Repository location:** `docs/contracts/RISE_TEAM_API_V1_v3.md`\
**Language:** English

## 1. Authority, scope and acceptance boundary

This is the proposed sole cross-component team contract required by T01. It specifies the extension-host ↔ FastAPI interface, provider-neutral internal boundary, shared authentication/diagnostics interfaces, bounded Agent protocol and native edit-proposal boundary. It is not a second Master Plan or an implementation authorization. The team agreed on 2026-12-10 to the opaque-token/local operator CLI direction, associated registry/delivery/audit safeguards and configurable clock skew with a distinct safe error; remaining D-03 details are assigned to T07a and clock-skew settings to T01. Exact interface details, field shapes, route paths, numeric guardrails and protocol choices remain subject to T01 acceptance and verification; none are asserted to exist in the current product.

Planning inputs (complete targeted revisions of the team-accepted documents, incorporating the reported 2026-12-10 agreement; independent reconciliation still required):

| Canonical planning document | SHA-256 of drafting input |
|---|---|
| [RISE_MASTER_PLAN_v4.md](../development-plan/RISE_MASTER_PLAN_v4.md) | `d3aa098e79cd9ce23eb6178e9b6681e1218bca87cfea99096882247892d25745` |
| [RISE_DEVELOPMENT_CARDS_v3.md](../development-plan/RISE_DEVELOPMENT_CARDS_v3.md) | `915142a53c959b27c84220f8adfb55e0c2bec739ac95236d35d94c391503dd6b` |

Master Plan §§3–4, 6–8, 9–12 and 14 remain authoritative. Development Cards §1–3, T01, T03a/b, T06, T07a/b, T08a/b, T09, T10, T12a/b, T13, T14a/b, T15a/b, T16–T19, T21–T23 and T28 supply implementation boundaries. If this contract conflicts with those documents, stop the affected work and reconcile explicitly; do not silently change the product scope or frozen interfaces.

**Important limitation:** the exact current repository HEAD, frozen C07 and legacy request/response/error schemas, current provider signatures, GUI criteria and Harness files were not available for fresh source inspection during this drafting step. T01 must capture them at a pinned repository snapshot and compare the proposed contract before acceptance. The existing contract files must be preserved or referenced rather than reconstructed from memory. All source-dependent verification, product tests and actual RISE acceptance are UNVERIFIED. This draft grants no remote, disclosure, write, Agent activation, migration or deployment permission. No repository files are changed by this draft.

## 2. Component and trust boundaries

| Component | Owns | Does not own |
|---|---|---|
| VS Code webview | Safe rendering, composer, context summary, activity and outcome presentation | Raw bearer credential, authorization, trusted native approval, filesystem or provider access |
| VS Code extension host | In-memory session/history, consent, Agent controller, protected workspace tools, local policy checks, proposal/diff validation, native approval/Apply/Undo | Trusted system role, server principal, server policy authority, provider-specific tool protocol |
| HTTP/SSE client | Typed serialization, bounded response parser, correlation, cancellation, approved transport, SecretStorage integration | Direct model access, automatic insecure fallback, raw credential exposure |
| FastAPI backend | Identity, project/operation policy, admission, validation, bounded ephemeral correlation/observation state, system prompt, diagnostics, provider dispatch | Developer filesystem, native approval, second Agent orchestration loop, durable transcript |
| Provider adapter | Approved endpoint calls, normalized response/tool deltas, capability and readiness checks, token accounting and cancellation evidence | Authorization, filesystem, tool execution, model choice based on untrusted input |
| Inference runtime | Approved profile execution | Trusted decisions, file access or execution permission |

Only the extension host opens developer files. Model output, context, tool observations, client fields and UI messages are untrusted. Deterministic security controls cannot be overridden by prompts, model output or user chat text. Backend policy is necessary but never sufficient for local read consent or native write approval. The first release contains no shell, test execution, subprocess, new-file or multi-file editing, Auto Mode, Web Search, durable conversation, RAG, cloud inference or external telemetry.

## 3. Compatibility and API versioning

### 3.1 Frozen routes — inventory before T01 closure

| Existing route (reported) | Frozen boundary | T01 verification requirement |
|---|---|---|
| `GET /health` (verify method) | Existing liveness shape and minimal public behavior | Capture method, status, response fields; verify no secrets or topology disclosure |
| `/v1/model-info` | Existing model-information schema and error behavior | Capture exact method, fields, model-unavailable semantics and client consumption |
| `POST /v1/chat` | Legacy request, success/error response and limits | Preserve exact accepted shape; verify legacy overflow and disconnect behavior separately |
| `POST /v1/chat/stream` | C07 request, headers, SSE event names/payloads, ordering, terminal/error rules, bounds and Stop behavior | Capture authoritative C07 contract, fixture examples, parser and tests; verify split chunks/Unicode, cutoff, failures and cancellation |

The Master Plan records that C07 Stop is implemented within its transport/lifecycle scope and that legacy non-streaming disconnect did not guarantee upstream cancellation in an isolated experiment. Do not equate transport close with observed inference termination. Preserve authorized existing clients' wire compatibility. In authenticated modes, existing applicable endpoints still require authentication and authorization; no legacy-route bypass. T01/T07/T08 must document the security error mapping for legacy routes without inventing their frozen error envelope. If a necessary security change conflicts with a frozen contract, the team explicitly reviews the compatibility solution before integration. No route rename, implicit request transformation or provider switch.

### 3.2 New namespace and evolution

New team routes use `/v1/team/` and JSON `v: 1`. This namespace is a proposal, not a claim about existing routes. Keep the existing C07 parser/contract frozen; the new conversation and Agent event subsets share one new discriminated parser. Version incompatible schemas/events/semantics deliberately; do not silently accept new unknown fields or roles. The team pins a contract revision in every consuming card/MR, updates fixtures together and documents the compatibility matrix. No duplicate provider-specific public endpoints.

## 4. Transport, modes and identity

### 4.1 Mode and endpoint configuration

| Mode | Effective principal and policy | Required transport |
|---|---|---|
| Restricted Local | Server-fixed synthetic principal/project; profile `local-dev-readonly-v1`; no real bearer; explicitly selected, read-only authorized operations only | Loopback only; actual bind and upstream endpoint enforced |
| Authenticated Local | Server-validated individual principal, current project membership and allowed operation | Loopback only; approved credential lifecycle |
| Approved Remote | Same real authentication and project policy, plus approved topology/data/transport | HTTPS, trusted CA, exact allowlisted scheme/host/port, G-REMOTE before non-loopback use |

Mode is deployment/host configuration, never a request-controlled privilege switch. A failed/missing/expired/revoked credential in an authenticated mode is denied; never fall back to Restricted Local. Restricted Local must not silently accept a real credential as an identity override. Synthetic principal/project labels are proposed as opaque internal constants `restricted-local` and `restricted-local-project`; only the server derives them. Both hops (extension→backend, backend→inference) require their own applicable approval and endpoint policy. No redirects, downgrade, unapproved proxy routing, credentials in URL, arbitrary model/endpoint selection or hidden cloud fallback. Resolve the real extension host in remote development environments; a laptop's loopback is not necessarily the workspace host's loopback. Apply connection, idle and total deadlines independently. Do not log request URLs with query strings or raw network configuration.

### 4.2 Shared authentication interface (T07a/b; required minimum for T03a/b)

Authenticated product requests use `Authorization: Bearer <opaque-token>` over approved transport. The extension host retrieves it from VS Code `SecretStorage`; it never enters webview, settings, workspace, Git, VSIX, errors or logs. Header parsing rejects ambiguous/multiple credentials and malformed headers. No admin HTTP route, default administrator key, shared end-user credential or plaintext token storage. `/health` is the only minimal public exception unless an explicit reviewed policy says otherwise.

| Internal operation (logical interface, not public HTTP routes) | Input / result |
|---|---|
| `authenticate` | bearer secret → validated `Principal` or typed unauthenticated result; never returns secret |
| `issue` | authorized operator, target principal, approved expiry → new secret delivered once + safe credential reference |
| `rotate` | authorized operator, current credential reference and approved expiry → replacement secret once, old credential invalidated according to approved atomic policy |
| `revoke` | authorized operator, approved credential/principal scope → invalidation result and safe audit reference |
| `is_current` | server-derived principal and credential generation → current/expired/revoked/unknown result |
| `invalidate_active` | approved credential/principal/policy invalidation → prevent new work, invalidate applicable runs and signal cancellation under D-03 |

`Principal` is an internal server value: `principal_id` (opaque safe ID), `auth_kind` (`authenticated` or `restricted_local`), credential generation/reference only for secure internal invalidation, and no secret. Project membership/role is obtained from trusted server policy; client username, project selector or role claims never establish identity. Unauthenticated events have no authenticated principal. Restricted identity is explicitly synthetic in diagnostics. Credential generation/reference is not an allowed default log field.

Under the agreed D-03 direction, use an opaque token registry with cryptographically strong random tokens, SHA-256 verifiers (never stored plaintext tokens) and secure verifier comparison. Reuse Sahar's compatible issuance/revocation logic, Bearer checks and SecretStorage pattern only after compatibility/contribution review; replace the prototype's admin HTTP interface with a local server-side CLI operated by authorized operators for issuance, rotation and revocation. No admin HTTP route or default administrator key. The CLI is an administrative utility, not a product Agent tool or an exception to SI-06. T07a/b consume the same logical interface and error categories.

Restrict registry access to the backend and authorized local management process, not ordinary users. Updates must be atomic and safe under concurrent backend reads and operator operations, including interruption/failure recovery. Revocation must become effective within an agreed short, tested bound. Display a newly issued or rotated token only once to the authorized operator; deliver through an approved secure channel, never chat or logs. Record issue/rotate/revoke as safe administrative audit events without raw tokens or credentials; access, persistence and retention remain subject to D-13 and applicable policy (§14). No implicit audit-persistence approval.

T07a resolves and records the remaining D-03 decisions before implementing the affected behavior, subject to applicable team/RISE authority: exact configurable token lifetimes, maximum revocation latency, active-run invalidation behavior, registry update/locking mechanism, multi-worker consistency and approved delivery procedure. No numerical values, storage implementation or worker topology are selected by this revision. Existing D-22 authorization, T01 shared-contract acceptance and T03 integration/evidence requirements remain in force.

### 4.3 Policy interface (T08a/b)

`authorize(principal, project_selector, operation, resource_scope, expected_policy_version)` returns an effective server-derived decision or typed refusal. Resolve actual project membership and operation permission every applicable request/turn/result; version changes, revoked membership/credential, unknown action and cross-boundary binding fail closed. For Restricted Local, evaluate only the fixed synthetic project and restricted capabilities; no authenticated edit operation. Server-selected `policy_version` is opaque and must change on relevant policy changes. It is not a credential. A cached policy snapshot is a UI hint, not an authorization grant. CAP-63 authority, role map and read-consent granularity remain open.

Proposed operation vocabulary: `policy.read`, `chat`, `agent.run`, `workspace.list`, `workspace.search_names`, `workspace.read`, `workspace.search_content`, `edit.propose`, `edit.apply`, `edit.undo`, `edit.audit`, `run.cancel`, `readiness.read`. Each is denied unless explicitly allowed; tool operation permissions are distinct from `agent.run`. No write/test/shell tool operation or first-release Auto/Web permission. `edit.apply`/`edit.undo` require G-WRITE and D-08/D-09 plus host-native safeguards. Cancellation of one's own bound run must remain possible while permitted; revocation triggers server invalidation even when the now-revoked bearer cannot call cancel. A permission check never authorizes a different project/session or grants data-sharing consent.

## 5. New HTTP route inventory (proposed)

All new routes enforce applicable mode, authorization, strict body bounds, safe errors and diagnostics. Do not implement all routes in T01; they belong to the owning cards. `application/json; charset=utf-8` for JSON bodies; SSE is `text/event-stream; charset=utf-8`. No browser access, external web assets, automatic SSE reconnect or request retry. No cache of private responses; transport never uses credentials in query strings.

| Method / route | Operation / outcome | Owner / dependency boundary |
|---|---|---|
| `POST /v1/team/policy` | Current effective policy/profile and allowed operations | T08a/b; Restricted Local first, authenticated integration second |
| `GET /v1/team/readiness` | Bounded readiness status; separate from existing liveness | T10; no raw upstream errors or addresses |
| `POST /v1/team/chat/stream` | One conversation turn, shared SSE subset | T12a/b; no Agent or edit dependency |
| `POST /v1/team/agent/turn` | One model step: initial or bound continuation; shared SSE subset | T15a/b; T16/T17 own orchestration, T28 content search |
| `POST /v1/team/runs/{run_id}/cancel` | Best-effort cancel / invalidate one's own active or observation-waiting run | T12/T15/T17 as applicable; no guarantee of upstream stop |
| `POST /v1/team/edit/propose` | Single-file proposal JSON, no mutation | T19; full T08 and T14; independent of Agent runtime |
| `POST /v1/team/edit/permission` | Fresh permission check for an opaque proposal reference and requested apply/undo action | T21 refusing design/stub only; T22 functional path only after G-WRITE |
| `POST /v1/team/edit/audit` | Strict safe native-event report with server-derived identity and scoped permission | T08/T19–T22; bounded design under D-13; no claim of independent attestation |

The edit permission/audit routes are proposed interface details to meet CAP-52, CAP-63 and L-05; the team may consolidate the two into a smaller equivalent approved interface. They cannot change the approved card dependencies: T08 defines operation policy/audit contracts, T19 consumes them for proposals, T21/T22 for native writes. No new service, database, broker or framework is required. No runtime model-selection API, arbitrary tool endpoint, bulk edit, execution or future-feature route is exposed in v1 first release.

## 6. Shared JSON envelope, identifiers and validation

### 6.1 Types and ownership

Object schemas are closed: reject unknown properties, duplicate JSON keys, invalid UTF-8, invalid number types, non-finite numbers, excessive nesting/length and malformed identifiers. Required fields cannot be null; optional fields are omitted unless explicitly declared nullable. All body sizes are UTF-8 bytes before JSON parse and checked during read, not only after allocation. Integers are exact bounded nonnegative values (booleans are not integers); ID/counter validation is consistent in Python and TypeScript. Proposed UUIDv4 strings are lowercase canonical UUIDs for randomly allocated identifiers. `project_id`/profile/version labels are opaque bounded safe server-issued identifiers (ASCII `[A-Za-z0-9._-]`, 1–64 chars, no filesystem semantics). Do not use any ID as authorization.

| Field | Type / origin | Rules |
|---|---|---|
| `v` | integer literal 1 | Required on new JSON requests/responses and events |
| `attempt_id` | host-generated UUID | Unique per new HTTP attempt; replay guard only, never authoritative request ID |
| `issued_at` | host UTC RFC3339 timestamp | Bounded replay-window check for mutating/new-work requests; not trusted identity/timing evidence |
| `request_id` | backend-generated UUID | Authoritative for each HTTP request; server ignores/refuses attempted client injection, returned in `X-RISE-Request-ID` for new routes and response/event body |
| `project_id` | requested opaque project selector | Resolve against current server principal; never trusted membership |
| `session_id` | host-generated UUID | One host in-memory conversation lifetime; bound server-side with principal/project while work exists; new on New Chat/identity/project/endpoint change |
| `run_id` | backend-generated UUID | One logical operation/task, never reusable after terminal/expiry; server-bound to principal, project, session, mode, profile, policy version |
| `turn_id` | backend-generated UUID | One inference step; bound to run and exact turn index |
| `turn_index` | bounded integer | Starts at zero; increments exactly once per accepted continuation; reject gaps/replay |
| `call_id` | backend-generated UUID | One normalized tool proposal slot; never trust provider-generated ID outside adapter mapping |
| `seq` | backend-assigned integer | Starts at zero at first event of a run; contiguous across its SSE turns; no replay/resume |
| `policy_version` | server-issued opaque label | Expected version on operation request; actual server policy checked again |
| `profile_id` | approved server-issued opaque label | Selects evaluated server configuration only; no client endpoint/model/settings override |
| `prompt_version` | backend-owned opaque label | Returned/recorded for new model operations, pinned for run; client cannot set trusted prompt |
| `proposal_id` | backend-generated UUID | Binds proposal result to host snapshot; not a write authorization |

Policy request: required `v`, `attempt_id`, `issued_at`, `project_id`; response adds server `request_id`, effective `project_id`, `auth_kind`, `policy_version`, `profile_id`, `allowed_operations` (unique allowlisted enum array), `allowed_tools` (unique registry names), `limits` (validated effective profile object §11). No bearer, role secret, raw membership list or path. The response is a closed object containing `v`, `request_id`, `project_id`, `auth_kind`, `policy_version`, `profile_id`, `allowed_operations`, `allowed_tools` and `limits`; it does not echo the host attempt timestamp. The backend derives the principal even if it is not returned to the client. A changed policy/profile causes an explicit refresh and cancellation/invalidation, not silent continuation.

Common new-work request fields: `v`, `attempt_id`, `issued_at`, `project_id`, `session_id`, `policy_version`, `profile_id`. Route-specific fields extend this exact base; no `user_id`, `system`, `model`, `endpoint`, `temperature`, `request_id` or client-granted permission. Cancel and native permission/audit requests use the same base with their route fields; no model input required. Readiness GET has no request body; the host supplies `X-RISE-Project-ID` (opaque project selector, never a credential) and the server derives identity and checks current membership and `readiness.read`. T10 can implement and test the internal readiness/admission core independently of T08; exposing an authenticated readiness route requires the applicable T08 policy integration. No pre-policy remote exposure or bypass. In explicitly selected Restricted Local, only the approved synthetic project and restricted permissions apply. Response/event IDs are safe host diagnostics, not displayed as secrets or raw internal metadata in the webview.

### 6.2 Replay, isolation and expiry

Bind every live run to the authenticated (or fixed synthetic) principal, project, session, policy/profile versions, deployment mode and credential validity. Every continuation/result/cancel rechecks current permission and exact binding before admitting work or disclosing data. Unknown/expired/terminal run IDs, wrong project/session, stale policy, incorrect previous turn, duplicated/reordered calls and concurrent continuation races are refused. Claim/advance a turn atomically before provider dispatch; no double execution. Do not reveal whether another principal's run exists. Never auto-replay after transport failure. A new task requires a fresh host attempt and server run.

Proposed bounded start-replay guard: per relevant operation, atomically reserve validated `(server principal, attempt_id)` for the accepted timestamp window. Retain the initial synthetic fixture window (request age ≤60 s, future skew ≤5 s) as test inputs only, not product defaults. T01 defines and obtains agreement on server-controlled finite configurable clock-skew tolerance and related replay-window settings, validated bounds and capacity; no per-request client override. Use the approved effective settings and reserve until the request can no longer be accepted by time policy; a configuration change must not reopen an already reserved replay window. Keep only minimal in-memory nonce metadata, separately from run/observation state; no request payload, no durable record. Reject replay and fail closed at capacity rather than evict an otherwise valid nonce. Use server clock; reject malformed timestamps safely. A valid timestamp excessively ahead of server time produces the distinct safe `clock_skew` refusal (§10), while stale or replayed attempts remain refused. Never bypass replay or identity checks to accommodate clock mismatch. Continuation IDs/sequence are additionally enforced, so repeated turn/result cannot dispatch twice. This small replay cache and proposed timing/capacity require T01/D-03/D-11 review (T01 owns the exact clock-skew/replay settings; T07a owns applicable credential/worker consistency decisions); if team chooses another bounded replay mechanism it must give equivalent refusal guarantees. Multi-worker/replica consistency and restart behavior must be demonstrated or remote multi-user activation remains blocked; process-local fixture results alone are insufficient. Do not claim indefinite replay protection across process restart without a reviewed mechanism.

Purge content-bearing run state, pending calls and observations on terminal, invalidation, cancel or expiry; no durable transcript, database or replay payload storage. Retain only the separately bounded anti-replay metadata for its approved short window. Release admission/resources on every exit. Revocation and policy changes signal active runs and reject new calls/results; host discards late outputs and refuses new local actions after known invalidation. T07a must define and test the D-03 maximum accepted in-flight revocation window, active-run invalidation behavior and worker consistency before affected behavior is implemented/accepted. No claim of instantaneous distributed revocation.

## 7. Conversation input, context and prompt boundary

`ChatInput` is a closed object with `message` (nonempty string), `history` (ordered array of completed `{user: string, assistant: string}` pairs), `context` (array of `ContextItem`). These pairs are text, not trusted roles; no user-supplied `system`, arbitrary assistant tool messages or prior attachments embedded as structured trusted roles. Empty history must support the existing user-facing baseline; frozen old routes stay unchanged. `ContextItem`: `context_id` (UUID), `kind` (`selection`, `whole_file`, `attachment`), `source` (`buffer`, `disk`), `root_ref` (opaque host alias), optional `relative_path` (normalized approved relative path, omitted unless explicitly permitted by data policy), `content` (UTF-8 text); optional `line_start`, `line_end` positive one-based integers together for selection. Exact buffer/disk/dirty semantics require D-07. Source and permitted context must match actual serialized bytes. No absolute host path, URI, hidden context, secret, protected or unauthorized file content. Client never silently broadens scope.

Host constructs visible pre-send summary from the exact selected/serialized payload: message and history counts, included/omitted turns, context kind/source and permitted local display labels (no file contents in summary). Prior file attachments/editor context are not automatically reattached in a later conversation turn. All actual transmissions, including repeated Agent input, must stay within consent/data scope D-05/D-06/D-12. Host keeps only completed user/assistant turns; failed, stopped and denied partials are displayed accurately but excluded from future history. New Chat/logout/identity/project/endpoint change/deactivation clears memory and cancels work; view re-resolution preserves memory, view disposal cancels active work without erasing transcript.

Backend constructs the versioned system prompt from an approved immutable version, effective policy and operation-specific template. Pin `prompt_version` and approved profile for each run. Prompt version, never text, may be diagnostic metadata. The provider receives only server-built roles/messages and permitted tool schemas. User/tool/file/model text stays data; no prompt may grant permissions. Frozen chat prompt behavior is unchanged.

One budget policy applies across context, history, body, prompt overhead, requested output and observations. Host trims oldest complete history pairs first and tells the user; preserve current message and selected context in full. Host uses conservative labeled estimates when exact count unavailable; backend independently counts with provider capability where possible, includes actual system/tool overhead and reserves output tokens. Do not silently truncate or remove context; if exact count reveals excess, return typed `context_limit` before generation, then require a new explicit bounded attempt with updated summary. No unsupported exact token count claim. If a safe estimate cannot guarantee the profile window, refuse. Neither side may expand limits from request data.

Chat request adds `input: ChatInput` to common new-work fields. The backend creates a bound run and one turn, emits the shared stream events in §9, and purges state on terminal. Chat cannot emit executable tool calls or edit proposals. New route cancellation is independent of the legacy non-streaming limitation.

Synthetic new chat request (illustration only; not a legacy payload):

```json
{"v":1,"attempt_id":"50000000-0000-4000-8000-000000000001","issued_at":"2026-12-10T12:00:00Z","project_id":"restricted-local-project","session_id":"20000000-0000-4000-8000-000000000001","policy_version":"fixture-policy-1","profile_id":"local-dev-readonly-v1","input":{"message":"Explain the purpose of this synthetic example.","history":[],"context":[]}}
```

This timestamp is fixed test data; a live request must satisfy the replay window.

## 8. Read-only Agent tool/observation contract

### 8.1 Initial and continuation requests

Agent initial request extends the common base with `kind: "start"`, `turn_index: 0`, `input: ChatInput`, `root_refs` (unique array of opaque aliases for explicitly consented workspace roots). No `run_id` on start. `root_refs` is an untrusted scope claim; host establishes actual roots and local consent, backend binds the declared scope and filters tools. Actual model-enabled tool invocation requires D-11 evaluated profile GO and G-AGENT; deterministic contract/lifecycle fixtures can be separately authorized earlier. T15/T17 restricted-local work must not depend on T07 or manual editing. Actual authenticated RISE work additionally needs full T08/T12, T11b and remote gates.

Continuation extends the common base with `kind: "continue"`, `run_id`, `previous_turn_id`, `turn_index` (next expected), `after_seq` (exact previous turn-end sequence), `input` (same immutable initial input), `root_refs` (same consented alias list), `observations` (exact one per pending call, ordered). Host owns the transcript; it re-sends permitted immutable base input only within this run. Backend stores a bounded canonical input digest and root-scope binding (not the full durable transcript); compare re-sent input and scope, refuse changes. Server retains only the short-lived bounded structured call/result and provider-required turn context needed to continue. No client-supplied trusted previous model/tool messages. Rebuild the provider prompt from the same authorized base and validated observations. Account repeated base input and cumulative observation tokens against context/time limits, not as new conversation turns. Purge on termination. If policy, consent, prompt/profile or root scope changes, terminate and require a new run.

### 8.2 Tool registry (proposed exact neutral names; T13/T28 review)

| Tool name | Closed argument object | Result data when successful |
|---|---|---|
| `list_files` | `root_ref`, optional `directory` (relative directory, default root) | `entries`: array of `{root_ref, relative_path}`; `limited`: boolean |
| `search_filenames` | `root_ref`, `query` (bounded nonempty literal name query) | `entries`: same shape, `limited` |
| `read_file` | `root_ref`, `relative_path` | `root_ref`, `relative_path`, `source` (`disk`/`buffer` per approved policy), `content`; whole approved bounded content only |
| `search_content` | `root_ref`, `query` (bounded nonempty literal text query), optional `directory` | `matches`: array of `{root_ref, relative_path, line, text}`; `limited`: boolean |

No model-defined limit override, glob/regex engine or arbitrary options in initial v1; deterministic configured caps control files/bytes/time/matches. Literal search is a proposed simple choice, not a new requirement. Multiple roots are disambiguated by aliases, never absolute host paths. Reject unknown names, extra args, path traversal, absolute paths/URI/drive/UNC paths, null/control characters, unsafe separators or root alias mismatch. Normalize/resolve using the existing protected host policy, including symlink/race, special/binary/oversize/private-key/protected-name checks; never rely only on string checks. `list_files`/filename search do not read/send file content; search_content uses same protected read checks before scanning. `limited` explicitly marks bounded enumeration/search; no silent file clipping or expansion. No implicit attachment; model-initiated read/result transfer requires the approved consent granularity. Backend validates tool names/arguments and authorization, never opens a developer path or calls a workspace tool. Unknown registry name or denied tool is not exposed as executable. The model sees only the currently allowed registry subset.

`ToolSlot` discriminated union: `{call_id, disposition:"allowed", name, arguments}` or `{call_id, disposition:"rejected", error_code}`. The backend allocates IDs even for rejected proposals, never forwards unknown/raw rejected arguments for execution, and accounts for invalid/repeated calls before issuing a bounded batch. `Observation` union: `{call_id, status:"ok", data:<tool-specific result>}` or `{call_id, status:"denied"|"failed", error_code:<allowlisted safe code>}`. Rejected slots can only receive the matching denied observation; denied/failed observations contain no result content or raw exception. Server verifies exactly the pending batch in order, same binding, current policy, allowed data schema and bounds; no fabricated extra results or replay. It validates protocol, not the truth of filesystem observations; trusted host tests are required for evidence. Model-supplied provider call IDs are adapter-local mapping only. Do not accept textual pseudo-tool commands as executable input. Any repair turn is bounded by the same step/call/invalid limits; no unbounded retry.

Host executes allowed slots sequentially only after valid complete `tool_batch` + `turn_end(awaiting_observations)`, not on partial SSE chunks. Independently validate consent, root, local safety, current effective permission and remaining budget immediately before each read. A known revoked/stale permission or expired grant stops new actions and transfer. D-03/CAP-63 specify refresh/lease and maximum allowed in-flight revocation semantics; do not activate authenticated tools without that decision. Backend rechecks authorization on the continuation and discards invalid results. No parallel tool execution required in v1. Host records actual proposed/running/completed/denied/failed steps and counters, controls Stop across model wait and tool execution, and never derives permission or outcome from tool/model prose.

## 9. Shared streaming and cancellation protocol

SSE new routes use UTF-8 JSON with one closed event envelope `v`, `type`, `request_id`, `project_id`, `session_id`, `run_id`, `turn_id`, `turn_index`, `seq`, plus the type-specific `data`. Each SSE record uses `event: <type>` and `data: <single JSON object>` terminated by a blank line. Event name must equal `type`; no Last-Event-ID resume, implicit replay or executable text. Host parser handles arbitrary network splits, CRLF and split UTF-8 safely, validates frame byte limit and IDs/sequence before dispatch; unknown event/type, extra fields, gaps, duplicated/mismatched IDs or events after terminal fail closed. Heartbeat comment frames, if later necessary, convey no application event and do not reset total deadline or fake progress. Never concatenate unbounded partial text.

| Event | Required `data` fields | Permitted order/meaning |
|---|---|---|
| `turn_start` | `policy_version`, `profile_id`, `prompt_version` | Exactly first event of each accepted stream; binds HTTP request and expected turn; first turn seq=0, later turn continues previous sequence |
| `text_delta` | `text` (nonempty bounded string) | Zero or more after start; render as untrusted text; may be incomplete on failure |
| `tool_batch` | `calls` (nonempty bounded ordered array of ToolSlot) | Agent only; at most one per turn, after any text, before awaiting terminal; stage but do not execute yet |
| `turn_end` | `outcome`, optional `error_code` (required for failed/denied; absent for completed/awaiting/stopped), `usage` | Exactly one logical terminal per observable turn; no subsequent event for that turn |

`outcome` enum: `completed`, `awaiting_observations`, `failed`, `denied`, `stopped`. `usage` object has `prompt_tokens`, `output_tokens`, each `{kind:"measured"|"estimated"|"unavailable", value?: nonnegative integer}` (value required for measured/estimated, absent for unavailable). Tool batch requires `awaiting_observations`; a failed/stopped turn discards staged batch, never executes it. Chat permits only start/delta/end and never awaiting. A valid awaiting terminal ends the HTTP turn, not the logical run. A completed/failed/denied/stopped terminal closes the logical run and purges content-bearing state. No model-generated success label overrides a failure. Model/protocol error after headers uses safe in-band terminal; before headers use JSON error §10. If connection closes unexpectedly, a wire terminal may be impossible: host creates exactly one local Failed/Stopped state with incomplete output label, no accepted tool batch and no fabricated server outcome; server records the observable disconnect/unknown outcome. Always clear busy on logical terminal, not on normal intermediate turn end.

Example SSE event data (synthetic; rendered as one data line in transport):

```json
{"v":1,"type":"turn_start","request_id":"10000000-0000-4000-8000-000000000001","project_id":"restricted-local-project","session_id":"20000000-0000-4000-8000-000000000001","run_id":"30000000-0000-4000-8000-000000000001","turn_id":"40000000-0000-4000-8000-000000000001","turn_index":0,"seq":0,"data":{"policy_version":"fixture-policy-1","profile_id":"local-dev-readonly-v1","prompt_version":"fixture-prompt-1"}}
```

Cancellation: host Stop aborts active HTTP stream and local tool work, invalidates the active attempt, ignores late events and transitions once. If a bound run is known, `POST /v1/team/runs/{run_id}/cancel` with common base and no payload requests server invalidation, including observation-wait state. Server verifies principal/project/session and current access, signals provider cancellation and purges state. For a live bound run return `v`, `request_id`, `run_id`, `status:"cancel_requested"`, `upstream_stop:"yes"|"no"|"unverified"`; if already gone, safe `run_unavailable` error, which host treats as no further cancellable state, not evidence that inference stopped. Repeated/inactive local Stop is harmless. Before run ID receipt, close transport and discard output; backend must observe disconnect where supported. Backend/provider record attempted abort versus actual upstream generation termination separately; mock connection-close evidence cannot establish real inference stop. Enforce connect/idle/total deadlines and absolute run expiry independent of network activity. Expired/revoked runs cannot be resumed. No automatic retry of any possibly dispatched Agent or edit operation.

## 10. Error, readiness and admission contracts

New JSON error response: `v:1`, server `request_id`, `error:{code, message}`. `message` is fixed safe user-facing text for the stable code, not raw request values, stack trace, provider exception, path, prompt, credential or endpoint. Framework validation exceptions must be sanitized rather than returning raw input. Unknown or unexpected error is safe `internal_error`; preserve separate code for each observed failure class. Proposed mapping for new routes only (legacy/C07 exact compatibility must be captured separately):

| HTTP | Codes / interpretation |
|---|---|
| 400 | `invalid_request`, `invalid_schema`, `invalid_limit`, `invalid_tool`, `invalid_observation`, `clock_skew` (valid timestamp ahead of server time beyond the approved tolerance) |
| 401 | `unauthenticated`, `credential_expired`, `credential_revoked` (external responses may deliberately collapse identity-sensitive distinctions to `unauthenticated`; diagnostic classification remains distinct) |
| 403 | `forbidden`, `policy_refused`, `consent_required`, `unsafe_target`, `capability_unavailable` |
| 404 | `run_unavailable` (unknown or inaccessible run; do not leak existence) |
| 409 | `replay_refused`, `stale_policy`, `stale_turn`, `stale_proposal`, `profile_mismatch`, `active_request` |
| 413 | `request_too_large`, `response_too_large`, `observation_too_large` |
| 422 | `context_limit`, `invalid_proposal`, `ambiguous_edit` |
| 429 | `busy`, `budget_exhausted` (distinguish capacity from finite run-limit termination; no automatic retry of a possibly dispatched operation) |
| 500 | `internal_error` |
| 502 | `model_missing`, `provider_bad_response`, `malformed_stream` |
| 503 | `provider_unavailable`, `not_ready`, `invalid_configuration` |
| 504 | `connect_timeout`, `idle_timeout`, `total_timeout` |

Additional host-only safe outcomes (`backend_unavailable`, `cancelled`, `local_protected_read`, `local_apply_failed`, `local_stale_state`) classify observed host events; never claim backend returned them. For unknown provider status/body, normalize via adapter, never forward raw payload. T06 fixes all four Ollama context-overflow paths (stream, probe, token count, non-stream chat), including the older recognized form and HTTP 400 text containing `longer than the context length` even without a token count; unrelated HTTP 400 remains legacy `llm_bad_response` as required by Master Plan §11.2. New neutral mapping can use `context_limit`/`provider_bad_response` only for new route subset; test legacy contracts separately. In SSE, safe code is carried by `turn_end` and HTTP status no longer changes after headers. Refusal before dispatch means zero provider invocation; failure after dispatch must not be reported as a successful retry.

For the proposed `clock_skew` code, use fixed safe user-facing text such as: "Your computer clock appears to be out of sync. Check your clock and try again." Do not echo timestamps, credentials or internal configuration; retain the no-automatic-replay rule. This code name and HTTP mapping are proposed T01 interface details, for new routes only.

Example new JSON refusal:

```json
{"v":1,"request_id":"10000000-0000-4000-8000-000000000002","error":{"code":"stale_policy","message":"The project policy has changed. Start a new request."}}
```

Readiness response (new route): `v`, `request_id`, `state` (`ready`, `provider_unavailable`, `model_missing`, `invalid_configuration`, `capability_unavailable`), `admission` (`available`, `busy`), optional approved `profile_id`. `GET /health` remains minimal liveness. A live backend can be not ready; busy is not model absence. No internal URL, credential or raw error. Readiness checks are bounded and non-mutating, do not download models. T10 defines safe result caching/probe bounds only if justified; no readiness claim from liveness alone.

Admission uses validated finite global active-provider and per-principal/request/session caps, one active task per host view, atomic reservation and release on every exit. Separate live run-state capacity from active inference slots; waiting for observations does not hold a GPU generation slot. Bound both; fail fast with `busy` until D-15-approved queue. No durable source queue. Seven concurrent submissions is a provisional measurement target, not a promise of seven simultaneous generations. D-15/T23/T26 must establish actual limits and fairness/cancel/overload behavior with GX10 evidence.

## 11. Shared finite limits and evaluation profiles (T01/T14, D-11)

These are **proposed engineering test guardrails and fixture starting points**, not approved product limits, capacity promises or activation authority. Existing effective safeguards and frozen route caps remain unchanged. Actual values must be compared with the pinned implementation, D-05/D-07/D-12 consent, approved model window and evaluated D-11 profile. Use the lowest applicable bound; a higher fixture ceiling never widens the protected read/write policy. All values are finite positive integers unless an explicit disabled state is defined. Clients consume server-selected effective profile; no per-request limit override. Reject unknown, invalid, inconsistent or above-ceiling profile; do not silently clamp unsafe config. Store one authoritative profile definition, generate/verify matching Python/TypeScript fixtures; no independent contradictory limits tables.

| Limit field | Fixture A (short conservative) | Fixture B (long evaluation candidate) | Proposed v1 engineering ceiling |
|---|---:|---:|---:|
| `max_model_steps` | 5 | 20 | 32 |
| `max_tool_calls` | 4 | 20 | 32 |
| `max_invalid_calls` | 2 | 4 | 8 |
| `identical_call_stop_count` | 3 | 3 | 3 |
| `max_observation_records` (call/result pairs) | 4 | 20 | 32 |
| `max_observation_bytes` (cumulative structured turn state) | 98304 | 98304 | 262144 |
| `max_run_wall_ms` | 120000 | 480000 | 600000 |
| `max_run_state_age_ms` | 300000 | 600000 | 600000 |
| `connect_timeout_ms` | 5000 | 5000 | 15000 |
| `idle_timeout_ms` | 30000 | 120000 | 120000 |
| `max_turn_wall_ms` | 120000 | 120000 | 120000 |
| `max_request_bytes` | 262144 | 262144 | 524288 |
| `max_message_bytes` | 16384 | 16384 | 32768 |
| `max_history_pairs` | 16 | 32 | 64 |
| `max_history_bytes` | 65536 | 65536 | 131072 |
| `max_context_items` | 8 | 8 | 16 |
| `max_context_item_bytes` | 65536 | 65536 | 65536 |
| `max_context_bytes` | 98304 | 98304 | 196608 |
| `max_root_refs` | 4 | 4 | 8 |
| `max_relative_path_bytes` | 1024 | 1024 | 2048 |
| `max_query_bytes` | 256 | 256 | 1024 |
| `max_search_files` | 50 | 50 | 100 |
| `max_search_scan_bytes` | 1048576 | 1048576 | 4194304 |
| `max_search_matches` | 50 | 50 | 100 |
| `max_tool_wall_ms` | 5000 | 10000 | 15000 |
| `max_event_bytes` | 98304 | 98304 | 262144 |
| `max_response_bytes` | 131072 | 131072 | 262144 |
| `max_edit_count` (single proposal; no repeated edit loop) | 8 | 8 | 16 |
| `max_edit_bytes` (sum original/replacement UTF-8) | 65536 | 65536 | 131072 |
| `max_candidate_bytes` | 65536 | 65536 | 65536 |
| `max_context_tokens` (fixture only, never exceeds actual supported window) | 8192 | 8192 | 32768 |
| `max_output_tokens` | 2048 | 2048 | 8192 |

Fixture A preserves the former 5/4/2 and 4 records/96 KiB/300-second state inputs where compatible. Fixture B explores Philip's 20-step/three-identical-call and finite long-task timing direction. Other numeric values in this table are newly proposed conservative test inputs/guardrails, not findings from Philip's runs. The 8192/2048 token pair is a development fixture, not a RISE model claim. Do not use six consecutive edits from research to authorize repeated or automatic product editing. Exact profile selected by D-11 only after T14 evidence and approval. T14a predeclares task variants, ground truth, repeat counts, rubric, settings/seeds, thresholds and D-10 fallback before scored runs; T14b records actual outcomes, counts, token/latency/limit use and scoped GO/LIMITED GO/NO-GO. Never change thresholds after observing scored results. Fixture B need not be adopted.

Accounting and validation:

- A step is one admitted model generation attempt; reserve before dispatch, count errors/cancelled attempts too. Stop when next action would exceed the configured step cap. Each proposed slot consumes one tool call, including invalid/denied; never execute above remaining budget. Invalid schema/name/forbidden proposal increments invalid count; after the configured maximum has been consumed, stop instead of additional model repair. Stop before executing the third identical consecutive normalized call (or lower approved threshold); compare canonical tool+args, not provider ID. Neither counter resets within a run. Rejected slots must fit call/record bounds; oversized batches terminate rather than partially executing.
- Observation records count each call/result slot exactly once including rejected slots; bytes count canonical serialized retained structured state including pending calls, results and necessary provider turn fragments; bound before storage and provider dispatch. Canonicalization rules require shared fixtures (UTF-8, stable keys, no duplicate keys or non-finite numbers). No path/content hash logged. If current model context would exceed effective window with observations, fail closed, do not silently drop observations or expand scope.
- Validate `max_invalid_calls ≤ max_tool_calls`, `max_tool_calls ≤ max_observation_records`, `max_turn_wall_ms ≤ max_run_wall_ms ≤ max_run_state_age_ms`, `idle_timeout_ms ≤ max_turn_wall_ms`, `connect_timeout_ms ≤ max_turn_wall_ms`, `max_context_item_bytes ≤ max_context_bytes < max_request_bytes`, `max_message_bytes` and `max_history_bytes` each ≤ request bound, `max_event_bytes ≤ max_response_bytes`; output tokens strictly less than context window with enough room for prompt/current input. Aggregate serialized body and actual wire overhead still checked independently. Tool time must fit remaining run time; count UTF-8 and enforce actual candidate size independently of edit size.
- Request body cap applies before parse and response/event cap during stream; response cap is cumulative per turn including framing; observation state and run deadlines are cumulative across turns. Reserve enough space/time for a safe terminal event where transport permits; if terminal cannot be sent, host records incomplete failure. Search only reads within approved scope and byte/file/time caps; capped listing/search is labeled limited. Oversized file read/proposal refuses, never silently truncates code. Cancellation releases resources, and absolute state expiry covers idle observation waiting. Clocks for local durations are monotonic.
- Deployment capacity settings (`max_live_runs`, `max_active_provider_requests`, `max_active_per_principal`, `max_replay_entries`, authentication/permission lease bounds, event storage/rotation caps) require finite reviewed values separate from the per-run profile. Proposed isolated deterministic fixture: 8 live runs, 2 active provider requests, 1 active task per principal, 128 replay entries; these are synthetic test values only. Real admission and credential/replay/audit persistence settings require D-03/D-13/D-15/GX10 decisions, not this draft. No non-loopback or persistent mode without applicable approvals.

## 12. Provider-neutral internal interface (T06/T11b/T15a)

This is a logical typed interface; reconcile actual Python module/signatures at pinned source before changes. Add methods only when their owning milestone needs them. Factory is server-configured, approved endpoint/model/profile only; capability checks fail closed. No client-supplied URLs or automatic downloads/alternate runtime. Provider never opens a workspace path or executes a tool.

| Operation | Input | Normalized result |
|---|---|---|
| `generate` | server-built messages, approved profile, finite budget, cancel handle | text, finish reason, safe usage, typed failure |
| `stream` | same | text deltas, completion/usage, typed failure; existing adapter/C07 interfaces preserved |
| `count_tokens` | server-built candidate messages/tool schema, profile | measured/estimated/unavailable count, documented overhead/window; no invented exact count |
| `ready` | approved configuration, bounded deadline | ready/provider unavailable/model missing/config invalid; no download or raw endpoint exposure |
| `structured_turn` | server-built messages, filtered tool schemas, validated structured observations, profile, budgets and cancel handle | normalized text and/or bounded structured call candidates, finish reason, usage; no execution |
| cancellation outcome | request-bound cancel handle | attempted, transport closed, actual upstream stop yes/no/unverified and observation method when known |

`ModelProfile` internal trusted configuration includes approved model identity/tag/digest, runtime/adapter version, endpoint policy, context window, generation settings, capability flags (`chat`, `stream`, `token_count`, `structured_tools`, `structured_edits`), evaluated prompt/profile revision, limits and evidence tier. Advertise only supported/evaluated capabilities; a provider's claim alone is not activation evidence. Unknown required capability means refusal, not model fallback. Provider-specific IDs/roles/errors stay inside adapter. T06 supports deterministic FakeProvider substitution for tests without vendor branching in domain logic; T14 local real evaluation and T11b/T23 actual RISE evidence are separate. Alternative runtime only after D-01/D-21 approval and demonstrated need. Normalize the four Ollama overflow paths via a common helper; exact legacy mapping frozen. Preserve monotonic timing boundaries and safe usage classification.

## 13. Manual single-file edit contract (T19–T22)

`POST /v1/team/edit/propose`: common new-work fields plus `instruction` (bounded nonempty text), `target` closed object `{target_ref, base_sha256, document_version, source, content, encoding, line_ending}` and optional `authorized_range` `{start_line,end_line}` positive inclusive one-based lines. `target_ref` is a fresh opaque host UUID for the user-selected existing permitted file, not its path/URI; `base_sha256` lowercase 64 hex digest of exact UTF-8 snapshot bytes under reviewed encoding/line-ending convention; `document_version` bounded nonnegative integer; `source` buffer/disk per D-07; `encoding` proposed `utf-8` only; `line_ending` `lf`/`crlf` (mixed/unknown rejected unless separately approved). Backend checks actual permission `edit.propose`, schema, bytes, digest consistency and model capability; no backend file open. Host has already checked local path, consent, dirty/secret policy and selection. D-07/D-08/D-10/D-12 determine scope and fallback. No model target path, new-file or multi-file request; no Agent tool for edits in first release.

Response closed object: `v`, `request_id`, `project_id`, `session_id`, `run_id`, `policy_version`, `profile_id`, `prompt_version`, `proposal_id`, `target_ref`, `base_sha256`, `document_version`, `edits` array of `{original, replacement}` (nonempty original, replacement may be empty; exact UTF-8 text; no model-controlled path). Backend allocates IDs, echoes verified binding and validates output schema/size. Model's own output is only structured edits or an explain-only result; backend never accepts a path or approval field from model. If explain-only fallback is approved under D-10, return a distinct closed response `kind:"explanation"` with the same correlation/profile fields and bounded `text`, no proposal ID/edits; proposal response includes `kind:"proposal"`. Malformed or unsupported output otherwise gives typed `invalid_proposal`; explanation is not an applied change. Proposal generation can be implemented independently of the Agent loop and T12 history. No write on generation/validation/preview.

Host verifies binding and exact snapshot, nonempty original matches exactly once, nonoverlap, authorized range, encoding, line endings, count/bytes and complete candidate; compute candidate SHA-256 and preserve actual base/candidate bytes. Refuse ambiguous/no-match/overlap/oversize/unsafe inputs; no whole-file overwrite fallback. Native VS Code read-only diff shows entire change from base/candidate; Reject/close causes no write. Host-native approval binds `proposal_id`, actual target URI (never server path), base SHA-256, document version and candidate SHA-256. Store only bounded ephemeral host proposal state; invalidate on reload, New Chat, identity/project/endpoint change, stale/changed/dirty state or policy invalidation. Actual Apply remains unavailable until T21 refusing-stub evidence and written G-WRITE, followed by T22; D-09 buffer-only/user save is proposed, not final authorization.

Proposed fresh permission request `POST /v1/team/edit/permission`: common base plus `proposal_id`, `target_ref`, `action` (`edit.apply`/`edit.undo`), `base_sha256`, `candidate_sha256`, `document_version`. Server authorizes current real principal/project/action and returns only `v`, `request_id`, `decision_id` (server UUID), `policy_version`, `proposal_id`, `target_ref`, `action`, `valid_for_ms` (short approved finite validity). No native-approval assertion from server. Backend validates field shape and policy; it cannot attest that local URI or buffer is genuine. Host binds returned decision to exact local snapshot and native approval, uses only once within approved lifetime and fails closed on expiry/revocation/unknown policy. No functional write or permissive stub before G-WRITE. D-03/D-08/D-09 and T21 must review in-flight permission revocation window, native approval timing and exact binding; no unchecked cached grant. No durable proposal content on server after response. Proposed separate bounded ephemeral proposal-binding registry (requires T01/T19/T21 review): retain only principal/project/session/policy/profile binding, proposal ID, target reference, base digest and document version, plus expiration and permitted lifecycle transitions. A digest is sensitive internal metadata, never a log field. The permission check must match the server-issued proposal binding, reject forged/foreign/stale IDs, and bind the decision to the exact candidate digest and action supplied by the host. A short-lived decision record enables one-use authorization/report correlation; the host remains responsible for actual one-use enforcement and native approval. Reject conflicting or replayed reports. Purge these records on rejection, invalidation, approved terminal lifecycle or expiry; keep no source, diff, path, transcript or durable proposal registry. D-03/D-08/D-09/D-11 and D-13 review the validity, capacity, state and audit boundaries. If the team prefers an equivalent authenticated binding mechanism, review it explicitly; a freely supplied proposal ID is not sufficient. No new durable state or service is required. Reject/close does not require mutation permission.

Immediately before applying, independently revalidate actual local policy, realpath/race protection, document state, version, base/candidate hashes and approval, permission freshness. One approved existing-file `WorkspaceEdit` only under T22. Verify resulting buffer equals candidate and undo restores base, refuse stale undo that would overwrite unrelated user work. No direct disk write/save unless explicitly decided, no shell/test tools. Outcome lifecycle (`completed`,`failed`,`stopped`,`denied`) separate from change evidence labels Proposed, Applied, Checked, Tests Passed, Tests Failed, Not Tested. Tests Passed/Failed require trusted actual independent test evidence for relevant snapshot; no tests executed by product. Report Not Tested when not evidenced. Model text cannot set any execution state. Audit/diagnostic events reflect observed host outcome, never grant permission or prove independent attestation.

## 14. Shared diagnostics and audit contract (T03a/b; minimum for T07a/b)

One versioned allowlisted structured event format across extension host, HTTP client, backend, adapter and the authorized local operator CLI where applicable. JSONL persistence design only; actual persistence remains off pending recorded D-13 decision and approvals. Content logging is separately off by default; Khaled confirms need/permitted readers with applicable data-policy authority. Never log tokens/credentials/secrets in any mode. No paths, prompts, code, transcripts, attachments, diffs, query text, raw provider errors/addresses or raw environment variables in default metadata. Do not use generic object dumps, exception repr, headers or access logs that bypass allowlisting. Safe version/model tags/digests only from approved configuration. Optional content mode requires explicit permitted classes, retention/deletion/access and separate sentinel tests; not enabled by this contract. No automatic upload/external monitoring.

### 14.1 Closed event envelope

Required `schema_version` integer 1, `timestamp_utc` RFC3339 UTC, `component` (`extension_host`, `http_client`, `backend`, `provider_adapter`, proposed `operator_cli` for administrative events only), `operation` (approved operation/category enum), `event` (allowlisted fixed name), `severity` (`debug`,`info`,`warning`,`error`), `stage` (`start`,`progress`,`terminal`), `outcome` (`started`,`observed`,`completed`,`failed`,`stopped`,`denied`,`unknown`), `auth_kind` (`authenticated`,`restricted_local`,`unauthenticated`,`unknown`). Optional fields only where observed/authorized: `request_id`, `attempt_id`, `session_id`, `run_id`, `turn_id`, `call_id`, `proposal_id`, `decision_id`, `seq`, `principal_id` (server-derived on authenticated backend events; host must not invent identity), safe `profile_id`, `model_tag`, `model_digest`, `prompt_version`, `policy_version`, `error_code`, `duration_ms` (bounded nonnegative local monotonic measurement), `metrics` closed map below. Correlation IDs are bounded opaque IDs, not user data or paths. No raw target/file hash or credential reference. Client links local attempt to backend request ID after receipt; pre-response failures retain only local attempt. Adapter uses authoritative backend ID; do not claim remote service tracing if ID cannot propagate. `timestamp_utc` is event time, not cross-machine elapsed duration.

`metrics` optional allowlisted measurement keys: `ttft_ms`, `precheck_ms`, `provider_roundtrip_ms`, `inference_ms`, `queue_wait_ms`, `prompt_tokens`, `output_tokens`, `tokens_per_second`, `model_steps`, `tool_calls`, `invalid_calls`, `observation_bytes`, `dropped_events`. Each value is `{kind:"measured"|"estimated"|"unavailable", value?:number}` with finite bounded nonnegative value and documented units; unavailable omits value. TTFT boundary must be specified by event/component (adapter first token vs host first visible token); whole response TTFT unavailable. Only measured inference duration if instrumentation supports it; otherwise roundtrip/unknown, no invented GPU timing. Cancellation `upstream_stop` optional enum `yes|no|unverified` and `stop_observation` fixed safe method enum (`connection_close`, `runtime_confirmed`, `not_observed`) only for cancel-observation event. Connection close cannot by itself yield upstream_stop yes.

### 14.2 Event vocabulary and required coverage

| Requirement | Proposed fixed event names (extend only by reviewed contract revision) | Acceptance owner |
|---|---|---|
| L-01 | `request_start`, `stage_transition`, `request_terminal` | T03a/b + feature cards/T24 |
| L-02 | `boundary_observed`, `boundary_failed` | T03a/b/T24 |
| L-03 | `model_precheck`, `model_first_token`, `model_terminal`, `model_usage` | T03a/b/T06/T14b/T23 |
| L-04 | `stream_start`, `stream_terminal`, `cancel_requested`, `downstream_closed`, `upstream_cancel_attempt`, `upstream_stop_observed` | T03a/b/T15/T17/T23 |
| L-05 | `proposal_created`, `proposal_rejected`, `proposal_validated`, `diff_previewed`, `native_approval`, `native_rejection`, `apply_terminal`, `undo_terminal`, `edit_refused` | T19–T22/T24 |
| L-06 | `validation_refused`, `operation_failed`, `policy_refused` | T03a/b + applicable cards/T24 |
| L-07 | `startup_state`, `shutdown_state`, `exception_classified`, `diagnostic_sink_failure` | T03a/b/T10/T26 |
| L-08 | `correlation_bound`, `request_terminal` | T03a/b/T07/T12/T15/T24 |
| L-09 | `environment_state`, `readiness_observed`, `compatibility_refused`, `connection_failed` | T03a/b/T10/T11b/T26 |

Auth/policy additions to same vocabulary: `authentication_accepted`, `authentication_refused`, `credential_issued`, `credential_rotated`, `credential_revoked`, `active_run_invalidated`, `authorization_checked`. Safe outcome/classification only; no token, username from client, verifier, admin secret or raw policy payload. The CLI records issuance, rotation and revocation outcomes using the applicable existing `auth.issue`, `auth.rotate`, `auth.revoke` operations and credential event names; no raw credential, command arguments, registry contents or one-time secret output in diagnostic or audit sinks. Failed administrative operations use safe failure classifications. Do not invent an authenticated product principal for a local operator; operator/target audit identifiers, if required, must be derived from trusted sources and explicitly approved under D-13 before extending the closed schema. T07a tests administrative audit evidence with synthetic credentials; persistence remains gated. `operation` enum uses §4.3 plus fixed technical categories `auth.issue`, `auth.rotate`, `auth.revoke`, `auth.validate`, `transport`, `provider.generate`, `provider.stream`, `provider.count`, `provider.ready`, `startup`, `shutdown`, `diagnostics`, `legacy.chat`, `legacy.stream`. Each request lifecycle produces exactly one logical terminal event per observing component where possible; distinguish interrupted/unknown upstream result, process crash or unflushed output from success. Diagnostic failure must not alter authorization, cancellation or request outcome; bounded event/sink capacity, approved safe drop counters and failure behavior. D-13 chooses exact rotation/retention/access/deletion and sink caps; no persistence before approval.

Synthetic metadata example:

```json
{"schema_version":1,"timestamp_utc":"2026-12-10T12:00:00Z","component":"backend","operation":"auth.validate","event":"authentication_refused","severity":"warning","stage":"terminal","outcome":"denied","auth_kind":"unauthenticated","request_id":"10000000-0000-4000-8000-000000000003","error_code":"unauthenticated","duration_ms":1}
```

### 14.3 Audit distinction

Operational diagnostics and access-controlled audit have distinct purposes. CAP-52 requires an authorized administrator to determine which authenticated principal approved what opaque operation and when without reading code. Server records actual permission decision and server-derived principal. `POST /v1/team/edit/audit` proposed common base plus `proposal_id`, optional `decision_id` (required for apply/undo report), `event` fixed L-05 subset, `outcome` fixed enum, optional safe `error_code`. No path, URI, file hash, source text, diff or client user ID. Recheck current principal/project/operation; correlate decision metadata within approved bounded lifetime, refuse mismatch/replay, and identify native reports as **host-reported** rather than independent server proof of user action/buffer state. T21/T22 verify actual native approval/application via trusted local test evidence. Audit event cannot grant permission or convert an unexecuted test into success. No durable audit/JSONL until applicable D-13 decision; full audit acceptance remains blocked without required approved storage/access evidence. For revoked host reports, deny and record safe server refusal; do not accept data merely to complete audit.

## 15. Contract fixtures and security verification (T01 readiness, not executed)

The team must pin machine-readable fixtures/schema checks and compare both language implementations at accepted source snapshot. This draft includes field-level specifications and illustrative JSON, not an executed JSON Schema/OpenAPI implementation. T01 should implement only approved synthetic contract fixtures/schema checks, not product routes. Use existing Python/TypeScript test infrastructure rather than adding a framework without measured need. Fixtures must cover:

| Fixture group | Positive / negative evidence | Cards |
|---|---|---|
| F01 frozen compatibility | Exact current legacy/C07 JSON, statuses, SSE event names/order/terminal/errors, existing limits, successful authorized clients; no auth bypass in authenticated mode | T01/T06/T07/T24/T25 |
| F02 strict schemas | Required/optional fields, unknown/duplicate keys, malformed UUIDs, UTF-8 splits, oversize/depth/type, invalid finite profiles; no trusted client system/identity/endpoint | T01/T04/T06/T12/T15 |
| F03 identity/policy | Restricted explicit fixed identity, missing/forged/expired/revoked tokens, no fallback, wrong membership/operation, no admin HTTP route/default key, SecretStorage and verifier hygiene, authorized CLI issue/rotate/revoke, unauthorized access refusal, atomic concurrent registry read/update and failure recovery, one-time secret display and approved delivery procedure, secret-free administrative audit, measured revocation/active-run behavior and applicable multi-worker consistency | T07a/b/T08/T09/T23 |
| F04 replay and correlation | Same attempt duplicate, old timestamp, configurable clock-skew boundaries (within, at and beyond approved tolerance), distinct safe `clock_skew` refusal, invalid settings and replay reservation across accepted windows/configuration changes, concurrent continuation, wrong principal/project/session/run/turn/call/sequence, stale policy/profile, revoked run, restart/multi-worker limitations; independent requests never cross-correlate | T01/T03/T08/T12/T15/T23 |
| F05 safe conversation | Exact serialized summary, history pair trimming, prompt/tool overhead and current input preservation, no implicit prior attachments, dirty/buffer/disk labels, too-large typed refusal | T04/T05/T06/T12 |
| F06 tool protocol and lifecycle | Valid batch/result and invalid name/extra arg/path/unknown root, denied results, mismatched order, forged result, repeated call, cap exhaustion, timeout/Stop/late events, no server tool execution, no unauthorized read | T13/T15/T16/T17/T28 |
| F07 provider safety | Fake-provider substitution, missing/wrong model, unavailable capability, four Ollama overflow paths including no-count variant and unrelated HTTP 400 control, no fallback/download | T06/T11b/T14/T15/T24 |
| F08 stream and cancel | Arbitrary byte boundaries, Unicode, duplicate/late/malformed events, missing terminal, error after headers, midstream Stop, waiting-state cancel, release of active slots, verified vs unknown upstream stop | T03/T10/T12/T15/T17/T23/T25 |
| F09 edits | Exact unique original/overlap/range/encoding/byte tests, stale/dirty/race/protected targets, spoofed UI, refusing stub, approval binding, native Apply/Undo only after gate, unrelated state unchanged | T19/T20/T21/T22/T24 |
| F10 diagnostics | Unique synthetic sentinels in prompt/context/history/output/path/query/fake credentials; all relevant sinks across success/failure/timeout/cancel/exception/sink failure/cap exhaustion; L-01–L-09 and diagnostic-only localization | T03/T07/T10/T15/T19–T24 |
| F11 transport/admission | Loopback binding, TLS/CA/host allowlist, redirect/downgrade/proxy refusal both hops, readiness vs liveness, busy cap release, approved profile mismatch, no unbounded state | T09/T10/T11b/T23/T26 |
| F12 evidence and release | Actual profile tests with predeclared thresholds, actual RISE identity/isolation/capacity, exact GUI criteria G01–G11, rollback, CI failure block, scoped GO/LIMITED GO/NO-GO; no mock substitution | T14/T23/T24/T25/T26/T27 |

Test tiers: deterministic fixtures/FakeProvider first; approved installed real local model for local capability/cutoff/cancel; actual approved RISE target for required compatibility, isolation and capacity. T14 uses reviewed research fixtures K1–K10/L1–L10 adapted to permitted read-only and manual-proposal scope, not research-only tools. Local model success is not RISE acceptance. An actual-target tool NO-GO blocks T23 and unchanged first release; select approved capable target, perform bounded authorized remediation/re-evaluation or explicitly review product scope change. No silent Agent removal. All applicable SI-01–10, additional project isolation, QG-01–08, L-01–09, G-REMOTE/G-WRITE/G-AGENT/G-MULTIUSER and deferred G-PERSIST remain binding.

## 16. Card integration and decision readiness

| Contract surface | Owning cards and integration rules |
|---|---|
| Frozen compatibility, versioning, envelope, initial limits, security and fixtures | T01; record agreed D-03 direction; agree finite configurable clock-skew/replay settings and safe error mapping; accepted minimum shared contract before T03/T07; no product implementation in T01 |
| Authentication / safe diagnostics | T03a/b and T07a/b can develop in parallel after common contract and applicable authorization; T07a resolves remaining D-03 decisions before affected behavior and implements the authorized local operator CLI, registry safeguards and secret-free audit; T07 integration waits for T03 hooks/evidence; T05 routing merges before conflicting extension changes |
| Mode and operation policy | T08a after T01/T03/T10 and D-22; T08b after T08a and T07; no real auth fallback |
| Transport and provider | T06, T09, T10, T11a/b; D-01/02/04/05/16/21 as applicable; independent approval both hops |
| Conversation/context | T04/T05/T12a/b; one parser/budget policy; T12a restricted before full authenticated integration |
| Agent | T13/T14a/b/T15a/b/T16/T17/T18/T28; final D-11 profile before model-enabled integration, G-AGENT before activation; no dependency on manual edit or T07 for restricted-local work |
| Proposal/manual write | T19/T20/T21/T22; full T08 and evaluated D-10; refusing stub and G-WRITE before actual Apply implementation |
| Actual target and release | T23/T24/T25/T26/T27; real target evidence, applicable gates and CI; actual GUI criteria obtained from approved source |
| Later features | T29/T30 / proposed CAP-64/65 remain separate; no first-release endpoint or permission; approved later contract revision only |

Decision readiness: D-03 direction agreed (opaque registry with SHA-256 verifiers and authorized local CLI; no admin HTTP route/default key); remaining D-03 implementation decisions belong to T07a (§4.2). T01 owns the exact finite configurable clock-skew and related replay settings (§6.2). D-01, D-02, D-04, D-05, D-06, D-07, D-08, D-09, D-10, D-11, D-12, D-13, D-15, D-16, D-17, D-18, D-21, D-22, D-23, D-24 and CAP-63 remain open or conditional to the extent recorded in the Master Plan. D-19 MIT is the selected planned license; verify contribution terms, repository preparation and reuse. D-14 persistence and D-20 model picker deferred. No final numerical D-11, token lifetimes/revocation bounds, clock-skew settings, worker topology, model selection, TLS topology, content logging, queue, platform matrix or external AI data policy inferred. Open decisions block only consuming work. D-22 written team authorization precedes affected authentication/policy implementation; no permanent card assignment or exclusive approver. D-24 precedes affected external AI disclosure. D-18 governs runner/migration; no GitHub-specific automation added. Keep current Harness controls until replacement accepted.

## 17. T01 review checklist and unresolved items

Before the team treats this as the accepted contract:

- [ ] Obtain exact tracked repository snapshot, old contract files, existing route/method/request/response/error/SSE schemas, current bounds, provider signatures, current Harness and GUI criteria. Add or reference authoritative frozen fixtures; verify existing contracts without reconstructing them from this draft.
- [ ] Review proposed new route names, closed schemas, error mapping, operation/tool vocabulary, server ID ownership, replay-cache design, bounded state/purge, parser and cancellation semantics. Confirm T08/T12 phase and T19 independent dependency boundaries.
- [ ] Review minimum Logging/Authentication interface jointly; confirm credential lifecycle, safe correlation, allowlisted event fields, failure/cancellation, legacy auth enforcement, no raw secret/content and reuse terms. Accept exact revision before T03a/b or T07a/b implementation.
- [ ] Review limits table and strict cross-field validation against current safeguards; approve fixture settings/engineering ceilings only for bounded experiments. Record local installed reference model/runtime/config without download; reserve final D-11 for measured T14 decision.
- [ ] Record the agreed D-03 opaque-registry/local-CLI direction and registry/delivery/audit safeguards; assign remaining D-03 decisions to T07a before affected implementation. Agree exact finite configurable clock-skew and replay settings, safe error mapping and approved replay/restart guarantees in T01; resolve or explicitly gate CAP-63 membership/role/consent authority, D-13 audit/persistence and D-08/D-09 edit grant/save semantics. No affected activation without required decisions.
- [ ] Produce machine-checkable closed schema/fixture validation (positive and negative) across Python/TypeScript, exact frozen comparison, safe evidence and independent non-author review. Threat model covers assets, identities, filesystem boundary, model/tool injection, replay/revocation, TLS, logging/audit, native approval, resource exhaustion and remaining risks.
- [ ] Reconcile Master Plan/Card references, contract path and approved changes, pin exact accepted baseline in separately authorized commit. Update Harness next; preserve current effective authorization and scope boundaries. Final human team acceptance and applicable authority decisions are distinct from independent review or passing tests.

**Current evidence:** revised planning documents inspected and hashed; targeted team-feedback revision prepared from the complete prior contract. No product implementation, source snapshot compatibility check, contract schema execution, GUI test, real model/RISE test, remote deployment, approval gate or independent review is claimed complete. Until team/independent review and T01 prerequisite evidence, the document is a review candidate only.
