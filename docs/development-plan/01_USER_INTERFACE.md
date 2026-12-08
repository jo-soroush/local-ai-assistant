# RISE Local AI Coding Assistant
## Section 01 — User Interface Development Plan

**Document type:** Product subsystem specification and phased development plan\
**Baseline:** RISE nine-subsystem architecture, v1.0 (proposed); audited source commit `97a3bf6`\
**Section:** 1 of 9 — User Interface (VS Code Extension)\
**Status:** Supporting section of the owner-adopted working roadmap; individual work requires owner authorization\
**Date:** 2026-11-16\
**Implementation:** Not started by this document

---

**Project authority.** This is the owner’s independent personal Local AI Coding Assistant, distinct from the separate Personal AI Coding Agent project. The owner-adopted [Master Plan](00_MASTER_PLAN.md) governs the working roadmap; CI is mandatory for V1 completion. RISE is not the owner or sponsor. RISE-specific infrastructure, policy and organizational approvals apply only to a proposed future RISE adoption, not ordinary personal development. Existing branding is retained; technical safety gates and individual task authorization remain required.

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27).

## RISE team integration applicability — draft

**Historical/current applicability.** Original 2026-11-16 source assessments, examples and diagrams below are historical, not fresh verification. Streaming/Stop and the bounded [C07 contract](../tasks/C07_TASK_CONTRACT.md) were completed under [owner-approved MS-01 closure, 2026-11-27](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27); G01–G11 remain **UNVERIFIED** mandatory MS-11/V1 checks. The owner-adopted personal roadmap remains distinct from proposed §18: **DRAFT / NOT OWNER-ACCEPTED**, team governance inactive, all 30 cards **PLANNED / NOT AUTHORIZED**. Team interfaces remain proposed pending owner acceptance, T01 freeze and separate card GO; no organizational adoption, infrastructure access or deployment permission is inferred. Historical sequencing does not waive applicable security controls or acceptance criteria.

**PLANNED / NOT AUTHORIZED.** The owner requests team development by John, Sahar and Philip. [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) is the single proposed successor delivery/sequence; [team API v1](../contracts/RISE_TEAM_API_V1.md) owns shared interface details. Current proposed cards: [T05](../tasks/team/RISE-T05.md) · [T09](../tasks/team/RISE-T09.md) · [T18](../tasks/team/RISE-T18.md) · [T20](../tasks/team/RISE-T20.md) · [T22](../tasks/team/RISE-T22.md).

Sessions/New Chat, credential/project status, visible read-only agent steps/results, native diff and explicit manual Apply/Reject/Undo. Webview remains text-only and unprivileged; agent UI does not wait for completed editing.

The final test policy permits existing mocks/FakeProvider, real local-model development tests and actual RISE verification; no mock/local PASS establishes RISE compatibility. Assignments rotate per card, with separate human reviewer, independent Claude review and owner acceptance. None of those future reviews/acceptances is claimed here. The personal-project origin, source-only observations and older future work packages below remain historical input; their conflicting future order/scope is explicitly reconciled by §18, not a second active sequence. MS-00/MS-01 and G01–G11 remain as recorded.

## 1. Purpose and scope

Build a clear, safe, responsive user interface for the RISE Local AI Coding Assistant **inside Visual Studio Code**. Users should be able to chat with a locally hosted model, understand exactly what workspace context is shared, follow long-running operations, review suggested code changes, and approve or reject every write.

This document specifies the **UI subsystem**, not the entire AI system. Features requiring new backend or tool capabilities are identified as **dependencies**, not assumed to exist. The UI must work with the existing architecture:

```text
Developer computer                                  owner-authorized local/on-premises infrastructure (future)
┌───────────────────────────────────────┐           ┌───────────────────────────────────┐
│ VS Code Extension                     │           │ FastAPI Backend                   │
│  - Webview UI                         │  HTTPS    │  - Request validation             │
│  - Extension host                     ├──────────►│  - Prompts / provider interface   │
│  - Workspace access and approvals     │           │  - Streaming / request handling   │
└───────────────────────────────────────┘           └─────────────────┬─────────────────┘
                                                                    │
                                                                    ▼
                                                        Internal Ollama / local LLM
```

