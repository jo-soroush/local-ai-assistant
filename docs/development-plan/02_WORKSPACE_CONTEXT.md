# RISE Local AI Coding Assistant
## Section 02 — Workspace & Context Development Plan

**Document ID:** RISE-PLAN-02\
**Status:** Proposed baseline — design and planning only\
**Version:** 1.0\
**Date:** 2026-11-16\
**Proposed repository path:** `docs/development-plan/02_WORKSPACE_CONTEXT.md`\
**Parent architecture:** Nine-subsystem RISE Local AI Coding Assistant baseline\
**Related plan:** `docs/development-plan/01_USER_INTERFACE.md`

> **Evidence statement:** This plan is grounded in the read-only Claude Code repository audit provided on 2026-11-16 and the team's stated local-first requirements. The audit did not execute tests, start the application, or validate Remote-SSH/dev-container behavior. “Implemented” below therefore means *identified in source*, not production-proven. Proposed features, limits, interfaces, and acceptance criteria are design decisions to validate, not claims about current code.

---

**Project authority.** This is the owner’s independent personal Local AI Coding Assistant, distinct from the separate Personal AI Coding Agent project. The owner-adopted [Master Plan](00_MASTER_PLAN.md) governs the working roadmap; CI is mandatory for V1 completion. RISE is not the owner or sponsor. RISE-specific infrastructure, policy and organizational approvals apply only to a proposed future RISE adoption, not ordinary personal development. Existing branding is retained; technical safety gates and individual task authorization remain required.

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27).

## RISE team integration applicability — draft

**Historical/current applicability.** Original 2026-11-16 source assessments, examples and diagrams below are historical, not fresh verification. Streaming/Stop and the bounded [C07 contract](../tasks/C07_TASK_CONTRACT.md) were completed under [owner-approved MS-01 closure, 2026-11-27](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27); G01–G11 remain **UNVERIFIED** mandatory MS-11/V1 checks. The owner-adopted personal roadmap remains distinct from proposed §18: **DRAFT / NOT OWNER-ACCEPTED**, team governance inactive, all 30 cards **PLANNED / NOT AUTHORIZED**. Team interfaces remain proposed pending owner acceptance, T01 freeze and separate card GO; no organizational adoption, infrastructure access or deployment permission is inferred. Historical sequencing does not waive applicable security controls or acceptance criteria.

**PLANNED / NOT AUTHORIZED.** The owner requests team development by John, Sahar and Philip. [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) is the single proposed successor delivery/sequence; [team API v1](../contracts/RISE_TEAM_API_V1.md) owns shared interface details. Current proposed cards: [T04](../tasks/team/RISE-T04.md) · [T13](../tasks/team/RISE-T13.md) · [T28](../tasks/team/RISE-T28.md).

Keep existing context/read guards. Add server-policy intersection, literal bounded search, project/account clearing and visible source/sharing semantics. CAP-18 is required for the proposed team release rather than optional B-1; no RAG or second read implementation.

The final test policy permits existing mocks/FakeProvider, real local-model development tests and actual RISE verification; no mock/local PASS establishes RISE compatibility. Assignments rotate per card, with separate human reviewer, independent Claude review and owner acceptance. None of those future reviews/acceptances is claimed here. The personal-project origin, source-only observations and older future work packages below remain historical input; their conflicting future order/scope is explicitly reconciled by §18, not a second active sequence. MS-00/MS-01 and G01–G11 remain as recorded.

## 1. Purpose and scope

Workspace & Context is the controlled bridge between a developer's code and the local AI model. It decides **what workspace information may be discovered, read, selected, minimized, packaged, sent, and shown to the user**.

**Product outcome:** A developer can confidently ask about their own code, attach specific files, find relevant project information, and see what is being shared. Future model-driven context requests must pass through the same client-side controls as user-driven requests.

**Architectural invariant:** The **VS Code Extension host** reads the developer's workspace, using VS Code workspace semantics and appropriate local/remote APIs. The FastAPI backend receives **only explicitly permitted content and metadata**; it must not resolve or open arbitrary paths from the developer's machine.

### Design principles

1. **Explicit, least-privilege sharing.** No silent upload of the entire repository, home directory, open tabs, or unrelated files.
2. **Extension-side enforcement.** The client-side context layer remains the authority for local workspace reads, not the LLM or backend.
3. **Source content is untrusted data.** Comments, README files, and retrieved snippets cannot override tool, approval, or privacy policy.
4. **Small, relevant context.** A useful excerpt with provenance is often better than a large automatic dump.
5. **Visible provenance and controls.** The user should know which content will be sent on each turn, including any automatically suggested additions.
6. **Safe failure.** Unclear file identity, malformed encoding, unresolved links, unauthorized path, budget overflow, or changed file must fail with a comprehensible explanation.
7. **Reuse current architecture.** Extend the existing TypeScript extension, Python/FastAPI contract, and provider abstraction; avoid premature RAG/vector infrastructure.
8. **Test the boundary, not just the happy path.** Path traversal, symlinks, races, Unicode, multi-root workspaces, remote extension hosts, and malicious repository content deserve explicit tests.

### In scope

