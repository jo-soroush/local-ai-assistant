# RISE Local AI Coding Assistant

## Section 03 — Conversation & Memory Development Plan

**Document status:** Proposed baseline for team review\
**Version:** 1.0\
**Date:** 2026-11-16\
**Architecture domain:** 03 of 09 — Conversation & Memory\
**Target repository location:** `docs/development-plan/03_CONVERSATION_MEMORY.md`\
**Decision status:** Supporting design proposal under the owner-adopted roadmap; not an implementation claim or organizational policy

---

**Project authority.** This is the owner’s independent personal Local AI Coding Assistant, distinct from the separate Personal AI Coding Agent project. The owner-adopted [Master Plan](00_MASTER_PLAN.md) governs the working roadmap; CI is mandatory for V1 completion. RISE is not the owner or sponsor. RISE-specific infrastructure, policy and organizational approvals apply only to a proposed future RISE adoption, not ordinary personal development. Existing branding is retained; technical safety gates and individual task authorization remain required.

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27).

## RISE team integration applicability — draft

**Historical/current applicability.** Original 2026-11-16 source assessments, examples and diagrams below are historical, not fresh verification. Streaming/Stop and the bounded [C07 contract](../tasks/C07_TASK_CONTRACT.md) were completed under [owner-approved MS-01 closure, 2026-11-27](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27); G01–G11 remain **UNVERIFIED** mandatory MS-11/V1 checks. The owner-adopted personal roadmap remains distinct from proposed §18: **DRAFT / NOT OWNER-ACCEPTED**, team governance inactive, all 30 cards **PLANNED / NOT AUTHORIZED**. Team interfaces remain proposed pending owner acceptance, T01 freeze and separate card GO; no organizational adoption, infrastructure access or deployment permission is inferred. Historical sequencing does not waive applicable security controls or acceptance criteria.

**PLANNED / NOT AUTHORIZED.** The owner requests team development by John, Sahar and Philip. [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) is the single proposed successor delivery/sequence; [team API v1](../contracts/RISE_TEAM_API_V1.md) owns shared interface details. Current proposed cards: [T05](../tasks/team/RISE-T05.md) · [T12](../tasks/team/RISE-T12.md).

Host-owned memory-only sessions; New Chat/identity/project change cancels old work. Server validates history and provider-aware budgets; no client system roles, silent context carry-over, transcript logs or persistence.

The final test policy permits existing mocks/FakeProvider, real local-model development tests and actual RISE verification; no mock/local PASS establishes RISE compatibility. Assignments rotate per card, with separate human reviewer, independent Claude review and owner acceptance. None of those future reviews/acceptances is claimed here. The personal-project origin, source-only observations and older future work packages below remain historical input; their conflicting future order/scope is explicitly reconciled by §18, not a second active sequence. MS-00/MS-01 and G01–G11 remain as recorded.

## 1. Purpose and Scope

This document specifies how the RISE Local AI Coding Assistant should manage conversations, prior messages, context budgets, optional storage, and privacy. The design must help a developer ask follow-up questions about code without copying every earlier message into each new request manually.

The **initial recommended design** is intentionally simple:

- The VS Code extension owns a conversation transcript in memory.
- Each request explicitly provides the relevant prior turns to a stateless FastAPI backend.
- The backend validates, budgets, and formats the messages for the local model.
- No conversation history is persisted by default.
- No database, vector store, RAG system, or agent framework is required for the first release.

These are **proposals**. They do not represent functionality already implemented.

### 1.1 Goals

1. Enable understandable multi-turn follow-up questions.
2. Keep the user in control of what context is sent.
3. Prevent unbounded token growth and misleading context omission.
4. Preserve the separate Extension → Backend → local LLM architecture.
5. Avoid unnecessary storage of sensitive code, prompts, and responses.
6. Support streaming, cancellation, and later tool or edit events without corrupting conversation state.
7. Remain practical for a small local coding model and later on-premises shared deployment.

### 1.2 Out of scope for the first release

- Long-term personal memory or automatic preference inference.
- Semantic/vector memory, embeddings, RAG, or cross-repository indexing.
- Cloud synchronisation of conversations.
- Autonomous tool calls, shell execution, or file editing.
- Multi-user shared conversation databases.
- Automatic persistent conversation archives.
- Summarisation by the LLM without explicit evaluation and disclosure.

### 1.3 Terminology

| Term | Meaning |
|---|---|
| Conversation | One chat thread with an ordered sequence of turns. |
| Session | The active in-memory conversation associated with a VS Code chat view or explicitly selected conversation. |
| Turn | A user message and, when completed, the associated assistant response. |
| Transcript | The ordered, user-visible record of a conversation. |
| Context | Material provided to the model: system instructions, conversation turns, and explicit code/file attachments. |
| Context budget | The available input tokens after reserving room for instructions and output. |
| Trimming | Removing or excluding older material from a model request to stay within budget; never silently deleting it from the displayed transcript. |
| Persistence | Saving conversation data so it survives extension reload or application restart. |
| Request ID | Identifier connecting an in-flight request and its outcome to the correct UI turn. |