**Current prototype:** All components communicate over loopback on a development machine. Networked deployment is **not yet implemented**. This future diagram must not be mistaken for a deployed topology.

### Design principles

1. **Local-first and on-premises:** No external AI endpoints, telemetry, hosted fonts, or cloud UI dependencies.
2. **Explicit context:** No silent collection of broad workspace content.
3. **Human control:** Suggestions are not actions; edits require preview and affirmative approval.
4. **Extension owns workspace access:** Backend receives permitted content, never an arbitrary local file path to read or write.
5. **Progressive complexity:** Start with a usable chat panel; reveal advanced actions when needed.
6. **Compatibility:** Preserve the existing `/v1/chat` behavior while introducing newer capabilities.
7. **Accessible and testable:** Keyboard navigation, themes, safe text rendering, and deterministic UI states.
8. **Minimal architecture:** Reuse the existing TypeScript extension and webview; do not introduce React, new frameworks, a database, or multiple panels without evidence of need.

---

## 2. Historical planning baseline — evidence and limits

**Source-table applicability:** the following non-streaming, no-Stop and overlapping-send observations describe the 2026-11-16 source snapshot, not the current prototype. C07 subsequently implemented bounded streaming, Stop and per-view request lifecycle protection; [verification §11](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) records closure and its limits, not completion of every UI package or GUI check.

The latest read-only Claude Code architecture audit reports the following. **This is source inspection, not proof from a live test run.** Recheck against the working branch before implementation.

| Area | Current behavior | State | Evidence from audit |
|---|---|---|---|
| Entry point | Activity Bar chat view and a command | Implemented | `vscode-extension/src/extension.ts`, `package.json` |
| Chat | User sends a message and receives one complete response | Implemented | `webview.ts:78–84`, `extension.ts:166`, `client.ts:74–95` |
| Reply rendering | Text is appended after complete API response | Implemented | `webview.ts:75` |
| Editor context | Opt-in checkbox includes active selection or file | Implemented | `context.ts:87` |
| Attached file | Explicit user selection; file reread and checked | Implemented | `extension.ts:201–215`, `workspace.ts:304` |
| Workspace search/read | User-driven, protected by path and file checks | Implemented | `workspace.ts:112–250, 257+` |
| CSP | Nonce-based webview Content Security Policy | Implemented | `webview.ts:6` |
| Delivery when hidden | Extension outbox handles a hidden webview | Implemented | `view.ts:38` |
| Error responses | Typed backend errors and request IDs | Partly implemented as UI experience | `main.py:42–48`; UI handling requires inspection |
| Streaming | Backend returns whole response, no tokens during generation | Missing | `ollama.py:77`, `client.ts:95` |
| Stop/cancel | Only timeout-based signal, no user Stop | Missing | `client.ts:70` |
| In-flight guard | Multiple sends can overlap | Missing | `webview.ts:78–84` |
| Conversation history | Stateless server; no prior conversation turns | Missing | `prompt.py:30,40` |
| Code edits/diff/approval | No write implementation yet | Missing by design | Audit sections 3 and 6 |
| Agent activity | No model-driven tool loop | Missing | Audit capability analysis |
| Remote server status/auth | Loopback-only, no authentication or TLS | Missing | `config.py`, `client.ts`, `main.py` |
| Accessibility and complete GUI tests | Not established | Unverified | No GUI test in audit |

**Important distinction:** Some existing file-security controls are already substantial. The UI roadmap must reuse them rather than duplicate or weaken them. The audit notes residual risks, including secrets embedded in otherwise permitted files; do not claim the existing filters catch all secrets.

---

## 3. Seven UI subareas and functional specifications

### UI-1. Chat interface

**Purpose:** A predictable conversation experience, including slow local-model responses.

**Required capabilities**

