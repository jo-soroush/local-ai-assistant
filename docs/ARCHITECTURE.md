# RISE Local AI Coding Assistant — Architecture

**Revision:** 1.0 — rebuilt, 2026-12-10  
**Repository destination:** `docs/ARCHITECTURE.md`  
**Status:** Prototype baseline with sampled source checks and historical evidence, plus a proposed target architecture. Independent team review remains pending. This document grants no implementation, remote-access, pilot or deployment authorization.

## 1. Purpose and authority

Extend the existing TypeScript VS Code extension and Python/FastAPI backend into the team's secure local/on-premises coding assistant. Keep the existing product and its accepted compatibility boundaries. This document describes the system structure and trust boundaries; it is not a second roadmap, wire contract, task register or verification record.

| Authority | Role |
|---|---|
| [RISE_MASTER_PLAN_v4.md](development-plan/RISE_MASTER_PLAN_v4.md) | Product scope, target architecture, security invariants, decisions and release gates |
| [RISE_DEVELOPMENT_CARDS_v3.md](development-plan/RISE_DEVELOPMENT_CARDS_v3.md) | Card scope, dependencies and acceptance |
| [RISE_TEAM_API_V1_v3.md](contracts/RISE_TEAM_API_V1_v3.md) | Team API v1, revision v3; proposed shared contract pending T01 acceptance |
| `development-plan/01_USER_INTERFACE.md` through `09_OPERATIONS_RELIABILITY.md` | Technical domain designs |
| [VERIFICATION.md](VERIFICATION.md) and [C07 frozen contract](tasks/C07_TASK_CONTRACT.md) | Historical evidence and accepted legacy/stream compatibility |
| [LIMITATIONS.md](LIMITATIONS.md) | Known limitations and residual risks |

The planning links above use the canonical repository paths. The reported team agreement covers the roadmap decomposition and targeted authentication/clock-skew direction, not blanket implementation approval. The exact revised documents remain pending independent review. Preserve existing effective controls until their replacements are accepted. Jira coordinates work; GitLab is the intended reviewed code/CI authority.

## 2. Reported implemented architecture