---

## 2. Historical planning baseline — evidence and unknowns

This section is based on the **read-only Claude Code review shared on 2026-11-16**. The reviewer did not execute tests or run the application. Treat these as repository observations at the reviewed state, not verified runtime results. Re-check file paths and behaviour before implementation.

| Area | Reported current state | Evidence reported by review | Implication |
|---|---|---|---|
| Chat UI | Sends a current question, with optional context flag | `vscode-extension/src/webview.ts` | Existing starting point for a transcript UI. |
| Extension host | Collects current editor selection/file and user-attached file | `vscode-extension/src/extension.ts`, `context.ts`, `workspace.ts` | Prior code context is not automatically a conversation memory. |
| HTTP client | Sends a single `/v1/chat` request and waits for the complete response | `vscode-extension/src/client.ts` | No stream or user-controlled stop yet. |
| Backend | Stateless request validation and prompt construction | `backend/app/main.py`, `schemas.py`, `prompt.py` | No server conversation state to migrate. |
| Prompt | One system message plus one current user message | `backend/app/prompt.py` | Follow-ups do not incorporate prior turns. |
| Model | Local Ollama adapter with context-window handling and an extra token-counting call | `backend/app/llm/ollama.py` | Existing budget-related logic could be reused, but actual overhead needs measurement. |
| Conversation history | Not implemented | Claude audit, Section 3 | Core gap for this plan. |
| Persistent history | Not implemented | Claude audit | Should stay absent by default in MVP. |
| Request correlation | Backend request IDs exist; UI correlation is incomplete | `main.py`, `webview.ts` | Needed before multiple in-flight or cancelled turns. |
| Tests | Python and TypeScript tests exist; not executed in the review | Claude audit | New tests must run and results be reported honestly. |

**Important distinction:** A chat panel displaying prior messages is not the same as sending those messages back to the model. The first release must prove actual multi-turn behaviour through the backend/model payload.

### 2.1 Current system boundary

```mermaid
flowchart LR
  U[Developer] --> W[VS Code webview]
  W --> E[Extension host]
  E --> C[HTTP client]
  C --> B[Stateless FastAPI /v1/chat]
  B --> P[Single-turn prompt builder]
  P --> L[Local Ollama / LLM]
  L --> B --> C --> E --> W
```

---

## 3. Target Architecture and Ownership