- Message composer with Send, keyboard shortcut, and multiline text support.
- Clearly differentiated user, assistant, and non-chat system/error messages.
- Show a **Thinking/Generating** state immediately after Send.
- Display response tokens incrementally when streaming is available.
- Stop button for an active response, with explicit **Stopped** label for partial output.
- Disable or safely reject a second Send during an active request in v1; do not interleave replies.
- New chat action when conversation sessions are implemented; explain that it clears the current session.
- Conversation history within the current session once the backend contract supports prior messages; no persistence by default.
- Copy assistant message and copy code blocks (later UX enhancement).
- Use safe text handling; do not insert untrusted model text via unsanitized `innerHTML`.

**States:** `idle → sending → streaming → completed`, plus `canceling → stopped`, `error`, and `disconnected`. Every request has a stable ID and cannot overwrite another request's UI.

**Not required in the first milestone:** Markdown rendering engine, persisted chat history, chat search, or multiple concurrent threads.

### UI-2. Code context controls

**Purpose:** Make sharing code deliberate and visible.

**Required capabilities**

- Explicit Editor Context toggle (already exists).
- Show whether a selection or full active file will be attached, and identify the path and approximate size/line span **before Send**.
- Explicit Attach Workspace File action (already exists); display each attachment as a removable item.
- Remove attachment / disable editor context before transmission.
- Explain when a file is excluded: outside workspace, protected path, oversized, binary, unreadable, or changed since selection.
- Show **exactly which context items were sent** per request, without displaying sensitive content automatically.
- Revalidate and reread attachments at Send; never trust an old file preview or path.
- Preserve existing workspace containment, symlink, size, private-key and race defenses.
- Add content search / model-initiated context only if later tool evaluation supports it, with explicit visibility and policy checks.

**Not required initially:** Automatic broad indexing, embeddings, RAG, or indiscriminate inclusion of open tabs.

### UI-3. Agent activity

**Purpose:** Make future multi-step AI actions observable, understandable, and interruptible.

**Required capabilities when Agent mode exists**

- Activity feed displaying plan/step, requested tool, target and outcome.
- Each tool call shows `proposed`, `awaiting permission` (if applicable), `running`, `succeeded`, `failed`, or `canceled`.
- Clearly distinguish what the model **suggested** from what the extension **actually executed**.
- Bounded step counter (e.g., `2 of 5`) driven by actual limits, not decorative UI.
- Stop the sequence and show what completed before cancellation.
- For sensitive actions, require a separate user approval; **never infer approval from chat wording**.
- Activity and files involved must remain within the VS Code context, not exposed through external analytics.

**Dependency:** Model tool-calling reliability and a bounded agent loop are not established. Build this UI **after** a successful tool-calling evaluation; avoid an empty Agent tab in early releases.

### UI-4. Code review and approval

**Purpose:** Let users inspect, approve, and safely apply model-proposed edits.

**Required capabilities**

- User explicitly selects the target file/selection; the model cannot select arbitrary write destinations.
- The extension validates that targets are permitted workspace files before displaying a proposal.
- Use the **native VS Code diff editor** (`vscode.diff`) to display original vs proposed content.
- Explicit **Apply** and **Reject** actions; default is no write.
- Bind approval to the exact file path, original content hash/version, and proposed content.
- Recheck content/hash immediately before apply; if changed, refuse and request regeneration (no silent merge).
- Apply through VS Code `WorkspaceEdit`, with undo support, not server-side filesystem writes.
- Display what will change and show clear applied/rejected/conflict outcomes.
- On malformed output, show a non-destructive error or plain-text suggestion; never rewrite the whole file as fallback.
- Support one-file edits first; multi-file changes and selective hunk approval are later work.

**Security requirement:** No `auto_apply`, model-controlled shell, hidden writes, or automatic Git commits.

### UI-5. Model and settings

**Purpose:** Expose only necessary configuration and truthful operational details.

**Required capabilities**

- Show backend reachable/unreachable and the model name returned by `/v1/model-info`.
- Use existing VS Code Settings for backend address and request timeout, avoiding a second custom settings system.
- Make connection errors distinguishable from model-not-installed, model-busy, and request-timeout errors when the backend supports those distinctions.
- For future remote deployment, support HTTPS endpoint settings and credential storage via **VS Code SecretStorage**, subject to owner-approved network/auth policy.
- Never display, log, or inject credentials into webview content.
- A selectable model list is **optional** and must be driven by actual approved server capabilities, not a UI-only dropdown.

