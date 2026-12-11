# RISE Local AI Coding Assistant — 03 Conversation & Memory

**Document ID:** RISE-DOMAIN-03  
**Revision:** 1.0 — rebuilt technical design, 2026-12-10  
**Status:** Proposed for team review; not implementation authorization or executed evidence.  
**Repository destination:** `docs/development-plan/03_CONVERSATION_MEMORY.md`

## 1. Purpose and authority

Provide useful multi-turn coding assistance through bounded, host-owned, in-memory conversations. Preserve the current chat behavior, make the actual history and workspace context shared with the model understandable, and prevent stale or unauthorized content from crossing session, account, project or endpoint boundaries.

This document specifies domain responsibilities and behavior. It is not a separate roadmap, API contract, authorization mechanism or task register. Extend the existing TypeScript extension and FastAPI backend rather than rebuilding the application.

| Authority | Revision | Responsibility |
|---|---|---|
| `RISE_MASTER_PLAN_v4.md` | v4 | Product scope, architecture, capabilities, decisions and gates |
| `RISE_DEVELOPMENT_CARDS_v3.md` | v3 | Executable scope, dependencies, tests and acceptance |
| `RISE_TEAM_API_V1_v3.md` | v3 | Proposed shared session, history, prompt, streaming and limit contracts; acceptance through T01 |

Master Plan §§4, 6, 7.2, 8 and 12; Cards T05, T12a and T12b; and Team API §§3–7, 9–12 and 14 are the principal design inputs. The frozen legacy and C07 chat contracts remain unchanged. `../VERIFICATION.md` and the preserved C07 records supply historical evidence and exact GUI criteria. Existing effective safeguards and Harness restrictions remain until an accepted replacement exists. Use document revisions and card IDs rather than deleted per-card paths; reconcile canonical document placement during baseline adoption. Conflicts block affected work until reviewed.

## 2. Scope and reported baseline

| Area | Reported existing behavior | Target first-release behavior |
|---|---|---|
| Chat and request lifecycle | Existing chat, streaming and Stop within accepted C07 scope | Preserve behavior; correlate each operation to the correct active host session |
| Session and transcript | Host-owned transcript and New Chat not implemented | Host-owned memory-only session, visible transcript and explicit New Chat |
| History | Existing chat lacks multi-turn history | Ordered completed user/assistant pairs, bounded and transparent |
| Context | Explicit editor context and file attachments; source/consent gaps remain | Deliberate current context only; no automatic reuse of prior attachments |
| Prompt and budgeting | Existing provider adapter and partial context controls | Backend-owned versioned prompt, consistent byte/token limits and deterministic history trimming |
| Identity | Loopback prototype without product authentication/project policy | Restricted Local first; authenticated isolation after applicable policy work |
| Persistence | No approved durable conversation feature | No transcript persistence in the first release |

Sampled inspection of the [webview](../../vscode-extension/src/webview.ts), [stream client](../../vscode-extension/src/stream.ts) and [backend request schema](../../backend/app/schemas.py) confirmed that the webview displays the transcript. Each chat request carries the current message and may include editor context and one attachment. The request has no conversation-history field. Verify runtime behavior at the pinned implementation snapshot. C07 streaming closure does not establish all GUI scenarios, legacy non-streaming disconnect cancellation, physical GPU termination or actual RISE compatibility.

**Exclusions:** durable history (CAP-27 deferred), semantic or long-term memory (CAP-28 excluded), RAG, embeddings, vector stores, cross-project recall, autonomous background summarization, a conversation database and additional Agent orchestration in this domain. Multiple named conversation threads are not introduced by this design. Agent observations and editing have separate bounded contracts; ordinary chat does not execute tools or edits.

## 3. Conversation architecture and ownership

```mermaid
flowchart LR
    U[Developer] --> W[VS Code webview]
    W -->|Validated intent| H[Extension host]
    H --> S[In-memory session and transcript]
    S --> B[History selection and bounded payload]
    H --> C[Protected current context]
    C --> B
    B -->|Versioned chat request| A[FastAPI]
    A --> P[Identity and project policy]
    P --> V[Validate input and effective budget]
    V --> M[Backend-owned versioned prompt]
    M --> L[Provider-neutral inference]
    L -->|Validated stream events| H
    H -->|Presentation state| W
```

| Component | Responsibility |
|---|---|
| Webview | Present transcript, current request status, history/context summary and New Chat/Stop controls; never own credentials, trusted identity or authoritative history |
| Extension host | Own session identity, in-memory transcript, active attempt, validated UI routing, history selection, consent and stale-event suppression |
| Workspace boundary | Supply permitted current context and source metadata using existing protected reads; Domain 02 owns detailed file-access behavior |
| HTTP/SSE client | Serialize the approved bounded input, use approved mode/endpoint and validate events; never auto-replay a dispatched attempt |
| Backend | Derive principal, enforce project/operation policy, validate the request, account for the actual prompt and output budget, build server-owned roles and stream correlated results |
| Provider interface | Report supported counting/window capabilities and perform admitted model requests without opening developer paths |