Sampled source inspection confirmed the [extension's chat and Stop paths](../vscode-extension/src/extension.ts), [streaming client](../vscode-extension/src/stream.ts), [backend routes](../backend/app/main.py) and [Ollama factory](../backend/app/llm/factory.py). The wider inventory draws on Master Plan §2 and the historical verification record. Product tests and services were not run for this check. Confirm runtime behavior and the exact implementation snapshot before relying on them for acceptance.

```mermaid
flowchart LR
    User[Developer] --> View[VS Code Webview]
    View <--> Host[Extension host]
    Host --> Workspace[Protected workspace context]
    Host <-->|Loopback HTTP / SSE| API[FastAPI]
    API <--> Adapter[LLMProvider / Ollama adapter]
    Adapter <-->|Loopback| Model[Local Ollama]
```

| Component | Reported implementation |
|---|---|
| VS Code extension (`vscode-extension/src`) | Chat Webview (`riseAssistant.chatView`), editor selection/whole-file context, user-selected attachment, name search and protected read; one active streaming request per view and Stop lifecycle. |
| Extension context and client | `context.ts`, `workspace.ts`, `client.ts`, `stream.ts` collect bounded data and communicate with the backend under the existing loopback URL and redirect policy. Existing attachment controls are not proof that all editor-buffer paths have identical safeguards. |
| FastAPI (`backend/app`) | Request validation, prompt building, structured replies/errors and limited request-ID diagnostics. Never opens client developer files. |
| Provider (`backend/app/llm`) | Existing `LLMProvider`, Ollama adapter and factory; isolates runtime wire format, preflight/context checks and error mapping. Factory selection is not yet configurable. |
| Runtime | Local Ollama; `qwen2.5-coder:7b` is the recorded development default, not an approved RISE target. |

Reported existing routes: `/health`, `/v1/model-info`, `/v1/chat`, `/v1/chat/stream`. Model information identifies configuration, not readiness or loaded status. The legacy non-streaming route has no C07 disconnect-cancellation path. The current backend is unauthenticated; loopback configuration/listener observations are not proof of enforced safe binding. No remote exposure is authorized.

**Current flow:** user input and optional permitted editor/attachment content → host validation → FastAPI schema/prompt handling → Ollama adapter → local inference → bounded response or C07 SSE → host-rendered reply. C07 events remain `start`, `token`, `done` and `error`; preserve exact frozen payloads, ordering, limits, timeout behavior, cutoff and error mappings rather than replacing them with the proposed Team API envelope. Host Stop invalidates the active attempt and closes transport; backend cancellation and observed actual inference termination are distinct outcomes. See the frozen contract and VERIFICATION §§5.3, 10–12 for evidence boundaries.

**Not implemented in the reported baseline:** authenticated product access, server project policy, secure remote transport, configurable target selection, bounded readiness/admission, host-owned multi-turn sessions/New Chat, comprehensive structured diagnostics, model-driven Agent/tools/content search, manual edit proposals/diff/Apply/Undo and functioning GitLab CI. Existing user-driven file search/read is not an Agent. No current product shell, test runner or file-write capability is asserted.

## 3. Target architecture — first release (planned)

```mermaid
flowchart LR
    subgraph Client[VS Code extension host]
        View[Safe Webview] <--> Host[Session / Agent controller]
        Host <--> Tools[Protected local tools]
        Tools --> Workspace[Developer workspace]
        Host <--> Edit[Native diff and approval]
        Edit -->|Guarded single-file WorkspaceEdit| Workspace
        Host <--> HTTP[Typed HTTP/SSE client]
        Secret[SecretStorage] --> HTTP
    end
    subgraph Server[FastAPI backend]
        API[Validation / authentication] --> Policy[Project and operation policy]
        Policy --> State[Admission / budgets / ephemeral run state]
        State --> Provider[Provider-neutral interface]
        Prompt[Versioned system prompt] --> Provider
        API --> Diag[Safe diagnostics]
        State --> Diag
        CLI[Authorized local operator CLI] --> Registry[Protected token verifiers]
        Registry --> API
    end
    HTTP <-->|Loopback or separately approved HTTPS| API
    Provider <-->|Approved endpoint / transport| Runtime[Approved local or RISE model runtime]
```

These are logical responsibilities, not additional deployable services. The same extension/backend/provider separation is retained. The final model, runtime, hardware and deployment topology remain open. No automatic provider fallback, model download, runtime picker or cloud inference.

| Boundary | Ownership and responsibility |
|---|---|
| Webview | Present safe text, session status, permitted context summary, Agent activity and observed outcomes. Never own credentials, trusted identity, file access or write approval. |
| Extension host | Own in-memory transcript, New Chat, context collection, bounded Agent loop, local tool execution, proposal validation, native approval and buffer operations. |
| FastAPI | Authenticate, authorize each applicable operation and continuation, validate schemas and correlation, enforce admission/budgets, build the trusted versioned prompt, maintain bounded ephemeral state and report safe diagnostics. No developer-file access or second Agent loop. |
| Provider interface | Neutral generate/stream/readiness/token-count/structured-turn capabilities; adapters translate runtime formats without acquiring tool or write authority. |
| Model runtime | Execute approved inference. Model output is a candidate answer, tool call or edit, never permission or evidence of execution. |
| Local operator CLI | Authorized server-side token issuance, rotation and revocation; no admin HTTP route or default administrator key. Not a product Agent tool. |

### 3.1 Conversation and read-only Agent

The host owns memory-only sessions and completed-turn history. New Chat and applicable identity/project/endpoint changes invalidate active work and clear state; view re-resolution preserves host transcript while disposal cancels active work. The backend owns the system prompt and token-budget enforcement; the host cannot supply a trusted system role. Previous attachments are not automatically resent. Account for actual payload, prompt overhead and complete-turn trimming without silently clipping code.

For Agent work, the host requests a model step, validates returned structured tool proposals against current server policy and local guards, executes permitted local reads/search and submits bounded structured observations for the next step. The proposed registry is `list_files`, `search_filenames`, `read_file`, `search_content`. No automatic attachment, arbitrary filesystem scope or backend tool execution. Both host and backend enforce applicable finite steps/calls/bytes/tokens/time/state limits, with D-11 values decided through T01/T14 evidence. The server may retain bounded ordered observations and correlation for a short run lifetime; purge content on terminal/invalidation/expiry. No durable transcript or database. Cancel/disconnect/expiry release applicable resources and stale callbacks cannot affect newer work. Required model capability and G-AGENT must be accepted before activation.

### 3.2 Manual single-file editing

The user selects an existing permitted file. The backend checks `edit.propose` permission and returns structured edits bound to an opaque target reference and snapshot; it never opens or chooses a path. Host checks exact unique originals, non-overlap, authorized range, encoding, line endings and limits; constructs the candidate in memory and shows a full native diff. Generation, validation, preview and rejection do not write.

After T21 security evidence and recorded G-WRITE authorization, T22 may implement explicit native Apply/Undo. Bind native approval to the proposal ID, URI, document version, base and candidate hashes. Check current server permission and local containment/policy/snapshot again; refuse stale or unauthorized changes. Apply only a guarded single-file `WorkspaceEdit`, verify the result and verified Undo. D-07/D-08/D-09 define source, writable scope and save semantics; buffer-only apply/user save remains a proposal. A server permission decision is not native approval. No raw filesystem write, automatic Apply, new/multi-file editing or terminal/test execution in the first release. Report Proposed, Applied, Checked and actual test outcomes separately; a model assertion is not evidence.

### 3.3 Identity, policy and transport

| Mode (planned) | Boundary |
|---|---|
| Restricted Local | Explicit synthetic identity/project, `local-dev-readonly-v1`, loopback only, read-only permissions. Not an authentication-failure fallback. |
| Authenticated Local | Actual product credentials and server-enforced project/operation policy; loopback only. |
| Approved Remote | Authenticated, authorized and isolated operation via approved HTTPS and allowed host/port, trusted CA, no redirects/downgrade; G-REMOTE before non-loopback use. |

Approve extension-to-backend and backend-to-inference hops separately. Use opaque bearer tokens, server-side SHA-256 verifiers, atomic protected registry updates and host SecretStorage. Only the authorized local operator receives a newly issued token once for secure delivery. D-03/T07a retains the exact expiry, revocation bound, in-flight handling and multi-worker consistency decisions. T01 defines finite replay/clock-skew settings. Deny by default; revalidate actual membership, operation, tool, identity/session/run/turn binding and policy on applicable requests. A cached policy is not permission. Identify the true extension host before making remote-workspace or platform claims.

## 4. Compatibility and security boundaries

- Maintain the accepted legacy/C07 contracts independently of the proposed new team conversation, Agent, policy, readiness, cancel and edit routes. Team API v1 revision v3 is the proposed wire authority; route shapes and numeric settings require T01 acceptance. Do not copy schemas or wire examples into this document.
- Preserve SI-01–SI-10 and project isolation: no cloud inference, backend access to developer paths, unchecked model/tool output, unauthorized workspace modification, credential logging, unsafe remote mode or Webview-granted write authority. Treat file contents, model outputs and Webview messages as untrusted; enforce deterministic checks and fail closed.
- Maintain a single protected local file policy, a shared validated budget policy and one provider-neutral interface. No silent truncation or hidden fallback. Deny protected paths and unsafe filesystem state; platform-specific race and secret-detection limitations remain in LIMITATIONS.
- Diagnostics use approved structured metadata and safe correlation; no credentials or tokens, and no paths, source, prompts or transcripts by default. Content logging and persistence require separate D-13 approval. D-24 governs external developer AI access to confidential content; product inference remains local/on-premises.
- Liveness, readiness, admission and model capability are distinct. Fail-fast admission until D-15 queue approval and actual GX10 capacity evidence. No claimed seven-user capacity or simultaneous generation guarantee.
- Auto Mode (T29), Web Search (T30) and persistent conversations are outside first release. Their future work requires applicable decisions and gates. No new framework, database, broker or monitoring service is introduced by this document.

## 5. Evidence and release boundary

Historical MS-00 and C07 closures are retained in VERIFICATION §§5.10 and 11. The owner-reported final independent C07 PASS and owner closure on 2026-11-27 apply to that historical scope only. The recorded Python 156 and TypeScript 139 pass counts and successful typecheck are historical (backend not rerun in the final TypeScript-only correction). G01–G11 in VERIFICATION §12 and the approved C07 closure amendment remain UNVERIFIED, mandatory before first release/pilot; no closure or GUI PASS is inferred here.

Keep deterministic mock/FakeProvider, real local model and actual approved RISE target evidence distinct. T06/T11a/b/T14a/b establish provider compatibility and evaluated capabilities; T23 verifies actual target, isolation and capacity; T24/T25/T26 supply integration, GUI and reproducible deployment/rollback evidence; T27 requires those and T02 CI plus applicable gates. A local or mock PASS is not actual RISE acceptance. An actual-target tool-calling NO-GO blocks the unchanged first release pending approved remediation/target/scope decision. G-PERSIST stays deferred.

Before accepting this architecture record, compare its reported baseline to the actual tracked source, manifests, tests and accepted snapshot, verify the canonical planning and contract references in §1, and obtain independent human peer review. Update only the implemented-status statements supported by evidence; keep the target explicitly planned until the corresponding card acceptance. No test, code change, service operation, merge or deployment was performed for this rebuild.