**Not required initially:** Dynamic model switching, cloud providers, or a model marketplace.

### UI-6. Status and notifications

**Purpose:** Tell users whether something is working and what action to take when it is not.

**Required capabilities**

- Clear connection/model readiness state (`ready`, `unavailable`, `not configured`, `error`).
- Show `Sending`, `Generating`, `Stopping`, `Stopped`, and `Done` states attached to the current request.
- Display elapsed time optionally; do not fake completion when a timer expires.
- Display backend request IDs in diagnostic details, not as noise in ordinary chat.
- Distinguish timeouts, aborts, and model failures.
- Show errors within the chat context with concise actionable wording.
- Keep prompt text, source code, attached content and credentials out of diagnostic logs by default.
- Allow users to retry a failed request manually once the state returns to idle (do not auto-retry writes).

**Possible later metric:** Time to first visible token, request duration, user-initiated cancellations.

### UI-7. Usability and accessibility

**Purpose:** Fit VS Code conventions and remain usable under different conditions.

**Required capabilities**

- Respect VS Code light, dark, and high-contrast theme colors; avoid hard-coded theme palettes.
- Keyboard-only navigation, visible focus, meaningful control labels and accessible statuses.
- Announce new response state to assistive technologies without announcing every token individually.
- Support narrow sidebar layouts and resized webview panes.
- Clear button labels and confirmation language; no obscure icon-only actions for high-risk behavior.
- Avoid modal browser APIs in webview (`alert`, `prompt`, `confirm`) for core workflows.
- Confirm that the message composer remains usable with long prompts and large responses.
- Test all core paths on macOS first; Windows/Linux and Remote-SSH/dev-container behavior require explicit validation before claiming support.

---

## 4. Shared UI contracts and boundaries

| Boundary | UI / Extension host responsibility | Backend responsibility |
|---|---|---|
| Chat | Collect input, render messages, manage active request | Validate input, build prompt, return model output |
| Streaming | Parse events, render tokens, request cancellation | Produce versioned events, propagate cancellation to LLM |
| Context | Select, authorize, read and send permitted workspace content | Treat submitted content as data; never read client file paths |
| Conversation | Hold local session transcript and opt-in context | Accept validated previous turns, enforce context/token limits |
| Tools | Enforce local allowlists and report tool results | Propose bounded tool calls, no direct local file access |
| Edits | Validate targets, show diff, get approval, apply via VS Code | Generate structured edit proposals only |
| Network/Auth | Configure approved endpoint; secure token storage | Authenticate, authorize, enforce approved transport/policies |
| Diagnostics | Display actionable errors; avoid leaking secrets | Return typed errors/request IDs; privacy-safe logs |

**Historical streaming proposal (2026-11-16; superseded for bounded C07 by the [frozen contract](../tasks/C07_TASK_CONTRACT.md)):** Prefer a small versioned SSE contract with events such as `token`, `done`, `error`, and a request ID. Define exact framing, ordering, disconnect behavior and compatibility before coding. Future event types may include `tool_call` and `edit_proposal`, but do not implement them in the first milestone.

---

## 5. Phased implementation plan

**Historical section packages.** UI-P0–UI-P6 and their original dependency/priority labels are retained as planning history, not a second active roadmap or implementation GO. Proposed team scheduling uses [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) and T05, T09, T18, T20 and T22 (linked above), with separate owner authorization and the existing acceptance/security gates. Recorded MS-00/MS-01 completion is not reopened, and unrelated packages are not declared complete.

These are **UI-specific work packages**, coordinated with the wider project roadmap. Phases are sequential where dependencies matter; infrastructure/security work may proceed in parallel once the owner approves the applicable policy.

### UI-P0 — Baseline validation and UI state contract

**MS-00 reconciliation:** Baseline chat/context/attachment/failure observations and existing suite results are COMPLETE in the MS-00 record. The bounded C07 request-lifecycle/SSE contract and Streaming/Stop implementation are now owner-accepted under MS-01 (verification §6); broader UI-P0/UI-P1 work is not thereby marked complete.