The backend does not own the user's conversation transcript. It may keep only the bounded ephemeral run/correlation/observation state permitted by the shared contract; this is not durable memory, a second Agent loop or permission to retain conversation bodies. The independently bounded replay metadata contains no request payload. The Agent's ordered observations are governed by Team API §8 and T15a/b, not by an unbounded extension of conversation history.

## 4. Functional design

### 4.1 Session lifecycle and host authority

- Maintain the active in-memory conversation and request guard in the extension host, not the webview. A session identifier correlates work; it does not authorize access.
- New Chat clears the transcript, reusable history and applicable pending session state, cancels old work, and starts a fresh session. Logout, identity/project/endpoint change and extension deactivation clear state and cancel applicable work.
- Hiding or re-resolving the view must not silently lose the host transcript or create a duplicate operation. View disposal cancels active work without erasing the host transcript; extension deactivation ends the in-memory lifetime.
- Extract typed host/webview routing under T05 before conflicting extension changes. Validate message type, payload and current host state; ignore unknown or unauthorized intent. Preserve CSP and safe text rendering.
- Never restore previous account/project history on authentication failure or switch silently into Restricted Local mode.

| Lifecycle event | Required result |
|---|---|
| Send while idle | Bind a new attempt to the current session; show active status |
| Duplicate Send | Refuse or disable while busy; no interleaved reply |
| Valid completed terminal | Finalize the matching turn once; eligible completed pair becomes reusable history |
| Failed, denied or stopped terminal | Label partial output accurately; exclude incomplete pair from reusable history |
| Stop/disconnect | Invalidate attempt, release local busy state and request applicable cancellation; do not claim unverified upstream stop |
| Late/duplicate/mismatched event | Cannot mutate a newer session, complete a turn twice or resurrect canceled work |
| New Chat / identity or endpoint change | Cancel and clear applicable state; no reuse across the boundary |
| View disposal / re-resolution | Cancel on disposal; preserve host transcript for re-resolution |

These are behavioral requirements, not additional wire states. The exact event and terminal vocabulary belongs to the accepted API and frozen C07 contracts.

### 4.2 Visible transcript and reusable history

- Distinguish the displayed transcript from the bounded input selected for the next model request. The transcript can show incomplete turns; reusable history contains only completed user/assistant text pairs in chronological order.
- Keep one active operation per view as required by the existing lifecycle rules. A completed turn is determined by trusted terminal state, not by model prose or receipt of a text chunk.
- Exclude failed, denied and stopped pairs from subsequent history. Clearly label incomplete output and explain when earlier complete pairs are omitted from the model input.
- Treat every previous message and model response as untrusted text. Do not promote historical text to trusted system instructions, tool invocations or permission grants.
- Prior attachments and editor context are not automatically reread or reattached. Historical message text may itself contain sensitive code; apply the approved data and consent policy rather than asserting that text-only history is inherently safe.
- The in-memory implementation must be bounded and must not silently promise indefinite retention. Exact local retention/display behavior and limits require review against the effective contract; omitting a pair from a request is not the same as deleting it from the visible transcript.

### 4.3 Multi-turn request and prompt construction

T12a/b consume the shared `POST /v1/team/chat/stream` contract (Team API §§5–7 and 9). The request uses the common new-work envelope and `ChatInput`: current `message`, ordered completed `history` pairs and current permitted `context` items. Exact fields, types and bounds are defined once in the API contract, not reproduced as an independent schema here.

- Use host-generated session/attempt identity and server-generated authoritative request/run/turn correlation as specified by the contract. The client cannot inject a trusted system role, user identity, provider selection, prompt version or permission override.
- Validate closed objects, required fields, roles/pair structure, UTF-8 bytes, identifiers and bounds before provider dispatch. Reject malformed, oversized or unauthorized input with safe typed errors.
- Backend constructs the approved versioned system prompt and operation-specific messages. Pin the prompt/profile for the run, account for actual overhead and expose only approved identifiers in diagnostics. Prompt instructions never replace deterministic policy enforcement.
- Ordinary chat may emit only its permitted stream subset; no executable tool batch or edit proposal. Agent continuations and manual edit proposals have distinct routes and acceptance scopes.
- Empty history preserves existing user-facing behavior. Preserve frozen `/v1/chat`, `/v1/chat/stream` and their error/event envelopes; do not retrofit new team fields or parser assumptions into those contracts.

### 4.4 Deterministic history and context budgeting