**Proposed team ownership clarification:** ordinary chat remains stateless on the backend; the Extension Host owns conversation orchestration and in-memory sessions/history. The separate [bounded Agent-run observation history](../contracts/RISE_TEAM_API_V1.md#bounded-run-observation-history) permits only short-lived, identity/project/session/run-isolated backend call/result state, purged on terminal/invalidation/expiry. It is not a conversation database, durable transcript or second Agent loop; the historical stateless diagram/rationale below does not prohibit this narrowly bounded exception.

### 3.1 Recommended first-release design

```mermaid
flowchart LR
  subgraph DEV[Developer environment]
    UI[Chat UI: active session and visible turns]
    ST[In-memory transcript store]
    EC[Explicit editor or file context]
    CL[Extension HTTP client]
    UI <--> ST
    EC --> CL
    ST -->|selected prior turns| CL
  end
  subgraph INTERNAL[Owner-authorized local/on-premises backend]
    API[FastAPI validation]
    CB[Conversation budget and trimming]
    PB[Multi-turn prompt builder]
    LM[Local LLM adapter]
    API --> CB --> PB --> LM
  end
  CL -->|HTTPS when remotely deployed; loopback HTTP in prototype| API
  LM -->|reply / stream events| CL
  CL --> UI
```

**Ownership rules:**

- The extension owns session identity, user-visible transcript, New Chat, and permissioned access to workspace context.
- The backend does **not** own or persist conversations by default; it validates and transforms the supplied request.
- The inference server processes only the selected input; it must not be treated as durable memory.
- Workspace file reads and future writes remain extension-side, not server-side path operations.
- Security and Operations (Sections 08 and 09) apply across these components.

### 3.2 Why client-held memory first?

- Fits the current stateless backend and separate-server goal.
- Avoids central storage of sensitive conversations.
- Requires less infrastructure and fewer failure modes.
- Makes the sent history inspectable and clearable by the developer.

**Trade-off:** The entire selected history (or trimmed version) must be sent on each turn, increasing token cost and latency. This must be measured and bounded. In-memory sessions disappear on reload unless optional persistence is later approved.

### 3.3 Recommended request representation (illustrative, not final API)

**Superseded historical sample — non-normative.** The `conversation_id` and client `request_id` JSON below must not be implemented as the team API. Proposed `POST /v1/conversation/stream` uses `contract_version`, `project_id`, `session_id` and `profile_id`, plus the bounded message/history/context fields in the [team session/history contract](../contracts/RISE_TEAM_API_V1.md#session-and-history). Response `request_id` values are server-generated; session IDs correlate, not authorize. The frozen C07 chat payload remains unchanged.

```json
{
  "conversation_id": "opaque-client-id",
  "request_id": "opaque-request-id",
  "message": "Why does this function raise an exception?",
  "history": [
    { "role": "user", "content": "Explain this function." },
    { "role": "assistant", "content": "It parses the input and ..." }
  ],
  "context": null
}
```

The final contract must be designed against the current Pydantic schema and remain backward compatible with `/v1/chat` where feasible. Do not expose raw absolute local paths in history by default. IDs identify requests and local session state; they are **not** authorization credentials.

### 3.4 Invariants

1. The system instruction is always supplied and never trimmed away.
2. Each model request has a deterministic order: system → retained prior turns → current user content and explicit context.
3. The extension retains the full visible in-memory transcript even when older turns are excluded from a model call.
4. Only a fully completed response enters reusable history by default; stopped or failed responses are clearly marked.
5. A response is applied only to its matching request and active conversation.
6. No prompt, code, token, or reply content goes into operational logs by default.
7. An attachment previously used in a conversation is **not** silently re-read or re-sent from disk.
8. Server-side model calls never read developer filesystem paths.
9. Nothing is persisted unless the product explicitly enables an approved persistence feature.

---

## 4. Functional Breakdown — Eight Subsystems

### 4.1 CM-3.1 — Conversation Sessions

**Purpose:** Create and manage an active conversation boundary.

**MVP capabilities**

- One active conversation per chat view.
- A clearly labelled **New Chat** action that starts an empty transcript and model context.
- Local, opaque conversation identifier for UI correlation.
- Consistent behaviour on extension reload: in-memory history is lost and this is not presented as a recovered conversation.
- Guard against late responses from a previous chat appearing in a newly started chat.

**Later, only if justified:** Multiple named conversations, conversation switching, pinning and archiving.

**Acceptance criteria**

- New Chat clears the visible thread and subsequent model-history payload.
- A late response from an older session cannot enter the new session.
- The user can see which conversation is active.

**Primary risks:** orphaned streaming events, stale request IDs, unexpected resets.

### 4.2 CM-3.2 — Message History

**Purpose:** Preserve ordered user/assistant turns during an active session.

**MVP capabilities**

- Strongly typed roles: `user` and `assistant` for normal transcript turns.
- Stable local IDs, timestamps, status and content for each visible message.
- Statuses at minimum: pending, streaming, completed, cancelled, failed.
- A failed or cancelled turn is not represented as a successful complete answer.
- Avoid storing duplicated attachments inline in multiple turns when a bounded reference or explicit snapshot is sufficient.
- Render model content safely as text unless a separately reviewed Markdown renderer is introduced.

**Later:** Local transcript search, selective copy/export (subject to policy).

**Acceptance criteria**

- Turn order remains correct during slow responses.
- Cancellation leaves a visibly incomplete message.
- Sensitive content is not written to console or telemetry by default.

**Primary risks:** race conditions, excessive memory use, unsafe message rendering.

### 4.3 CM-3.3 — Multi-turn Context

**Purpose:** Allow follow-up questions to reference selected prior turns.

**MVP capabilities**

- Extend the backend input contract to accept prior user/assistant messages.
- Validate role, message size, total history size and ordering.
- Build a valid ordered local-model message list.
- Keep file attachments and untrusted code snippets as **data**, not system instructions.
- Preserve existing one-turn calls where practical.
- Enforce one active request per conversation until concurrency semantics are explicit.

**Acceptance criteria**

- A follow-up such as “What about the second function?” receives prior dialogue context when within budget.
- A fresh session does not receive any previous thread history.
- Invalid roles, oversized histories and malformed payloads fail with typed errors.

**Primary risks:** prompt injection in earlier content, accidental cross-session history, token bloat.

### 4.4 CM-3.4 — Memory Management

**Purpose:** Define what “memory” means without overstating the capability.

**MVP decision:** **Short-term conversation memory only.** The extension remembers messages for the current in-memory session. It does not automatically learn personal facts, build a knowledge base, remember code across workspaces, or retrieve old sessions.

**Potential later tiers**

| Tier | Description | Decision |
|---|---|---|
| M0 | Current active transcript in memory | ADOPT |
| M1 | User-selected local saved conversations | EVALUATE, policy-gated |
| M2 | Explicit user-pinned notes or summaries | WATCH |
| M3 | Automatic long-term semantic memory | AVOID until a demonstrated need and governance design |

**Acceptance criteria**

- Product wording distinguishes temporary chat context from durable memory.
- No cross-workspace or cross-session recall occurs without user action and a documented mechanism.

**Primary risks:** user misconceptions and unintended confidential data retention.

### 4.5 CM-3.5 — Context Window Optimization

**Purpose:** Fit relevant history and current context into the model's usable token budget.

**Proposed deterministic budget policy**

1. Discover or configure the model context window; fail safely if unknown.
2. Reserve explicit capacity for response generation and system instructions.
3. Prioritize the current user request and deliberately attached context.
4. Retain the newest complete conversation turns that fit.
5. Drop older complete turns from **the request**, not from visible history.
6. Clearly notify the user that older history was excluded.
7. Never split a structured message or tool result without an explicit validated rule.
8. Reject or request the user to reduce input when the latest request itself exceeds the available budget.

Use actual token accounting where reliably available. A character-count estimate may be a conservative fallback, but must be labelled approximate and tested for supported languages and code. Measure the cost of the existing token-count pre-check before redesigning it.

**Acceptance criteria**

- Budget never silently exceeds configured provider constraints in the supported test cases.
- The system message and current user request remain intact.
- Trimming is deterministic and is reported to the user.
- New code/file context is not silently substituted for stale context.

**Primary risks:** inaccurate token counts, loss of earlier instructions, unexpected model latency.

### 4.6 CM-3.6 — Conversation Persistence

**Default:** Disabled. No filesystem or backend database storage of transcripts in the first release.

**Future evaluation requirements**

- The owner decides whether local retention is permitted; G-PERSIST and its tests remain mandatory.
- Explicit opt-in with clear scope, location and deletion behaviour.
- Prefer extension-owned storage; assess VS Code storage APIs and local encryption needs.
- Define retention and workspace boundaries; do not mix conversations across projects or users.
- Review backup, machine-sharing, disk protection and incident response implications.
- Provide visible Delete Conversation / Clear All functions before enabling storage.
- Do not assume VS Code `SecretStorage` is suitable for arbitrarily large chat transcripts; it is primarily for secrets.

**Acceptance criteria (only if implemented)**

- Persistence off: close/reload leaves no intentionally saved transcript.
- Persistence on: clearly identified conversations can be recovered by the authorized local user.
- Deletion and retention rules have automated tests and documented limitations.

**Primary risks:** source-code leakage through disk backups, stale copies, cross-user access.

### 4.7 CM-3.7 — Privacy & Data Retention

**MVP security requirements**

- No outbound cloud AI inference or third-party conversation syncing.
- No request/response bodies or code fragments in normal backend/extension logs.
- No accidental storage of prompts in crash reports, debug output or files.
- Explicitly reveal when selected history will be sent to the internal AI server.
- Apply existing workspace permission rules to any newly attached file content.
- Do not present a simple extension-side filename filter as a comprehensive secret scanner.
- Treat past assistant responses and code snippets as untrusted content for instruction hierarchy purposes.
- The owner must authorize any internal-server processing under G-REMOTE; if future RISE adoption is proposed, RISE must separately authorize its own confidential data processing.

**Data-handling matrix**

| Data | MVP location | Sent to backend? | Persisted? |
|---|---|---|---|
| Current user question | Extension memory | Yes | No by default |
| Retained prior messages | Extension memory | Selected subset per request | No by default |
| Current explicit code context | Extension / current request | Yes, when enabled | No by default |
| Workspace attachments | Extension reads under existing controls | Yes, only when user selects/attaches | No by default |
| Request IDs and non-sensitive timings | Extension + backend | Yes | May be logged under approved operational policy |
| Authentication tokens (future) | VS Code SecretStorage | Only as auth metadata | Governed separately; never in transcript |

**Acceptance criteria**

- No cloud endpoints are required for conversation memory.
- Logs contain IDs and timings without message bodies.
- Tests confirm one user's or workspace's history cannot be added to another active session by mistake.

### 4.8 CM-3.8 — Conversation Transparency

**Purpose:** Make the model's actual context understandable to the developer.

**MVP capabilities**

- Show a clear indicator for “History included” or “New conversation”.
- Mark when older turns were omitted because of the token budget.
- Make explicit attachments and editor context visible at send time.
- Visually label incomplete, failed, or cancelled responses.
- Give the developer a New Chat control and an explanation that it clears conversational context.

**Later:** “Inspect sent context” disclosure view, per-turn history inclusion controls, approximate token breakdown, export with redaction.

**Acceptance criteria**

- The UI never implies that forgotten or trimmed turns are still available to the model.
- A user can understand why a response may no longer recall old details.
- An attached file can be removed before sending.

**Primary risks:** misleading transparency UI and accidental display of sensitive file contents.

---

## 5. Contracts and Data Model

### 5.1 Suggested internal UI model (illustrative)

```typescript
type TurnStatus = 'pending' | 'streaming' | 'completed' | 'cancelled' | 'failed';

type ConversationMessage = {
  id: string;
  role: 'user' | 'assistant';
  text: string;
  createdAt: number;
  status: TurnStatus;
  requestId?: string;
};

type ConversationSession = {
  id: string;
  messages: ConversationMessage[];
  activeRequestId?: string;
};
```

This is a **design sketch**, not a command to create these types verbatim. Keep the data structure aligned with existing `extension.ts`, `view.ts`, `webview.ts` and their communication model.

### 5.2 Backend history schema rules

- Only supported roles are accepted; do not accept arbitrary caller-provided `system` roles.
- Enforce per-message and total request limits independently of UI limits.
- Apply a reasonable max-turn count, subject to actual token budget and evaluation.
- Keep current `context` and `tool_results` validation compatible with old clients if possible.
- Explicitly distinguish prior conversation text from fresh workspace context.
- An empty history should produce behaviour equivalent to the existing single-turn request.
- Preserve typed error shapes and request IDs.

### 5.3 Interaction with streaming and cancellation

- Streaming events must be mapped to the active request ID.
- If cancelled: display partial response with cancelled status; do not silently include it in the next model history.
- If failed mid-stream: show failure and prevent reusing incomplete text as a verified complete answer.
- If the user starts New Chat: cancel or safely detach the old request and ignore late events.
- Never infer that closing the frontend connection necessarily stopped Ollama; verify upstream termination in the streaming milestone.

### 5.4 Future agent/tool events

The session format should be extensible later, but do **not** implement tool memory now. Future tool calls must carry structured provenance and permission outcomes. They should not be naively flattened into a user message or stored as trusted instructions. This is a cross-section dependency with Sections 05 and 06.

---

## 6. Development Phases and Milestones

**Historical section packages.** CM-P0–CM-P7 and their original dependency/priority labels are retained as planning history, not a second active roadmap or implementation GO. Proposed team scheduling uses [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) and T05/T12 (linked above), with separate owner authorization and the existing acceptance/security gates. Recorded MS-00/MS-01 completion is not reopened, and unrelated packages are not declared complete.

**Sequencing note:** The Claude audit recommended Streaming + Cancellation before conversation history. This Section 03 plan assumes that transport foundation is completed or that an equivalent request-correlation and cancellation design is established. The phase names below are specific to Section 03, not the overall nine-section release order.

### CM-P0 — Define session and history contract

**Priority:** P0 · **Decision:** ADOPT · **Complexity:** Low–Medium

**Goal:** Agree on message/session lifecycle and backward-compatible API shape before changing behaviour.

**Tasks**

- Inspect current extension message flow and backend Pydantic models.
- Specify message roles, order, validation, ID and status semantics.
- Define inclusion/exclusion rules for history, attachments, partial responses and system instructions.
- Define in-flight guard and New Chat interaction.
- Specify compatibility for legacy `/v1/chat` callers.

**Deliverables:** Reviewed contract; test cases; no persistence.

**Acceptance:** Every message state and cancellation edge case has a documented outcome. Backward compatibility is explicit.

**Tests:** Schema validation, illegal role rejection, oversized history, empty history, ordering.

**Dependencies:** API & Communication (Section 04); User Interface (Section 01).

### CM-P1 — In-memory conversation store

**Priority:** P0 · **Decision:** ADOPT · **Complexity:** Medium

**Goal:** Maintain an ordered, current-session transcript in the extension.

**Tasks**

- Add a small typed state holder or extend existing view state; avoid a state-management framework.
- Track message IDs, request IDs, statuses, and one in-flight request per conversation.
- Implement New Chat behaviour and stale-response suppression.
- Preserve safe rendering and hidden-webview delivery behaviour.

**Acceptance:** Multi-turn transcripts display in order; New Chat fully resets state; late replies do not cross sessions.

**Tests:** New Chat during streaming, duplicate response, delayed error, cancelled turn, extension view hidden/reopened.

**Dependencies:** CM-P0; streaming/cancellation coordination.

### CM-P2 — Backend multi-turn prompt construction

**Priority:** P0 · **Decision:** ADOPT · **Complexity:** Medium

**Goal:** Send validated prior turns to the local model.

**Tasks**

- Extend request schema with optional history.
- Validate and normalize turns; reject untrusted system-role injection.
- Build ordered messages, preserving the existing system instruction.
- Ensure model-adapter types can represent the supported roles.
- Retain existing single-turn endpoint behaviour.

**Acceptance:** Follow-ups can use previous dialogue; empty history is equivalent to old behaviour; invalid payloads fail clearly.

**Tests:** Unit tests for prompt order, validation, missing/empty history, separator injection, old route regression.

**Dependencies:** CM-P0; Model & Inference (Section 07).

### CM-P3 — Token budget and deterministic trimming

**Priority:** P0 · **Decision:** ADOPT · **Complexity:** Medium–High

**Goal:** Stop conversations growing beyond model capacity.

**Tasks**

- Measure the existing Ollama token-count pre-check and infer model window safely.
- Reserve output space and non-negotiable system prompt space.
- Include current user message and explicitly selected context first.
- Trim oldest complete turns until request fits; report counts to UI without exposing raw content to logs.
- Fail clearly when current user context alone exceeds the budget.

**Acceptance:** Current request and system instruction always retained; deterministic history omission; UI displays a trimming notice.

**Tests:** Boundary budgets, long code, multilingual text, huge latest turn, tool-result compatibility, provider failure.

**Dependencies:** CM-P2; Section 07 token behaviour.

### CM-P4 — Conversation controls and transparency

**Priority:** P1 · **Decision:** ADOPT · **Complexity:** Low–Medium

**Goal:** Make history use visible and manageable.

**Tasks**

- New Chat UI, session indicator and “history included” status.
- Show trimming/cancellation/error status for affected messages.
- Make context attachments visible and removable before sending.
- Document clear user expectations for memory loss on reload.

**Acceptance:** User can tell what will be sent and whether older turns were omitted.

**Tests:** State changes, accessibility basics, long conversations, secret-free status messages.

**Dependencies:** Sections 01 and 02; CM-P1–P3.

### CM-P5 — Privacy and retention policy gates

**Priority:** P1 · **Decision:** ADOPT · **Complexity:** Low–Medium for MVP

**Goal:** Verify memory behaviour meets on-premises confidentiality requirements.

**Tasks**

- Review extension/backend logs and debug output for accidental message storage.
- Test separation across New Chat, workspaces and eventual user identities.
- Confirm whether internal shared-server processing of selected history is authorized.
- Document exact retention default: ephemeral in extension, no backend transcript store.

**Acceptance:** No prompt text, code or reply is logged by default; privacy requirements and unresolved approvals are recorded.

**Tests:** No-body logging, cross-session isolation, explicit attachment use, unauthorized persistence detection.

**Dependencies:** Section 08 (Security & Governance); Section 09 (Operations).

### CM-P6 — Optional saved conversations (future gate)

**Priority:** P2 · **Decision:** EVALUATE · **Complexity:** Medium–High

**Trigger:** User demand **and** written owner approval for storage policy under G-PERSIST.

**Possible tasks**

- Select a suitable extension-owned storage mechanism and retention policy.
- Define migration/versioning, encryption expectations and access control.
- Implement browse, reopen, delete and clear-all behaviour.
- Define how persisted attachments are represented without silently re-reading files.

**Acceptance:** Opt-in storage can be enabled/disabled, restored and deleted according to a documented policy; disabled mode creates no intentional transcript file.

**Tests:** Persistence cycle, crashes, upgrades, deletion, permissions, cross-workspace boundaries.

**Dependencies:** Owner governance decision; CM-P5.

### CM-P7 — Advanced memory research (not committed)

**Priority:** P3 · **Decision:** WATCH / AVOID by default

Evaluate pinned summaries or long-session summarisation only after measured context pressure exists. Do not add embeddings, vector databases, cross-project recall or autonomous memory creation without evidence, threat modelling and governance approval.

---

## 7. Priorities and Delivery Order

| Feature | Priority | Decision | Earliest sensible milestone | Why |
|---|---|---|---|---|
| Message and session contract | P0 | ADOPT | CM-P0 | Prevents inconsistent state. |
| Active in-memory transcript | P0 | ADOPT | CM-P1 | Basic conversation state. |
| Backend history support | P0 | ADOPT | CM-P2 | Makes follow-ups meaningful. |
| Token-budget trimming | P0 | ADOPT | CM-P3 | Prevents oversized requests. |
| New Chat and visible history status | P1 | ADOPT | CM-P4 | User control and honest UX. |
| Privacy/retention verification | P1 | ADOPT | CM-P5, ongoing | Protects confidential code. |
| Local saved conversations | P2 | EVALUATE | CM-P6, after approval | Useful but increases data risk. |
| Semantic/long-term memory | P3 | AVOID for now | CM-P7 | No proven need. |

**Recommended first implementation slice:** CM-P0 + a minimal CM-P1/CM-P2 integration test, after Section 04 has an agreed in-flight/streaming protocol. Do not implement all seven phases at once.

---

## 8. Security Threats and Controls

| Threat | Risk | Required control | Verification |
|---|---|---|---|
| Old history from another chat included | Confidentiality / incorrect answer | Session ID isolation and New Chat reset | Cross-session test |
| Backend accepts caller-supplied system role | Instruction hierarchy bypass | Reject or normalize untrusted roles | Schema and prompt tests |
| Older file attachment silently re-sent | Unintended code disclosure | Explicit per-turn attachment rules | Request payload test |
| History exceeds model window | Failures / lost instructions | Deterministic budgeting with notice | Long-history tests |
| Cancelled response treated as complete | Incorrect future context | Status-aware transcript inclusion | Abort and retry tests |
| Prompts stored in logs | Confidentiality breach | No-body logging and test | Capture logs in tests |
| Future saved conversations leaked by backup | Sensitive code exposure | Governance and storage controls before opt-in | Policy review and storage tests |
| Prompt injection carried in transcript | Untrusted content influencing model | Separate trusted system instructions from history and code | Adversarial prompt tests |
| Remote backend used without appropriate security | Network interception / unauthorized processing | Section 08 auth/TLS gate before non-loopback | Deployment security test |
| Huge session causes UI memory/performance issues | Availability | Configurable bounded transcript and clear UX | Stress tests |

### 8.1 Hard constraints

- Never use the history feature to grant file or shell permissions.
- Never equate a conversation ID with authentication.
- Never let the backend read arbitrary developer local paths.
- Never silently persist or sync code-containing transcripts.
- Never assume redaction by filename can detect every secret.
- Never disable host/URL restrictions to support remote deployment without auth, TLS, tests and explicit owner approval under G-REMOTE.

---

## 9. Test Strategy

### 9.1 Unit tests — extension

- Message state transitions (pending → streaming → completed/cancelled/failed).
- One in-flight request per active session.
- New Chat clears both UI and submitted history.
- Late/stale responses ignored.
- Transcript ordering under hidden webview/reopen scenarios.
- No accidental duplication when a reply arrives in chunks.

### 9.2 Unit tests — backend

- Validated history roles, sizes, order and count.
- Prompt always begins with trusted system instruction.
- Newest user turn is retained with budget trimming.
- Oldest completed turns are excluded deterministically.
- No partial/cancelled response enters history unless a deliberate policy says so.
- Existing single-turn requests still produce valid model payloads.

### 9.3 Integration tests

- Two-turn question where follow-up requires prior answer.
- Follow-up after history trim, with a visible “older turns omitted” indicator.
- New Chat immediately after a long streaming response begins.
- Backend error followed by retry; no duplicated assistant turn.
- A user-selected file is included once and is not silently re-read later.
- Large history rejection produces a typed, user-readable error.

### 9.4 Security and privacy tests

- Prove request/response bodies do not appear in default logs.
- Attempt to inject `system` role through user-provided history.
- Attempt to reference a previous conversation ID; confirm no server-side lookup or leakage.
- Check that files outside workspace remain inaccessible through history payload construction.
- If persistence is ever added, test opt-out, deletion, retention and file permissions.

### 9.5 Manual acceptance scenarios

1. Ask the model to explain a selected function. Ask: “Which line would you change, and why?” Confirm relevant prior text reaches the model.
2. Start New Chat and ask “What function were we discussing?” Confirm no prior transcript is sent.
3. Accumulate many turns. Confirm the system reports when it omits older history.
4. Stop a streamed reply. Confirm UI marks it incomplete and excludes it from the next history payload.
5. Attach a permitted file on one turn, then ask a new question without reattaching it. Confirm any file content sent is governed by explicit history/context policy.
6. Restart VS Code. Confirm memory is not claimed to persist in the default mode.

**Verification rule:** Never report tests as passing unless executed. Record command, environment, result and known omissions in the project's normal verification record.

---

## 10. Operational Metrics (Without Logging Code)

| Metric | Purpose | Privacy requirement |
|---|---|---|
| Requests with history (%) | Adoption of multi-turn | No content logged |
| Prior turns accepted / trimmed | Context budget effectiveness | Counts only |
| Prompt token count | Latency and sizing | Numeric only |
| Time to first token | Perceived responsiveness | Timing only |
| Total response latency | Performance | Timing only |
| Cancellation and mid-stream error rate | Reliability | Error category only |
| Context-budget rejections | UX/limit tuning | Reason code only |
| Client memory usage in long chats | Stability | Aggregate diagnostics only |

These are prospective metrics, not implemented measurements. Instrumentation belongs mainly to Section 09 and must comply with Section 08.

---

## 11. Dependencies on the Other Eight Architecture Sections

| Section | Dependency |
|---|---|
| 01 — User Interface | Message list, New Chat, status, history included/trimmed indicators. |
| 02 — Workspace & Context | Explicit attachments, code-context provenance, privacy rules. |
| 04 — API & Communication | Request schema, streaming events, cancellation, correlation IDs, backward compatibility. |
| 05 — Agent Orchestration | Later structured agent steps, but not required in MVP. |
| 06 — Tools & Code Editing | Later tool outputs and edit approvals must not be flattened into trusted history. |
| 07 — Model & Inference | Token counting, provider-specific context window, multi-turn message support. |
| 08 — Security & Governance | Storage approval, retention policy, internal-server confidentiality and auth. |
| 09 — Operations & Reliability | Non-sensitive metrics, CI, error handling, performance measurements. |

---

## 12. Decision Register

| ID | Decision | Status | Reason / condition |
|---|---|---|---|
| CM-D01 | Transcript lives in extension memory by default | **ADOPT (proposed)** | Fits stateless backend; limits retention. |
| CM-D02 | Backend remains stateless | **ADOPT (proposed)** | Simpler scaling, reduced central data retention. |
| CM-D03 | Include prior turns explicitly in each request | **ADOPT (proposed)** | Deterministic and inspectable. |
| CM-D04 | Preserve full visible transcript when input is trimmed | **ADOPT (proposed)** | Honest UI and better user control. |
| CM-D05 | No persistence by default | **ADOPT (proposed)** | Confidentiality-first. |
| CM-D06 | Optional local persistence | **EVALUATE** | Requires owner retention/security approval under G-PERSIST; organizational approval is additional only for proposed RISE adoption. |
| CM-D07 | Automatic semantic memory / vector DB | **AVOID now** | No demonstrated need. |
| CM-D08 | User-selectable per-turn history controls | **WATCH** | Add if transparency requires it. |
| CM-D09 | LLM conversation summaries | **WATCH** | Evaluate only after token-cost data and quality tests. |
| CM-D10 | No new framework or database for MVP | **ADOPT (proposed)** | Smallest measurable solution. |

---

## 13. Conditional future RISE adoption questions

This subsection applies only if the owner proposes this personal project for RISE adoption; it is not a prerequisite for ordinary personal development. The project’s existing technical safety gates remain mandatory.

These are **not blockers** for an ephemeral local prototype, but matter before shared-server rollout or persistence:

1. May selected source code and prior conversation text be sent to a RISE-managed shared inference server?
2. Are prompts, assistant replies or code excerpts allowed in any operational logs? If yes, with what retention and access rules?
3. Must conversations survive VS Code restart, and if so, may they be stored locally?
4. Are different project/workspace histories required to be strictly isolated?
5. Which identity and session model will apply to multi-user access?
6. What data deletion and audit requirements apply under RISE policy?
7. Which model/context window will be approved for production?
8. Are Remote-SSH, dev containers, Windows and Linux hosts in scope?

Do not invent RISE answers. Track them as decisions when confirmed.

---

## 14. Definition of Done — Section 03 MVP

The initial Conversation & Memory capability is complete only when **all** of these are verified:

- [ ] Conversation/session model and API contract documented.
- [ ] Active in-memory transcript implemented in the extension.
- [ ] History is sent explicitly to the stateless backend.
- [ ] Multi-turn model message construction is tested.
- [ ] New Chat clears the model-visible history and ignores stale responses.
- [ ] Context window is bounded with deterministic, disclosed trimming.
- [ ] Streaming/cancellation states do not corrupt future history.
- [ ] No automatic persistence or cloud synchronisation is introduced.
- [ ] Logs exclude prompts, code, transcripts and secrets by default.
- [ ] Existing `/v1/chat` single-turn behaviour remains compatible or has a documented migration.
- [ ] Automated tests cover critical happy paths, failures and privacy controls.
- [ ] A real Ollama manual test demonstrates a genuine follow-up using prior turns.
- [ ] Results, limitations and owner policy decisions and conditional future RISE adoption questions are documented.

---

## 15. Immediate Next Action

**Historical recommendation:** this old CM-P0-first instruction does not authorize or reschedule work. Streaming/Stop are implemented and MS-01 is closed; proposed team conversation work follows §18 and T05/T12, with T01 contract freeze and separate GO. The original November 16 no-streaming observations in §2 remain historical only.

**Recommendation:** **ADOPT CM-P0** as the first Section 03 work item **after** confirming the current streaming/cancellation API plan from Section 04. It is a bounded design-and-test task, not permission to build persistence, agents, a vector database or autonomous memory.

**Suggested implementation brief for a later ticket:**

> Define the conversation session lifecycle and backward-compatible multi-turn history request schema. Preserve the existing stateless FastAPI backend, extension-owned workspace permissions, and local-only inference. Include explicit handling for cancelled or failed replies, New Chat, session correlation and context-budget limits. Write tests before enabling history in the UI. Do not add persistence or new frameworks.

**Final principle:** Conversation memory means **controlled reuse of previous messages**, not unrestricted access to earlier files or permanent storage of confidential data.