**Goal:** Confirm the actual current UI behavior and define stable request states.

**Tasks**

1. Inspect `webview.ts`, `extension.ts`, `view.ts`, `client.ts`, `context.ts` and `workspace.ts` on the active branch.
2. Document current message types and typed error paths.
3. Define request lifecycle, active-request ID, UI busy state and message ownership.
4. Establish a small manual smoke-checklist for chat, editor context, attachment and failure cases.
5. Preserve existing read-only functionality and CSP.

**Dependencies:** None.\
**Acceptance:** Existing chat and attachments still function; all UI states and event/message contracts are documented.\
**Tests:** Existing TypeScript tests pass; baseline manual smoke test recorded.\
**Out of scope:** New visual design and feature additions.

### UI-P1 — Streaming, Stop and in-flight protection

**Goal:** Users see incremental responses and can interrupt generation.

**Tasks**

1. Add a stream-aware client with an abort controller and robust chunk/event parser.
2. Update host/webview message passing to relay partial tokens and final/error status.
3. Render incoming text incrementally with safe text APIs.
4. Show Stop only while active; disable Send or reject additional sends while busy.
5. Make canceled/partial replies visually distinct from completed replies.
6. Handle disconnect, error after partial tokens, idle timeout and reopening a hidden view.
7. Preserve old `/v1/chat` for compatibility.

**Cross-subsystem dependencies:** API & Communication; Model & Inference streaming and true upstream cancellation.\
**Acceptance:** First text appears before final completion; Stop promptly changes UI and verified backend behavior stops generation; no overlapping requests; errors after partial output are explicit.\
**Tests:** Split-chunk SSE parsing; `done`/`error`; user cancel; disconnect; hidden view; repeated Send; live Ollama stop check.\
**Out of scope:** History, Markdown renderer, agents and edits.

### UI-P2 — Context transparency and attachment controls

**Goal:** Users know exactly what code is included in each request.

**Tasks**

1. Add clear editor context indication: selected lines vs full file.
2. Show chosen file attachments with remove controls and concise rejection reasons.
3. Show a compact per-request context summary, derived from **what was actually sent**.
4. Ensure changes to toggle/attachments after Send do not retroactively change the in-flight request.
5. Keep existing file revalidation and deny rules; test UI feedback for blocked files.

**Dependencies:** Workspace & Context contracts; can overlap with other UI phases after P0.\
**Acceptance:** Every sent request has an accurate context summary; removed files are not sent; denied files never appear as successfully attached.\
**Tests:** Selection/full-file, changed file, blocked file, delete attachment, no-context requests and path sanitization.

### UI-P3 — Conversation session experience

**Goal:** Support useful follow-up questions in the same session.

**Tasks**

1. Maintain user/assistant turns in extension memory for one active session.
2. Show New Chat with a clear reset action.
3. Coordinate history transmission/trimming with backend context policy.
4. Make dropped/trimmed history visible to the user without exposing hidden content.
5. Do not persist prompt/history by default.

**Dependencies:** Conversation & Memory backend contract; UI-P1 preferred but not strictly required.\
**Acceptance:** Follow-up prompts can reference previous turns; New Chat resets session; over-budget handling is visible and safe.\
**Tests:** Multiple turns, reset, history limits, context toggles and cross-request ordering.\
**Out of scope:** Database, shared conversations and account syncing.

### UI-P4 — Safe edit proposal and native diff approval

**Goal:** Deliver controlled, Codex-like change proposals without autonomous writes.

**Tasks**

1. Add an explicit **Propose Edit** action for a selected, permitted target.
2. Parse structured proposals through validated extension-host code.
3. Display original/proposed content in VS Code's native diff editor.
4. Provide Apply and Reject, with no default approval.
5. Recheck target, version, and hash immediately before `WorkspaceEdit`.
6. Handle conflict, rejected change, malformed output and failed apply without data loss.
7. Show applied status and preserve Undo.

**Dependencies:** Tools & Code Editing, workspace write policy and backend proposal schema.\
**Acceptance:** Rejected edits leave workspace unchanged; stale edits fail closed; approved changes affect only target files and are undoable.\
**Tests:** Permitted file, protected file, outside-root path, symlink, stale hash, unsaved changes, malformed model output, cancel/reject, successful apply.\
**Out of scope:** Auto-apply, multi-file edit, Git commits, terminal execution.