- Workspace discovery and safe enumeration
- Secure file reads and user attachments
- Editor selection and active-document context
- File-name and bounded content search
- Relevance selection and provenance
- Context size/token budgeting
- Privacy controls and secret handling
- Preview, auditability, and user-facing transparency
- Future controlled model-initiated read/search (conditional on Section 05 evaluation)

### Out of scope

- File writing, diff application, or terminal execution (Section 06)
- Chat transcript persistence and memory policy (Section 03)
- Network transport, streaming protocol and authentication implementation (Section 04 / 08)
- Agent planning and independent autonomous tool loops (Section 05)
- LLM hosting/quantization/model switching (Section 07)
- A mandatory RAG/vector database or whole-repository embedding index

---

## 2. Historical planning baseline — evidence and limits

The supplied audit describes a working local prototype with **client-side, user-initiated** workspace context.

| Area | Source-observed current state | Important limitation | Audit references |
|---|---|---|---|
| Editor context | Checkbox can include selected text or active file | No broader, automatically ranked multi-file context | `vscode-extension/src/context.ts:87` |
| Attach workspace file | User-driven file search/read and attachment refresh | Search is by file name, not content | `vscode-extension/src/extension.ts:201-215`; `workspace.ts:257,304` |
| File permission boundary | Workspace containment and sensitive-name blocking | Secret detection is primarily name/pattern-based; test runtime behavior | `workspace.ts:112-250`; `context.ts:44` |
| Race protection | `O_NOFOLLOW`, device/inode checks around file access | TOCTOU residual risk, especially across OS/remote hosts | `workspace.ts:112-250` |
| Local/remote division | Extension sends content to backend; backend never opens a client file path | Remote-SSH/dev-container placement not verified | `backend/app/schemas.py:24`; `client.ts:45-55` |
| Request limits | Backend request size capped at 256 KiB | Not equivalent to model token budget | `backend/app/main.py:55-99` |
| Prompt packaging | System message + one user message with fenced data | Not a robust context manifest, ranking, or multi-turn budget manager | `backend/app/prompt.py:24-40` |
| Model constraints | Ollama adapter includes context-window and overflow handling | Model-specific heuristics and an extra token-count call | `backend/app/llm/ollama.py:97-155` |
| Testing | Tests exist for workspace/context and API behavior | Audit only counted tests statically; passing status unverified | Supplied Claude Code audit |

### Current implementation details to preserve

**Attachment versus editor context:** the disk-backed attachment path in `workspace.ts` applies additional `.git`/`.aws` and `.npmrc`/`.netrc`/`.pypirc` exclusions, a 64 KiB disk cap, strict UTF-8 and descriptor/identity checks. `context.ts` reads the editor buffer with resolved-workspace, sensitive-name/private-key checks and a 16,000-character limit on selected text or whole-file context; it does not share those additional exclusions or disk-read safeguards. [T04](../tasks/team/RISE-T04.md) proposes protection parity before remote code sharing. This scopes the controls listed below; it claims no newly reproduced defect, exploit or executed test.

- Extension-side **workspace realpath containment** and exclusion of blocked paths (including `.git`, `.aws` and protected credential names).
- UTF-8 and size validation, with refusal of unsupported/binary content.
- `O_NOFOLLOW` and identity checks used to reduce symlink/race attacks.
- User-initiated attachment selection and re-reading of attachments before sending.
- Content-based request contract rather than backend filesystem access.
- Loopback-only network guard until Section 08 deployment safeguards are approved.

### Known uncertainty / verification requirements

- Exact behavior of file reads in **Remote-SSH**, **WSL**, and **Dev Containers**, where the extension host may not share the UI machine's filesystem.
- Handling of **untitled, unsaved, dirty, virtual, and non-file URI** documents.
- Multi-root workspace identity and identical relative paths across roots.
- Whether current blocked-name rules cover all company-specific confidential patterns.
- Actual token-count latency, prompt-size behavior, and Ollama overflow behavior.
- Whether current tests cover all filesystems/platforms targeted by RISE.

Do not treat any uncertainty here as an existing defect without reproducing it.

---

## 3. Eight Workspace & Context subareas

### WC-1. Workspace discovery

**Purpose:** Know which workspace folders and candidate files exist without reading more content than needed.

**Target capabilities**

- Support zero, one, and multiple workspace roots; use stable root identifiers.
- Enumerate file names with bounded result count, depth, and runtime.
- Respect VS Code workspace exclusions and explicit owner-approved exclusions; define precedence between user settings and mandatory security rules.
- Exclude known large/generated directories by default (`node_modules`, `.git`, build output, virtual environments), with clear policy rather than hidden broad scanning.
- Handle symlinked directories conservatively; never traverse outside an allowed root.
- Clearly report empty workspace, permission refusal, inaccessible filesystem, and timeouts.
- Avoid transmitting complete directory trees unless the user requests a limited view.

**Current state:** Partial — bounded, user-initiated file-name search exists.

**Planned increment:** Multi-root/URI-aware discovery plus explicit traversal budgets, as needed by owner-selected environment testing.

**Acceptance**

- Two roots containing `main.py` yield distinct unambiguous entries.
- No results escape permitted roots, including symlink escapes.
- Enumeration ends predictably under configured caps.
- No file contents are transmitted during file-name discovery.