Use one authoritative effective limits policy across the host, API and provider. T06 supplies neutral counting/window capabilities; Team API §11 owns the proposed profile schema and fixture limits. T01/T14/D-11 govern evaluated profiles where applicable. No numeric defaults are invented here.

For each new conversation turn:

1. Resolve the effective mode, project policy, approved profile and permitted context source; refuse unknown or invalid limits.
2. Reserve space for the actual backend-owned system prompt, operation overhead and output tokens. Distinguish UTF-8 request bytes, item/message/history limits and model-token capacity.
3. Keep the current user message and explicitly selected eligible context in full. Enforce their individual and aggregate limits; refuse if these cannot fit safely.
4. Consider complete prior pairs, dropping the oldest complete pairs first until the newest retained suffix fits all history, request and model-window limits. Do not split pairs or silently clip current code.
5. Serialize the exact request and derive the visible summary from that payload. Label estimates as estimates and disclose excluded history/context before transmission.
6. Backend independently validates bytes, counts with the provider capability where possible, accounts for real prompt overhead and reserves output. If safe fit cannot be established, refuse. If authoritative counting reveals overflow, return the applicable typed `context_limit` error before generation and require a new explicit bounded attempt with an updated summary.

This is a deterministic selection rule, not a second numeric limits table. Do not add automatic model summarization, hidden context deletion or provider-specific truncation. Do not retry with a silently reduced payload. The approved output and response bounds also apply during streaming. Historical attachments do not become eligible again simply because they fit the budget.

### 4.5 Consent and history transparency

- Show message/history counts, included and omitted turns, and actual current context kind/source and permitted local display labels as derived from the serialized request. Do not display file content in the summary itself.
- Distinguish a selection, whole-file context and attachment; follow Domain 02 and D-06/D-07/D-12 for source, sharing and secret handling. Revalidate actual content and consent before transmission.
- Excluding old turns from a request does not imply they have been deleted from memory. Clearly explain that New Chat starts a fresh conversation rather than preserving hidden model memory.
- No broadening of source scope, automatic resend of earlier attachments or unapproved remote sharing. Treat repeated Agent input separately under its bounded contract.

### 4.6 Streaming, cancellation and terminal handling

- Reuse the common new-route SSE parser for T12a/b. Validate start/delta/end ordering, request/session/run/turn identities, event sequence and frame/body limits, including split UTF-8, arbitrary chunk boundaries and CRLF. Unknown or invalid active-stream events fail closed; stale events cannot affect a new session.
- Render incremental text safely. A valid terminal outcome determines completion; unexpected EOF or protocol failure produces a local incomplete failure/stopped state, not a fabricated server terminal. Release busy once on every logical terminal path.
- Stop aborts the active transport and invalidates the attempt. For a known bound run, use the contract's best-effort cancellation operation; before a run ID is known, close transport and discard late output. No automatic reconnect/replay or false claim of upstream generation termination.
- Keep connect, idle, total and run lifetime bounds distinct where applicable. Transport cancellation, backend cleanup and actual inference termination require distinct evidence. Preserve the separate legacy non-streaming limitation.

### 4.7 Identity, privacy and memory lifecycle

| Mode | Conversation behavior |
|---|---|
| Restricted Local (T12a) | Explicit loopback-only synthetic principal/project with restricted policy; no actual authenticated or remote use |
| Authenticated Local (T12b) | Real product credential and server-derived principal; current project membership, operation and session binding enforced; reuses the same parser and budget rules |
| Approved Remote | Separate G-REMOTE approval and actual target verification; no authorization inferred from either local tier |

- Apply server policy on every applicable operation. Stale/revoked access, wrong project/session, replay and mismatched run/turn binding must fail closed; revoke/invalidate active work as specified by the accepted D-03/CAP-63 policy. A session ID is never a credential.
- Keep no transcript on disk, in global/workspace storage, logs, telemetry or support bundles as a first-release feature. Credential storage follows T07b and SecretStorage, not conversation state or webview data.
- Purge content-bearing backend run state on terminal, invalidation, cancel or expiry. Keep only the separately bounded anti-replay metadata as specified; do not promise physical memory zeroization or stronger retention guarantees than verified.
- Diagnostics follow Team API §14 and D-13: approved metadata, server-derived authenticated identity where applicable and prompt version; no credential, history, raw code or path disclosure in default logs. Any approved future content diagnostics must follow the separate data policy; it is not permission to persist conversations.

## 5. Delivery traceability

| Card | Domain contribution |
|---|---|
| T05 | Typed routing, host transcript, session lifecycle, New Chat and stale-event protection |
| T12a | Restricted Local conversation schema, common parser, prompt-aware budget and history/context transparency |
| T12b | Authenticated conversation integration, revocation and isolation; reuse T12a rather than duplicate logic |
| T01, T04, T06 | Shared contract, protected context/source consent and provider-neutral counting/window behavior |
| T07a/b, T08a/b, T09, T10 | Credential lifecycle, effective policy, approved transport, readiness and bounded admission |
| T15a/b, T16–T18 | Consuming bounded Agent protocol, observation state, lifecycle and presentation; not ordinary chat history extensions |
| T23–T27 | Actual target/isolation, regression, GUI, operations and release evidence |