### UI-P5 — Model, connection and diagnostic UX

**Goal:** Make operational state understandable without weakening local security.

**Tasks**

1. Display the current approved backend/model and a meaningful connectivity indicator.
2. Provide error messages for backend unavailable, model unavailable, timeout, malformed response and unauthorized access (when remote support exists).
3. Keep settings in VS Code; avoid embedding credentials in webview HTML or messages.
4. Improve accessibility, theme fidelity and narrow-view behavior.
5. Consider privacy-safe response timing indicators only after measuring usefulness.

**Dependencies:** API error contract; future auth/TLS choices when remote.\
**Acceptance:** Every important failure maps to a clear state and recovery action; sensitive data never appears in UI diagnostics.\
**Tests:** Backend offline, model offline, auth denied, bad URL, narrow width, keyboard/high contrast.

### UI-P6 — Agent activity and permissions (conditional)

**Goal:** Provide transparency and control for bounded autonomous workflows **only if** model tool calling is reliable enough.

**Go/no-go prerequisite:** Complete a read-only tool-calling evaluation with the chosen owner-approved model and agree on acceptable accuracy and failure behavior.

**Tasks after approval**

1. Add a small per-step activity view for model-proposed actions.
2. Present actual tool name, target, permission state, outcome and duration when available.
3. Permit only extension-side, policy-gated read/search tools initially.
4. Limit steps; provide Stop and an explicit final summary.
5. For future write tools, route all proposals through UI-P4 approval; never share a blanket approval state.

**Dependencies:** Agent Orchestration, tool protocol, cancellation, security policy.\
**Acceptance:** All model-initiated steps are visible and bounded; no unapproved write or shell operation can occur; canceled workflows stop further steps.\
**Tests:** Invalid tool args, denied target, step limit, prompt injection attempt, stop, partial failure.\
**Out of scope:** Full unattended autonomy, shell tools, auto-approval.

---

## 6. Priorities and dependency map

| Work package | Priority | Relative order | Why |
|---|---|---|---|
| UI-P0 Baseline and state contract | P0 | First | Prevent mismatched assumptions and regressions |
| UI-P1 Streaming, Stop, in-flight | P0 | Next | Highest immediate perceived responsiveness and control |
| UI-P2 Context transparency | P1 | After P0; partly parallel | Makes existing sharing safer and clearer |
| UI-P3 Conversation sessions | P1 | After stable request flow | Enables useful follow-up interactions |
| UI-P4 Diff and approval | P1 | After validation contracts | Core coding assistant value with controlled risk |
| UI-P5 Model/status/accessibility | P1/P2 | Incrementally | Operational clarity and usability |
| UI-P6 Agent activity | Conditional P2 | Only after model evaluation | Avoid premature Agent complexity |

**Cross-project rule:** Remote API exposure is blocked until Authentication, TLS and approved endpoint/network policy are ready. It is a release gate, not just a later UI polish task.

```mermaid
flowchart TD
    P0[UI-P0 Baseline and state model] --> P1[UI-P1 Streaming and Stop]
    P0 --> P2[UI-P2 Context transparency]
    P1 --> P3[UI-P3 Conversation sessions]
    P2 --> P4[UI-P4 Diff and approval]
    P1 --> P4
    P0 --> P5[UI-P5 Status and accessibility]
    P1 --> EVAL{Local-model tool-calling evaluation passes?}
    P3 --> EVAL
    EVAL -->|Yes| P6[UI-P6 Agent activity]
    EVAL -->|No| WAIT[Keep assistant read-only or approval-based]
```

**Note:** This is a dependency model, not a fixed calendar. Reorder UI-P2/P3/P4 only when scope, risk, and owner priorities justify it.

---

## 7. UI states and key interaction scenarios

### A. Ordinary chat