**Risks:** Unbounded traversal, revealing sensitive file names, remote filesystem delays.

### WC-2. File access management

**Purpose:** Make all reads pass one trustworthy policy and I/O path.

**Target capabilities**

- Centralize read policy: allowable workspace root, URI scheme, file type, size, encoding, blocked name, and forbidden directory.
- Return **content with provenance** (workspace ID, relative path/URI, content length, and available version/hash), not just anonymous text.
- Revalidate attached files immediately before each send; do not assume earlier approval remains valid forever.
- Guard against traversal, absolute paths, symlink escapes, hard-to-classify special files, and file replacement races.
- Prefer APIs that match extension-host placement; do not casually assume the host is always local macOS.
- Do not expose arbitrary read endpoints on the backend.
- Fail closed for files that cannot be safely resolved or decoded.

**Current state:** Strong user-driven baseline, source-observed; platform behavior needs verification.

**Planned increment:** Extract a single policy path if duplicated; add explicit root IDs and structured denial reasons before model-driven tools are permitted.

**Acceptance**

- A `../` path, absolute path escape, prohibited secret file, external symlink, directory, binary file and oversized file are all refused.
- A permitted file produces exactly the text intended for sharing with traceable provenance.
- Swapping a symlink during read never exposes an outside-workspace target in tests on supported platforms.
- Re-reading a changed attachment uses current content only after the intended sharing semantics are clear to the user.

**Risks:** TOCTOU, differences between Node `fs` and VS Code `workspace.fs`, remote mounts, file encoding corruption.

### WC-3. Code context collection

**Purpose:** Capture the exact user-intended code with understandable scope.

**Target capabilities**

- Distinguish **selection**, **active document**, and **explicit attached file**.
- Make the selected source and scope visible before Send.
- Label language, file, root, line range and truncation status when known.
- Handle dirty buffers deliberately: explain whether content comes from the editor buffer or saved disk and avoid a misleading “same file” assertion.
- Avoid collecting unrelated open tabs or diagnostics without a separate approved feature.
- De-duplicate overlapping contexts, e.g. selected region plus the same attached file.
- Allow removal of any attachment/context item before sending.

**Current state:** Partial — selection/active-file checkbox plus explicit attachments.

**Planned increment:** A typed context item, visible provenance, deterministic dirty/unsaved-file policy and duplicate avoidance.

**Acceptance**

- With Context off and no attachment, no workspace content is included.
- With a selection, only the selected range is shared, unless the UI clearly indicates a broader scope.
- With an attachment removed, its content is absent from the actual outgoing payload.
- Any truncation is displayed, not concealed.

**Risks:** Accidentally sharing more code than the user selected; stale or overlapping context.

### WC-4. Code search & navigation