Primary capabilities: CAP-22–26, with CAP-04/10/11/16/19/41/63 and relevant CAP-55/57/61, security invariants, isolation, quality gates and L-01/L-06/L-08. CAP-27 remains deferred and CAP-28 excluded. Exact acceptance and dependencies remain in the Development Cards: T05 starts after T01; T12a after T04, T05, T06 and T08a; T12b after T12a and T08b. This mapping creates no tasks, dependency edges or individual assignments. Coordinate shared extension routing and backend schema/prompt changes under reviewed exact path allowlists. Verify actual source before choosing modules; no file layout or new service is mandated here.

## 6. Verification and acceptance

The following focuses derive from the three owning cards and shared contract. They supplement navigation, not replace card acceptance or claim execution. Use synthetic fixtures, existing regressions and applicable local/actual-RISE evidence tiers.

| Verification focus | Expected evidence |
|---|---|
| Session lifecycle | New Chat, hide/show, re-resolve, disposal, logout, project/identity/endpoint switch and deactivation obey clear/cancel/preserve rules |
| Request guard | Double Send, repeated Stop, late/duplicate events and failures cannot create duplicate completion or stuck busy state |
| History selection | Completed pairs only, chronological order, deterministic oldest-pair trimming, empty-history compatibility; failed/stopped/denied partials excluded |
| Budget | Exact boundaries, UTF-8 bytes versus tokens, prompt/output overhead, conservative estimates, oversized current input refusal and no silent clipping |
| Payload transparency | Actual serialized request matches summary; no automatic attachment reread/resend; denied or removed context absent |
| Schema and prompt | Client system role, unknown fields, malformed IDs and oversized input rejected; server-owned prompt version accounted for and frozen behavior preserved |
| Stream and Stop | Split chunks/Unicode, malformed/mismatched events, disconnect, late terminal and cancel races; no fabricated completion or stop evidence |
| Authenticated isolation | Two principals/projects, revoked/expired credential, stale policy, wrong session/run and replay; no cross-boundary history or late-event leakage |
| Privacy | No durable transcript or history/credential sentinel in default diagnostic sinks; safe typed errors and allowed metadata only |
| Integration | Local and mock results classified separately from actual RISE evidence; provider, Agent and editing regression only within applicable scopes |

T05 references G01/G03/G04/G05/G08/G09 and T12a/b reference G02. Use the exact approved G01–G11 definitions from `../VERIFICATION.md` and the preserved C07 closure amendment under T25; these labels are not substitute criteria. All outstanding GUI scenarios remain UNVERIFIED in the reported baseline. T24 checks integrated regression and security. Record pinned snapshot, commands, results, environment, limitations and safe evidence under the accepted common Definition of Done; no unrun or mock-only result establishes actual RISE compatibility.

## 7. Decisions and review constraints

- D-05/D-06/D-07/D-12: approved data classification, consent/defaults, buffer/disk source and secret handling; existing safeguards remain effective while unresolved.
- D-03 and CAP-63: credential expiry/revocation, active-run invalidation, project membership and binding; exact clock-skew/replay settings remain T01 work, remaining D-03 implementation decisions T07a work. Do not invent identity or timing policy.
- D-11/T01/T14: finite validated effective limits and evaluated profiles; no additional numerical defaults. Clarify bounded local transcript retention/display semantics during T05/T12 review without silently discarding user-visible data.
- D-13/D-14 and G-PERSIST: approved diagnostic policy is separate from durable history; persistence is deferred and off for this release. Any future storage requires retention, access, deletion and gate evidence.
- D-22/D-24 and G-REMOTE: written authorization for affected policy work, confidentiality for external developer AI and independently approved remote operation. No permission or implementation status is created by this document.

**Design decision:** ADOPT host-owned in-memory history and deterministic complete-turn selection with independent backend validation. AVOID durable conversation stores, semantic memory, duplicate budget engines, automatic summarization and a new framework for this release. The benefit is low operational complexity and a clear privacy boundary; the trade-off is finite session lifetime and repeated bounded history transmission, which must be evaluated for token cost, latency and isolation. Exact module layout and bounded local transcript retention behavior require source inspection and team review.

**Review status:** Newly authored from the three specified planning revisions, following the new Domain 01/02 format. No source changes, tests, builds, inference, exact repository path validation or independent acceptance were performed. Canonical document placement, contract acceptance, applicable open decisions and replacement Harness remain to be verified before adoption. The three governing documents are unchanged.