1. User types in the webview.
2. User decides whether to include editor context and/or attachments.
3. Extension validates and snapshots the request and shows the exact context summary.
4. Send initiates one request and disables a second send.
5. UI displays progress and, later, stream tokens.
6. Completion ends in `done`, `stopped` or `error` with an unambiguous status.

### B. User stops generation

1. User presses Stop during streaming.
2. Webview sends a cancel signal for the active request ID.
3. Extension aborts the HTTP request; Backend cancels the Ollama upstream operation where supported.
4. Partial text remains visibly marked **Stopped**; the UI becomes ready for another request.
5. Actual cessation of model compute must be verified in live testing; do not infer it from a changed button state.

### C. User requests a code edit (future)

1. User selects an allowed file or selection and chooses Propose Edit.
2. Backend returns a structured proposal, **not a write instruction**.
3. Extension checks target path, content version/hash, file restrictions and proposal validity.
4. User views the native diff.
5. Reject → nothing changes. Apply → revalidate everything and use `WorkspaceEdit`.
6. Changed file or invalid proposal → refuse safely.

### D. Future Agent step (conditional)

**Historical example:** `search_files` below names the existing user-driven filename helper. Proposed Agent calls use canonical `list_files`, `read_file` and `search_content` under the [protected tool contract](../contracts/RISE_TEAM_API_V1.md#protected-tool-contract); the old helper is not automatically exposed to the model. The Extension Host owns the proposed loop and validation.

1. Backend proposes `search_files` or `read_file` with arguments.
2. Extension checks local tool policy and displays the operation.
3. Extension performs only allowed steps, returns bounded results, and records visible status.
4. Tool failure or user cancellation stops/limits the loop safely.

---

## 8. Acceptance checklist for Section 01

Use this for eventual sign-off. **Unchecked items are planned, not completed.**

### Baseline

- [ ] Current source and UI behavior reviewed on the active branch.
- [ ] Existing chat, editor context and attachments pass regression tests.
- [ ] Request states and event contract documented.

### Chat and control

- [ ] First response text appears before completion when model streaming is enabled.
- [ ] Stop works visibly and upstream generation cancellation is confirmed in a live test.
- [ ] Only one request per chat view can be active in v1.
- [ ] Error after partial response does not look like success.
- [ ] UI safely handles hidden view, long replies and disconnection.

### Context

- [ ] User sees an accurate summary of context actually sent.
- [ ] Attachments can be removed before Send.
- [ ] Blocked, changed and unsafe files produce clear refusal messages.
- [ ] Existing path containment and secret-name protections remain effective.

### Conversations

- [ ] Follow-up questions receive prior permitted turns within limits.
- [ ] New Chat resets session state.
- [ ] History is not persisted or logged by default.

### Edits

- [ ] Native diff accurately reflects the proposed change.
- [ ] No file changes without explicit approval.
- [ ] Apply rejects stale, protected or out-of-workspace targets.
- [ ] Successful apply is undoable; reject is non-destructive.

### Settings, accessibility and security

- [ ] Backend/model status and errors are actionable.
- [ ] UI respects VS Code themes and keyboard navigation.
- [ ] No external fonts, telemetry, or cloud AI resources.
- [ ] Webview scripts use CSP and model output is rendered safely.
- [ ] No auth tokens, secrets, code or prompt content are logged.
- [ ] Remote deployment remains disabled until the owner opens G-REMOTE after auth/TLS/network tests; RISE approval is additionally required only for future RISE adoption.

### Conditional Agent UI

- [ ] Model tool-calling evaluation passed agreed thresholds before implementation.
- [ ] Every tool action is visible, limited and checked by extension policy.
- [ ] User Stop halts new steps; writes always require separate approval.

---

## 9. Testing and quality strategy

**Unit tests**
- Webview state machine, busy/Stop handling and safe rendering.
- Client SSE parser: split boundaries, incomplete frames, repeated events, mid-stream errors and abort.
- Extension message handling and request correlation.
- Context chips/summaries: what was actually transmitted, not merely selected.
- Edit proposal validation and hash/version/permissions checks.

**Integration tests**
- Webview ↔ extension host message flow.
- Extension client ↔ mock FastAPI streaming API.
- FastAPI ↔ mocked Ollama streaming and disconnect behavior (cross-subsystem).
- WorkspaceEdit approval/refusal paths.

**Manual tests**
- Real Ollama chat, long response and cancellation.
- Backend offline and model offline.
- Visible and hidden webview, narrow sidebar, light/dark/high-contrast themes.
- Keyboard-only interactions and screen-reader status behavior.
- macOS first; other platforms and remote extension hosts only when explicitly in scope.

**Evidence discipline:** Each milestone must report tests **actually run**, outcomes, known gaps and a reproducible manual verification procedure. A static audit alone is not a passing test.

---

## 10. Dependencies on other project subsystems

| Project section | UI dependency |
|---|---|
| 2. Workspace & Context | Secure read controls, context summaries, later write validation |
| 3. Conversation & Memory | Session transcript representation, token-budget and trim behavior |
| 4. API & Communication | SSE event contract, cancel semantics, request IDs, typed errors |
| 5. Agent Orchestration | Tool-call events, step limits and permission rules (conditional) |
| 6. Tools & Code Editing | Structured edit proposals, validation, native diff and apply contracts |
| 7. Model & Inference | Streaming support, abort propagation, model identity and capacity |
| 8. Security & Governance | Access policy, secret handling, permission model, auth/TLS for network deployment |
| 9. Operations & Reliability | Diagnostics, in-flight limits, tests, CI and observability |

The nine sections remain **logical responsibilities**, not nine network services. Many features stay inside the current VS Code Extension and FastAPI processes.

---

## 11. Open decisions for the project owner

Only decisions that affect this UI roadmap materially:

1. **Deployment topology:** Local-only prototype versus separate shared internal server; Remote-SSH/dev containers in scope?
2. **Network and identity:** Approved HTTPS/internal CA, authentication method and allowlisted hosts.
3. **Supported operating systems:** macOS only for prototype or Windows/Linux as release requirements?
4. **Context sharing policy:** Whether attaching code to the shared internal server counts as explicit consent; whether stronger secret/content scans are required.
5. **Approved inference models:** Model, version, capabilities and tool-calling reliability thresholds.
6. **Editing policy:** One-file-only first release, required approval granularity and audit requirements.
7. **Accessibility/release requirements:** Mandatory testing standard and supported VS Code versions.

Do **not** block loopback UI-P0/UI-P1 work on decisions needed only for remote deployment; do **not** expose the backend beyond loopback without the security approvals.

---

## 12. Explicit non-goals for this section

- Building RAG, embeddings, a vector database or automatic repository-wide indexing.
- Supporting external/cloud models or uploading confidential code to external services.
- Model-driven shell/terminal execution, unattended file modification or auto-approval.
- Creating a separate UI framework or a complex state-management dependency without evidence.
- Implementing server-side access to developer machine file paths.
- Assuming Agent mode or multi-user hosting is ready because UI elements exist.
- Treating code editing as safe before target validation, hash binding and approval work.

---

## 13. Immediate next action

**Current disposition:** bounded UI lifecycle/Streaming/Stop work in C07/MS-01 is owner-accepted on 2026-11-27; see verification §6 for evidence limits. Broader UI work and later milestones retain separate authorization.

**Historical implementation sequence (2026-11-16; retained, not a new instruction):**

1. Reuse the completed MS-00 baseline evidence; validate only affected behavior on an approved later branch and map webview/extension/client message types for the new lifecycle contract.
2. Freeze the minimal request lifecycle and SSE event specification.
3. Implement streaming plus cancellation across extension, API and Ollama adapter, preserving the old endpoint.
4. Run tests and a live local Ollama check before moving to history or edits.

**Definition of ready for implementation:** The team agrees on the active repository baseline, response event contract, Stop semantics, and the no-regression/security conditions above. This plan does not authorize any source changes.

---

## 14. Document control

**Source basis:** User-supplied Claude Code read-only architecture assessment from 2026-11-16, plus the team's nine-section product baseline and stated on-premises security constraint. The assessment reported inspecting source without running tests; all file/line references should be revalidated in the live repository.

**Next document:** Section 02 — Workspace & Context Development Plan, using the same outline after Section 01 has been reviewed.