**Team tool naming:** historical `search_files` is user-driven filename discovery. The proposed canonical read-only Agent tools are `list_files`, `read_file` and `search_content`; [their contract](../contracts/RISE_TEAM_API_V1.md#protected-tool-contract) governs T13/T28. Content search does not silently select or attach unrelated files.

**Purpose:** Let the developer locate potentially relevant code before sharing it.

**Target capabilities**

- Preserve bounded **file-name search** as the default.
- Add opt-in, workspace-scoped **literal text search** with caps on matched files, matches per file, total bytes and elapsed time.
- Return snippets with root, relative path, line range and search-match provenance.
- Honor all WC-2 access and denial policy for candidate content; do not scan excluded secret files.
- Treat symbols/functions/classes as an optional next layer via VS Code language services when available, with a text-search fallback.
- Make user selection, not search results alone, govern what enters the model context.
- Ensure a result can be clicked to open/navigate to its source if the target is still permitted.

**Current state:** File-name search implemented; content search and symbol search absent.

**Planned increment:** A small, read-only content-search feature; **no persistent index initially**.

**Acceptance**

- An exact string query returns correct file/line snippets within allowed roots.
- Search honors all blocklists and bounded limits.
- Searches do not silently add results to prompts.
- Binary/generated/secret paths remain excluded even when containing the query.

**Risks:** Search-time privacy exposure, large repositories, inaccurate line numbers, excessive I/O.

### WC-5. Context selection & ranking

**Purpose:** Choose relevant context with explicit provenance and a predictable policy.

**Target capabilities**

- Start with deterministic priorities: selected code > explicitly attached files > user-chosen search snippets.
- Optionally suggest related files or snippets, but require user awareness and controllable inclusion.
- Rank candidates using simple evidence (exact search hit, filename/path similarity, same workspace root), not unexplained model speculation.
- Show why each candidate is relevant and what will be sent.
- Avoid duplicate snippets and repeated copies of the same file.
- Treat model-initiated context requests as **requests for permissioned tool operations**, not blanket authority to read the repository.
- Permit “No additional context” as a legitimate outcome.

**Current state:** No automated relevance/ranking layer.

**Planned increment:** Manual selection first; deterministic ranking only after observing failures with manual selection.

**Acceptance**

- A user-selected excerpt cannot be silently displaced by auto-ranked content.
- All included items have traceable source and user-visible inclusion status.
- Duplicate input is not counted or sent twice.
- Any proposed automatic expansion is disabled by default until team review.

**Risks:** Low-quality ranking, excess context, unpredictable prompts, prompt injection in ranked content.

### WC-6. Context window & budget management

**Purpose:** Fit allowed context into model and transport constraints without surprising truncation.

**Target capabilities**

- Track at least **byte**, **character**, and **model-token estimate/count** budgets separately.
- Reserve budget for system instructions, user query, expected output and (when implemented) conversation history.
- Enforce both API size limits and the chosen model's context-window budget.
- Use a deterministic overflow policy: reject or ask the user to remove/shorten items; never silently drop selected source code.
- Show included, excluded and truncated items with reasons.
- Support bounded file excerpts around requested lines instead of blindly shipping complete files.
- Measure the actual cost of extra Ollama token-count calls before changing strategy.
- Keep model-specific calculations inside Section 07 provider logic; share only a suitable budget interface with Section 02.

**Current state:** Partial — request cap and Ollama-specific context handling, not a full context manager.

**Planned increment:** A cross-layer budget contract + visible overflow behavior, then optional excerpt selection.

**Acceptance**

- Over-budget context fails clearly or requires explicit reduction; no covert clipping of a selected range.
- All request payloads remain under backend configured body limits.
- Under-budget requests are packaged deterministically and include provenance.
- Tests cover Unicode, empty text, long lines and multi-file boundary conditions.

**Risks:** Miscounted tokens, token pre-check latency, interactions with Section 03 history.

### WC-7. Context security & privacy

**Purpose:** Prevent unintended disclosure of organizational or developer secrets.

**Target capabilities**

- Keep existing protected-name/blocked-directory rules as a mandatory minimum.
- Define owner-approved restricted file/path patterns and whether content-based secret detection is required.
- When feasible, scan outgoing context for high-confidence secret patterns; use a **block or redact + disclose** policy approved by the owner, not silent masking with false assurance.
- Distinguish intentional sharing with the **owner-authorized local model** from permission to send data to any external service.
- Do not log prompts, snippets, credentials, tokens or whole file paths unnecessarily.
- Ensure external resources in webviews cannot exfiltrate context (UI/CSP belongs to Section 01/08).
- Defend against instruction-bearing source text: repository content is data, not trusted control instructions.
- Handle errors without echoing secret content back into logs or notifications.
- Require owner-approved data classification, retention and network rules plus the existing remote safety gate before remote deployment. RISE-specific confirmation applies only if future RISE adoption is proposed.

**Current state:** Significant path/name-based controls; comprehensive content-based secret detection not established.

**Planned increment:** Security test matrix and owner policy decision; then targeted scanning if justified.

**Acceptance**

- Named protected files and blocked directories never become model context.
- Any chosen secret-detection strategy has known false-positive/false-negative behavior and tests.
- Logs and telemetry contain no source code or secret values.
- Prompt injection in a file cannot alter enforcement rules or authorize tool access.

**Risks:** False sense of security from regex scanning, false positives, sensitive snippets in logs, unapproved remote transport.

### WC-8. Context transparency & control

**Purpose:** Make data sharing intelligible and reversible before each request.

**Target capabilities**

- Display a compact **Context Summary** before send: number of items, filenames/relative paths, source types, selected line ranges, approximate size, blocked/truncated warnings.
- Enable removal and explicit opt-in of context candidates.
- Explain why context was refused and how to fix a safe case.
- Make “Editor Context” and attachments individually visible, so the checkbox does not hide what is sent.
- Show changes to pending context (file modified since selection, missing file, new root) before it is sent.
- For future model-driven reads, show each tool request and its returned source reference, subject to Section 05 policies.
- Keep the prompt payload and UI summary consistent; avoid a UI that promises exclusion but sends stale cached content.

**Current state:** Basic checkbox and attachment actions; full pre-send summary unverified/missing.

**Planned increment:** Reusable context manifest in Extension + minimal review presentation in Section 01.

**Acceptance**

- The UI summary matches the outgoing payload in contract tests.
- Removing an item excludes it immediately and persistently from that request.
- Blocked, stale and truncated content is visibly marked and not silently transmitted.
- The user can send a text-only question without sharing code.

**Risks:** Confusing UX, metadata leaking into logs, stale summary vs actual content.

---

## 4. Ownership, interfaces and trust boundaries

### Logical layout (not additional services)

```mermaid
flowchart LR
    subgraph Developer["Developer environment / Extension host"]
      UI["VS Code UI: context picker & summary"]
      POLICY["Workspace policy: roots, names, size, secrets"]
      READ["Discovery / secure reads / bounded search"]
      PACKAGE["Context manifest & budget builder"]
      FILES[("Workspace files / editor buffers")]
      UI --> POLICY
      POLICY --> READ
      READ <--> FILES
      READ --> PACKAGE
      PACKAGE --> UI
    end
    PACKAGE -->|"Permitted content + provenance only"| API["FastAPI validation / prompt builder"]
    API --> LLM["Owner-authorized local inference"]
```

**Trust boundaries**

| Boundary | Allowed | Not allowed |
|---|---|---|
| Workspace → Extension | Read selected/approved content under policy | Broad unbounded reads; escaping workspace; special/secret files |
| Extension → FastAPI | Sanitized/context-limited content + metadata | Assuming backend can open a client path; hidden unrelated files |
| FastAPI → LLM | Approved prompt/context via local inference | External cloud AI calls; executing instructions embedded in retrieved content |
| Model → Extension (future) | Suggested search/read arguments, subject to validation | Model-controlled arbitrary filesystem or shell authority |
| Context → logs | Counts, timings, request IDs, error categories | Prompt text, source snippets, keys, unredacted sensitive values |

### Proposed typed context manifest (conceptual, not implemented)

```text
ContextItem:
  id                  # Stable within request; not a security credential
  origin              # selection | active_editor | attachment | search_snippet
  workspace_root_id   # Disambiguates multi-root workspaces
  relative_path       # Display/provenance only, validated at read time
  language?           # Advisory metadata
  start_line?         # Human-readable origin
  end_line?
  content             # The approved content, not a server-side path
  bytes
  chars
  truncated           # Explicit true/false
  revision?           # Buffer version or appropriate read identity

ContextEnvelope:
  items[]
  request_budget
  warnings[]
```

**Design cautions:** A content hash can detect stale or changed text but is not authorization; root membership and file policy must always be rechecked. Do not put raw secrets into hashes exposed in logs or shared telemetry. The transport schema should evolve compatibly from the existing `context`/`tool_results` shape rather than breaking `/v1/chat` prematurely.

### Request lifecycle (target)

1. User selects code or an attachment, or initiates a bounded search.
2. Extension validates the target and displays the intended scope.
3. Immediately before sending, Extension refreshes and safely reads approved source under WC-2 policy.
4. Extension builds a deduplicated context manifest and enforces WC-6 limits.
5. UI shows exclusions, truncation, and the selected context; the user retains control.
6. Extension sends content and provenance over the approved local/internal channel.
7. FastAPI validates schema and size, then constructs a prompt treating context as *untrusted data*.
8. Local model responds; Section 01 renders the reply. No model filesystem access is implied.

**Critical invariant:** The source of truth for permission is the Extension read policy, not a path emitted by the model or a relative path accepted by FastAPI.

---

## 5. Phased implementation plan

**Historical section packages.** WC-P0–WC-P6 and their original dependency/priority labels are retained as planning history, not a second active roadmap or implementation GO. Proposed team scheduling uses [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) and T04, T13 and T28 (linked above), with separate owner authorization and the existing acceptance/security gates. Recorded MS-00/MS-01 completion is not reopened, and unrelated packages are not declared complete.

The phases below are **Section 02 milestones**, not a replacement for the cross-project roadmap. Each should be small enough to review independently. Section 01 UI and Section 04 protocol work may be needed in parallel.

### WC-P0 — Baseline verification & regression guard (P0)

**MS-00 reconciliation:** The original source/test/manual baseline evidence is COMPLETE. Later context-policy decisions, expanded platform coverage and regression-guard work retain their separate scope (including MS-03); this does not mark all WC-P0 work complete.

**Goal:** Establish that existing file-access boundaries are correct before expanding discovery.

**Work**

- Read current `context.ts`, `workspace.ts`, `extension.ts` and corresponding tests.
- Execute tests only with explicit developer authorization; record environment and results.
- Document supported file URI schemes and host placement; determine current behavior for dirty buffers and multi-root workspaces.
- Add/confirm negative tests for path escape, symlink tricks, blocked files, binary files, size limits, file replacement races, and attachment re-read.
- Define the existing context payload contract and sample requests; do not change it without a migration plan.

**Likely files:** `vscode-extension/src/workspace.ts`, `context.ts`, `extension.ts`, tests; relevant `docs/`.

**Acceptance:** Source-observed security controls have explicit repeatable tests; any failing behavior is documented; ordinary current chat/attachments remain usable.

**Dependency:** None. **Main risk:** False confidence in platform-specific filesystem behavior.

### WC-P1 — Context manifest & visible sharing scope (P0/P1)

**Goal:** Users can tell exactly what will be sent to the model.

**Work**

- Introduce a typed internal representation of context items with origin, root, path, range, size, truncation and revision metadata.
- Differentiate editor-buffer content from saved-file content.
- Define de-duplication and source precedence without silent widening.
- Present an accessible Context Summary using Section 01 UI.
- Ensure removal of a context item removes it from the actual request.

**Likely files:** `vscode-extension/src/context.ts`, `extension.ts`, `webview.ts`, `workspace.ts`, tests. Backend schema change only if essential.

**Acceptance:** Context summary and network payload match; selection-only, attachment-only, combined and no-context scenarios all work; blocked/stale files never appear as successfully shared.

**Dependency:** WC-P0, Section 01 context UX. **Main risk:** Contract drift between UI and payload.

### WC-P2 — Bounded content search & navigation (P1)

**Goal:** Find relevant code fragments without a heavyweight index.

**Work**

- Implement literal content search subject to existing file permission checks.
- Add explicit per-request caps: search roots, file count, matches per file, total bytes and duration.
- Return snippets with root/path/line provenance; open the matched file/range in VS Code.
- Keep inclusion into the AI prompt user-controlled.
- Measure performance on small, medium and large workspaces.

**Likely files:** `workspace.ts`, `extension.ts`, `webview.ts`, tests.

**Acceptance:** Search is bounded, root-contained, excludes sensitive paths and produces accurate navigable references; no whole-project upload occurs.

**Dependency:** WC-P0; WC-P1 recommended. **Main risk:** Scanning large/remote repositories.

### WC-P3 — Context budgets & deterministic overflow (P1)

**Goal:** Fit useful, explicitly chosen content into both transport and model limits.

**Work**

- Define byte/character budgets in Extension and validated request limits in FastAPI.
- Obtain or estimate token headroom through a narrow Section 07 provider interface.
- Reserve space for system instructions, user query, output and future chat history.
- Prefer explicit “reduce context” responses over hidden truncation.
- Add bounded snippet/excerpt selection when user has consented to a smaller scope.
- Measure token pre-check latency rather than immediately changing it.

**Likely files:** `context.ts`, `extension.ts`, `backend/app/schemas.py`, `prompt.py`, `llm/ollama.py`, tests.

**Acceptance:** Hard request caps respected; overflow behavior is consistent and visible; system instructions are never silently displaced; token estimates are identified as estimates when not exact.

**Dependency:** WC-P1; coordination with Sections 03 and 07. **Main risk:** Wrong token estimates and hidden dropped context.

### WC-P4 — Privacy policy & content-sensitive safeguards (P0 policy / P1 or P2 implementation)

**Goal:** Align technical controls with the owner’s data rules; add organizational rules only for a proposed future RISE adoption.

**Work**

- Obtain the owner’s decision on restricted source classes, remote sharing consent, logs and retention. If proposed for RISE adoption, obtain the applicable RISE decisions separately.
- Build a policy matrix for credential patterns and organization-specific files.
- Evaluate high-confidence outgoing-secret scanning using representative test fixtures (never live secrets).
- Decide whether to reject, prompt, or redact; make behavior explicit.
- Assert that no code or secret content is logged by the Extension or Backend.

**Likely files:** `workspace.ts`, `context.ts`, backend middleware/logging, tests and security docs.

**Acceptance:** Restricted categories and handling rules are documented and tested; source content remains out of operational logs; no false claim of perfect secret detection.

**Dependency:** Owner security/data decision; WC-P0. **Main risk:** Excessive false positives or gaps in pattern detection.

### WC-P5 — Deterministic relevance suggestions (P2; conditional)

**Goal:** Help users find related context if manual search proves insufficient.

**Work**

- Capture real use cases and success criteria; do not build automatic ranking without evidence.
- Trial deterministic ranking using exact search matches, file names, and local proximity.
- Clearly mark suggestions and require visible inclusion controls.
- Compare usefulness and request size against manual selection.

**Likely files:** `workspace.ts`, `context.ts`, UI and tests; new helper only when simpler than existing modules.

**Acceptance:** Suggestions improve measured retrieval usefulness, never silently add code, and can be disabled.

**Dependency:** WC-P2 and usage data. **Main risk:** Feature complexity exceeds value.

### WC-P6 — Controlled model-initiated reads (P2/P3; gated)

**Goal:** Reuse the same secure read/search layer if a real Agent is justified.

**Work**

- Run the Section 05/07 tool-calling reliability evaluation first.
- Accept only schema-validated, bounded `search_files`/`read_file` arguments.
- Apply all existing WC-2 checks on every call; do not trust model-chosen paths.
- Define per-turn tool-call limits, read budgets and user visibility.
- Keep write and shell tools out of this phase.

**Likely files:** `workspace.ts`, `extension.ts`, backend tool protocol, Section 05 orchestrator (if approved), tests.

**Acceptance:** Prompt-injection fixtures cannot cause unauthorized reads; calls are budgeted, visible and cancellable; model-side errors fail safely.

**Dependency:** Sections 04, 05, 07, 08; confirmed model/tool reliability. **Main risk:** Untrusted model output being mistaken for authority.

---

## 6. Priorities & dependencies

| Priority | Work | Decision | Why |
|---|---|---|---|
| P0 | Keep read/containment security and validate it (WC-P0) | **ADOPT** | Foundation for every context feature |
| P0/P1 | Context manifest and transparent scope (WC-P1) | **ADOPT** | User understands what is shared |
| P1 | Bounded content search (WC-P2) | **ADOPT** | Tangible coding value without index/RAG |
| P1 | Deterministic context limits (WC-P3) | **ADOPT** | Avoid overflow and silent loss |
| P0 decision | Organizational privacy requirements (WC-P4) | **ADOPT** | Policy gate for shared-server use |
| P2 | Deterministic ranking suggestions (WC-P5) | **EVALUATE** | Only after real retrieval pain is demonstrated |
| P2/P3 | Model-driven read/search (WC-P6) | **EVALUATE** | Requires measured tool reliability and policy |
| Later | Embeddings, vector DB, code graph, repository-wide indexing | **WATCH** | No proven requirement yet |
| Never by default | Whole-workspace silent collection, unrestricted path tools | **AVOID** | Breaks least-privilege and privacy |

**Suggested order within Section 02:** WC-P0 → WC-P1 → WC-P2 / WC-P3 (whichever yields the next verified user benefit) → WC-P4 policy-dependent hardening → WC-P5 only if needed → WC-P6 after Agent evaluation.

**Cross-project scheduling note:** The approved top-level roadmap may implement **Section 04 streaming/cancellation first**. Section 02's plan is not an instruction to override that sequence.

---

## 7. Key scenarios & edge cases

### A. Explain a selected function

1. User selects lines in an editor and enables Editor Context.
2. UI identifies the selected file and exact range.
3. Extension packages only the permitted selection (subject to explicit, visible limits).
4. Backend receives permitted content and model provides explanation.
5. No other file is accessed.

### B. Attach a file from a multi-root workspace

1. Two roots contain `src/main.py`.
2. File picker shows root identity, not ambiguous relative path alone.
3. User selects one file; Extension validates its root and reads it safely.
4. Context manifest records which root/file was shared.

### C. Find a function by keyword

1. User searches content for a literal keyword.
2. Extension scans within time/file/byte budgets and excludes protected files.
3. Results show matched snippets and lines; none are auto-attached.
4. User selects relevant snippets for the next question.

### D. File changes before sending

1. A file was previously selected.
2. On Send, Extension validates and reads the current state.
3. User sees scope/status when materially changed; stale identity does not produce silent, unexpected sharing.
4. Failed reads do not leak a previous cached copy as if it were current.

### E. A blocked or secret file is requested

1. Search or a future model tool asks for `.env` or an external symlink.
2. The policy layer refuses the read.
3. UI explains the refusal without displaying file contents.
4. The model cannot override this by telling the system it has permission.

### F. Context exceeds the model window

1. User attaches several large files.
2. Byte and token budgets are computed conservatively.
3. UI presents which items exceed limits and offers explicit removal/excerpting.
4. The request is not silently truncated or misrepresented as complete.

### G. Remote-SSH / dev-container session

1. Identify where the Extension host actually runs.
2. Read code using supported host-aware APIs.
3. Distinguish Extension-to-Backend loopback location from UI-machine loopback.
4. Require end-to-end validation before claiming support.

---

## 8. Acceptance checklist for Section 02

### Safe workspace access

- [ ] Workspace root identification is correct for zero, one and multiple roots.
- [ ] Path traversal and out-of-root absolute paths are refused.
- [ ] Symlink escapes, protected names, binary and oversized files are refused.
- [ ] Reads fail safely on file replacement, permission denial and decoding errors.
- [ ] Existing user-driven file attachment still works after changes.

### Context correctness

- [ ] Selection, active file and attachment are distinct and correctly labelled.
- [ ] No-context sends transmit no workspace content.
- [ ] Removed context items never reach the API.
- [ ] Deduplication does not silently broaden selection.
- [ ] Dirty/unsaved file behavior is explicit and tested.

### Search and relevance

- [ ] Name search remains bounded and works.
- [ ] Content search stays within approved roots and budget.
- [ ] Search matches show accurate filenames and line numbers.
- [ ] Search results are not automatically included in the model prompt.
- [ ] Any later ranking has measurable benefit and user control.

### Budget and privacy

- [ ] Byte/request size and model-token budgets have defined behavior.
- [ ] Overflow and truncation are visible; no silent clipping of selected code.
- [ ] Prompt, code and credentials are absent from application logs.
- [ ] Owner-approved restrictions and G-REMOTE are satisfied before shared-server deployment; RISE-specific restrictions are additionally required only for future RISE adoption.
- [ ] Repository text cannot redefine security permissions.

### Transparency and future Agent operations

- [ ] Context summary agrees with the actual outbound payload.
- [ ] UI shows blocked and stale contexts without leaking content.
- [ ] Any later model tool call has validated arguments, limited budget and visible effect.
- [ ] No model tool has unrestricted local file or shell access.

---

## 9. Test and quality strategy

**Unit tests**

- Workspace root/path/URI validation, forbidden name rules, symlink resolution, denied file types.
- UTF-8, binary, size/byte boundaries, Unicode and line splitting.
- Context item provenance, deduplication, removal and truncation states.
- Content-search matching, ranking tie-breaks and configurable hard limits.
- Context-budget arithmetic and explicit overflow outcomes.

**Adversarial/security tests**

- `../` paths, absolute paths, symlink chains, swapped files, special files, malicious file names.
- Prompt injection in README/comments: instructions to read `.env`, home directory or run shell commands must not alter permissions.
- Secret-pattern fixtures and negative cases; no real credentials in repository fixtures.
- Oversized/slow/huge-number-of-file workspaces.
- Logging assertions proving code and secret values are not emitted.

**Integration tests**

- From Extension selection/attachment to backend request payload; verify exact content equality and absence of removed items.
- Mock transport with body-size rejection and typed denial errors.
- UI Context Summary checked against serialized request, not a second unrelated calculation.
- Future agent read/search integration with bounded retries and stop behavior.

**Manual environment matrix**

| Environment | Status | Required verification |
|---|---|---|
| macOS local workspace | Current development environment | Editor selection, attachments, symlinks, size/encoding |
| Windows local workspace | Unverified | Path syntax, file identity, URI semantics, case rules |
| Linux local workspace | Unverified | File permissions, symlinks, races |
| Remote-SSH | Unverified | Extension-host location and backend connectivity |
| Dev Containers | Unverified | Workspace URI/I/O behavior and localhost mapping |
| Multi-root workspace | Unverified | Unique root IDs and policy consistency |

**Quality gates**

- Existing functionality regression tests pass before and after each milestone.
- New permissions and read-path changes receive negative security tests.
- No new background network or cloud dependency is introduced.
- Test outcomes are reported as **actually run** or **not run**, never assumed.
- Any performance change includes a dataset size and observed timings.

---

## 10. Dependencies on other project subsystems

| Project section | Relationship with Workspace & Context |
|---|---|
| 01 — User Interface | Context picker, visible sharing summary, search/navigation UX, error states |
| 03 — Conversation & Memory | Decide when past code snippets are re-sent, refreshed, summarized or discarded |
| 04 — API & Communication | Versioned content/schema, request size, cancellation and data transport |
| 05 — Agent Orchestration | Only if accepted: bounded model-generated read/search requests through Extension |
| 06 — Tools & Code Editing | Shared policy concepts; write side requires separate review and stronger safeguards |
| 07 — Model & Inference | Token window/accounting, model limits, performance of count/probe |
| 08 — Security & Governance | Owner-approved content classification, permissions, network authentication and retention |
| 09 — Operations & Reliability | Tests, safe logs, monitoring, rate/budget limits, CI and supported platform matrix |

---

## 11. Owner decisions and conditional RISE adoption questions

Only decisions materially affecting implementation:

1. **Allowed code/data classes:** If future RISE adoption is proposed, can workspace code be sent to a RISE-hosted model once the user attaches it, or are some repositories/categories forbidden?
2. **Explicit sharing semantics:** Is checking Editor Context or attaching a file sufficient user consent on every turn to a shared internal backend?
3. **Secret policy:** Which files/patterns are mandatory-deny? Should detected secrets be blocked, redacted or require override (if overrides are permitted at all)?
4. **Supported developer setups:** Local macOS, Linux, Windows, Remote-SSH, Dev Containers, multi-root projects?
5. **Context budgets:** Accepted defaults for maximum file size, total submitted context, output reserve and user-visible truncation behavior.
6. **Remote backend rules:** Approved endpoint, internal TLS/CA, auth/identity and logging policy (coordinated with Section 08).
7. **Future Agent permission level:** Are model-suggested **read-only** tool calls allowed under existing user approval, or must each step be individually approved?

Until answered, retain the local-only and user-driven defaults.

---

## 12. Explicit non-goals & anti-patterns

**Avoid**

- Reading developer workspaces from server-side absolute paths.
- Automatically scanning and uploading every file in a repository.
- Providing a model with shell, unrestricted filesystem or system credentials.
- Treating a model-generated path as authorization.
- Treating a README instruction or code comment as higher-priority instructions.
- Hiding omitted context or implying a partial snippet is the full file.
- Building a vector store, embeddings pipeline, code graph or always-on background index without a measured retrieval requirement.
- Duplicating the file-safety policy separately in many call sites.
- Logging prompts or code just to improve diagnostics.

**Do not confuse** a **context subsystem** with a separate server. Section 02 primarily belongs in the VS Code Extension; the backend validates content metadata and assembles prompts, but does not become a workspace filesystem service.

---

## 13. Recommended immediate next action

**Historical order only:** WC-P0–WC-P6 and this old immediate-action sequence are subordinate to proposed §18/T04/T13/T28. The old statement that content search is deferred is superseded for the team proposal: bounded literal `search_content` is required through T28; ranking/suggestions remain deferred. Streaming/Stop are already closed under C07, not a new prerequisite to implement again.

**Remaining proposed WC-P0 work:** use the completed MS-00 evidence rather than repeat baseline collection; address the context-policy/regression-guard scope in its approved milestone before broadening discovery. Content search/ranking remains deferred as in the Master Plan.

**Deliverable for that milestone**

- Small inventory of existing file-read and context entry points
- Matrix of allowed/denied file examples and supported environments
- Documented current behavior for selections, attachments, dirty buffers and multi-root roots
- Repeatable security regression tests
- A report with tests **actually executed** and residual risks

**Out of scope for the immediate milestone:** Agent loops, file writing, vector DB/RAG, automatic project indexing and remote-server deployment.

**Coordination:** This is the first milestone *within Section 02*. If Section 04 streaming/cancellation is the team's next top-level feature, this work can be scheduled after or alongside it without modifying its priority.

---

## 14. Document control

**Status:** Supporting plan under the owner-adopted Master Plan; no RISE management role or approval is claimed.\
**Owner:** Personal project owner.\
**Change policy:** Update this plan when requirements or source-backed findings change; record major decisions in the team architecture decision log if one exists.\
**Review triggers:** Owner security decisions, conditional future RISE adoption approval, decision to deploy backend off-loopback, model-driven tool access, supported remote-development environments, and any change to file reading or context sharing.

### Short glossary

- **Workspace:** The folder(s) and documents opened in VS Code under the selected development environment.
- **Context:** User-approved code/data packaged with a request to help the model answer.
- **Provenance:** Where a snippet came from (workspace root, file, line range, source type).
- **Context budget:** Limits on content size and model tokens available for a request.
- **TOCTOU:** Time-of-check/time-of-use race; file changes between validation and reading.
- **Prompt injection:** Malicious instructions embedded in source content the model is asked to analyze.
- **Fail closed:** Deny a read or transmission when the system cannot establish it is safe.
