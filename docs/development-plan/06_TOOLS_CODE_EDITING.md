# RISE Local AI Coding Assistant
## Section 06 — Tools & Code Editing Development Plan

**Document ID:** RISE-DEV-06\
**Version:** 1.0 (planning baseline)\
**Status:** Supporting plan under the owner-adopted Master Plan; proposed features are not implementation claims\
**Scope:** Tools and controlled code editing in the VS Code extension\
**Repository destination:** `docs/development-plan/06_TOOLS_CODE_EDITING.md`\
**Related sections:** 01 User Interface, 02 Workspace & Context, 03 Conversation & Memory, 04 API & Communication, 05 Agent Orchestration, 07 Model & Inference, 08 Security & Governance, 09 Operations & Reliability

---

**Project authority.** This is the owner’s independent personal Local AI Coding Assistant, distinct from the separate Personal AI Coding Agent project. The owner-adopted [Master Plan](00_MASTER_PLAN.md) governs the working roadmap; CI is mandatory for V1 completion. RISE is not the owner or sponsor. RISE-specific infrastructure, policy and organizational approvals apply only to a proposed future RISE adoption, not ordinary personal development. Existing branding is retained; technical safety gates and individual task authorization remain required.

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27).

## RISE team integration applicability — draft

**Historical/current applicability.** Original 2026-11-16 source assessments, examples and diagrams below are historical, not fresh verification. Streaming/Stop and the bounded [C07 contract](../tasks/C07_TASK_CONTRACT.md) were completed under [owner-approved MS-01 closure, 2026-11-27](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27); G01–G11 remain **UNVERIFIED** mandatory MS-11/V1 checks. The owner-adopted personal roadmap remains distinct from proposed §18: **DRAFT / NOT OWNER-ACCEPTED**, team governance inactive, all 30 cards **PLANNED / NOT AUTHORIZED**. Team interfaces remain proposed pending owner acceptance, T01 freeze and separate card GO; no organizational adoption, infrastructure access or deployment permission is inferred. Historical sequencing does not waive applicable security controls or acceptance criteria.

**PLANNED / NOT AUTHORIZED.** The owner requests team development by John, Sahar and Philip. [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) is the single proposed successor delivery/sequence; [team API v1](../contracts/RISE_TEAM_API_V1.md) owns shared interface details. Current proposed cards: [T13](../tasks/team/RISE-T13.md) · [T19](../tasks/team/RISE-T19.md) · [T20](../tasks/team/RISE-T20.md) · [T21](../tasks/team/RISE-T21.md) · [T22](../tasks/team/RISE-T22.md) · [T28](../tasks/team/RISE-T28.md).

Reuse protected tools; single existing-file manual proposal/validation/full native diff/explicit approval/guarded Apply/Undo. Preserve G-WRITE. Agent-controlled/automatic, new-file and multi-file edits remain excluded.

The final test policy permits existing mocks/FakeProvider, real local-model development tests and actual RISE verification; no mock/local PASS establishes RISE compatibility. Assignments rotate per card, with separate human reviewer, independent Claude review and owner acceptance. None of those future reviews/acceptances is claimed here. The personal-project origin, source-only observations and older future work packages below remain historical input; their conflicting future order/scope is explicitly reconciled by §18, not a second active sequence. MS-00/MS-01 and G01–G11 remain as recorded.

## 1. Purpose and outcome

Deliver trustworthy developer tools that can **read and search workspace content**, request **structured code changes** from the local model, show **native VS Code diffs**, and **apply edits only after explicit human approval**.

The next milestone is **user-initiated, single-file edit proposals**, not an autonomous agent. Model-driven tool invocation and multi-file transactions are future options, subject to separate evaluation.

**Core invariant:** The backend proposes; the VS Code extension authorizes, validates, previews and applies. The model and backend never gain unrestricted access to local developer file paths or a shell.

### 1.1 Success criteria at product level

- A developer selects an eligible file or selection and asks for a change.
- The model returns a validated, bounded edit proposal without writing to disk.
- The extension checks the proposed edit against the selected target and its current content.
- The user inspects the **complete proposed change** in the native VS Code diff editor, then accepts or rejects it.
- On acceptance, the extension revalidates the target and applies the exact approved change through the VS Code API; otherwise it fails closed.
- The action produces an understandable status; errors never silently discard or overwrite content.
- All AI inference remains on owner-authorized local/on-premises infrastructure.

### 1.2 Non-goals for the initial release

- Unrestricted terminal/shell execution; arbitrary Git commands; auto-apply.
- Agent-selected arbitrary paths, automatic discovery-and-edit of unknown files.
- Multi-file atomic edits, background edits and auto-refactoring entire repositories.
- RAG, embeddings, vector databases, MCP servers, LangChain or new agent frameworks.
- A custom diff editor, backend-mounted user workspaces, cloud AI APIs.
- Promising correctness of generated code without review or tests.

---

## 2. Historical architectural baseline: known, inferred and to verify

The following **known state** comes from the provided November 2026 static code review of the RISE repository; it is not a fresh runtime verification.

| Area | Baseline observation | Confidence |
|---|---|---|
| VS Code extension | TypeScript extension with chat webview and editor context checkbox | Source-reviewed |
| Workspace tools | User-initiated file-name search and read-file attachment | Source-reviewed |
| File protections | Relative-path restrictions, realpath containment, blocked sensitive filenames/directories, UTF-8 and size checks, symlink / inode mitigations | Source-reviewed; requires regression tests |
| FastAPI backend | Stateless request validation, prompting and local model adapter | Source-reviewed |
| Ollama | Local inference adapter; currently whole-response chat | Source-reviewed |
| Model-driven tool calling | Not implemented | Source-reviewed |
| Code edit and write | Not implemented | Source-reviewed |
| Native diff and approval | Not implemented | Source-reviewed |
| Remote multi-user deployment | Not ready; loopback-only by design | Source-reviewed |

**Potential implementation locations (verify against current branch before editing):**

- `vscode-extension/src/workspace.ts`: current workspace read/search and file protections.
- `vscode-extension/src/context.ts`: editor context/selection validation.
- `vscode-extension/src/extension.ts`: message dispatch and coordination.
- `vscode-extension/src/webview.ts` and view integration: user controls/status.
- `vscode-extension/src/client.ts`: HTTP API client.
- `backend/app/main.py`: FastAPI routes.
- `backend/app/schemas.py`: request and response contracts.
- `backend/app/prompt.py`: message/prompt construction.
- `backend/app/llm/base.py`, `backend/app/llm/ollama.py`: local model abstraction.

**Do not assume these paths or APIs are unchanged:** review the current source and tests before implementing a card.

---

## 3. Ownership boundaries and data flow

```mermaid
flowchart TD
    U[Developer in VS Code] --> E[Extension: selects eligible target]
    E --> V[Existing workspace guards and content snapshot]
    V --> C[API client: bounded request]
    C --> B[FastAPI: validate and build edit prompt]
    B --> M[Local LLM: propose structured edit]
    M --> B
    B --> C
    C --> P[Extension: schema and target validation]
    P --> H[Validate base hash, edits, limits]
    H --> D[Native vscode.diff preview]
    D --> Q{Explicit user approval?}
    Q -- Reject --> X[Discard proposal; no write]
    Q -- Accept --> R[Re-read and revalidate target]
    R --> S{Matches approved snapshot?}
    S -- No --> F[Refuse stale/conflicting change]
    S -- Yes --> W[VS Code WorkspaceEdit]
    W --> O[Confirm result and show status]
```

**Important distinction:** A model proposal is **untrusted data**, not permission to access files. The extension owns all file I/O and permission decisions. On a future remote server, the backend receives only explicitly authorized content; it must not access local workspace paths.

### 3.1 Trust boundaries

1. **User → Extension:** explicit selection and action; trust only after confirmation.
2. **Extension → Backend:** send minimal selected text/content and task request; no secrets by default.
3. **Backend → Model:** bounded prompt on local infrastructure; no direct file tools.
4. **Model → Extension:** untrusted structured result; validate strictly.
5. **Extension → Workspace:** only the designated user-authorized file may be changed, after full diff review.

### 3.2 Main design decisions

| Decision | Status | Reason / trade-off |
|---|---|---|
| Keep file access in extension | **ADOPT** | Correct locality for remote backend and clear authorization boundary |
| Use VS Code native `vscode.diff` | **ADOPT** | Better review UX; less custom rendering/security work |
| Initial edits restricted to one user-selected existing file | **ADOPT** | Clear ownership; lower blast radius than arbitrary model paths |
| Validate base text/hash and version at apply time | **ADOPT** | Prevent time-of-check/time-of-use overwrite |
| Exact-match patch or explicit range edits with fail-closed rules | **ADOPT** | Never silently replace whole file when match fails |
| Server-issued approval token for client-local writes | **AVOID for v1** | Not needed when extension alone applies approved local change; use local proposal identity and hashes |
| Model-driven tool calls | **EVALUATE** | Requires model accuracy benchmarks and tool policy |
| Automatic tests/terminal by model | **AVOID for v1** | Execution and injection risk, not required for secure editing |
| Multi-file edits | **WATCH** | More complexity: atomicity, rollback and per-file consent |

---

## 4. Functional decomposition: nine subsections

### 6.1 Tool Registry & Definitions

**Team naming/scope:** canonical read-only Agent tools are `list_files`, `read_file` and `search_content`; `search_files` is the legacy user-driven filename helper. The historical `propose_edit` registry idea below is not a team Agent write tool: manual proposals use a separate permissioned route, and read-only Agent delivery does not depend on completed editing.

**Purpose:** Define a small, typed inventory of allowed operations without exposing arbitrary functions to the model.

**Required capabilities**

- Canonical names and versions for tools (`search_files`, `read_file`, future `propose_edit`).
- Typed input/output and clear maximum sizes/limits.
- Explicit separation between **user-invoked**, **model-proposed** and **write-capable** operations.
- Consistent error codes for invalid input, denial, too large, stale and unavailable.
- Per-tool security policy and authorization context.
- Versioned contract compatible with sections 04/05.

**Current state:** User-driven search/read functions are present; no model-facing registry or routing loop.

**Acceptance checks:** Unknown tools rejected; malformed arguments rejected; model cannot add an unregistered capability; write tool absent from model tool list in v1.

### 6.2 File Reading Tools

**Purpose:** Reuse proven workspace read safeguards as the only authorized path for reading code.

**Required capabilities**

- User-selected file or current editor context; no invisible bulk collection.
- Root containment after resolving paths; reject traversal, outside symlinks, blocked directories/files and special files.
- Read bounded UTF-8 text; reject binaries and files exceeding limits.
- Re-check metadata/identity to limit races; revalidate immediately before sending.
- Make unsaved buffer behavior explicit: either read editor buffer with clear indication or require saved file—no silent mismatch.
- Expose safe, minimal metadata (relative display path, language, optional line range, length).

**Current state:** Strong read-only functionality exists; verify exact current limits and test coverage.

**Acceptance checks:** Traversal, symlink escape, protected key files, binary/special file and oversized file are refused. Eligible files are read accurately. No direct server-side path read.

### 6.3 Code Search Tools

**Purpose:** Find relevant code efficiently without dumping an entire repository into the model.

**Required capabilities**

- Preserve existing filename search and exclusions.
- Add optional bounded **text search** in allowed files (literal mode first).
- Return paths, line numbers, short snippets and truncation indicators.
- Limit files inspected, bytes read, matches and runtime; allow cancellation.
- Avoid exposing hidden/protected files or walking ignored vendor/build directories.
- Keep model-proposed search separate from user-driven search until Section 05 evaluation.

**Current state:** Filename search exists; content search not implemented per audit.

**Acceptance checks:** Correct match locations, predictable limits, no secret-file scanning, no unbounded traversal, deterministic cancellation. Performance measured on representative repositories.

**Design restraint:** Start with standard file traversal / VS Code workspace APIs. Avoid indexing, embeddings or language-server coupling unless plain search fails measured requirements.

### 6.4 Code Generation

**Purpose:** Let the model draft code for the selected target without granting write permission.

**Required capabilities**

- Ask for a single-function/snippet improvement or bounded edit, tied to a selected file or range.
- Support explanations or fallback plain-text answer when structured generation fails.
- Keep system instructions and untrusted file content separated.
- Record which source snapshot was supplied to the model.
- Avoid unsupported claims of build/test success.

**Current state:** Model can produce code in chat; there is no structured edit contract.

**Acceptance checks:** Proposal is bounded to target and no files are touched during generation. Malformed proposal produces an error rather than inferred edits.

### 6.5 Code Editing & Patching

**Purpose:** Produce deterministic changes to exactly the content the developer selected.

**Required capabilities**

- Define a versioned structured proposal schema (see Section 5).
- Accept only the explicitly selected, eligible target file in v1; model may not choose an arbitrary filesystem path.
- Validate every range or exact original text match; detect missing or ambiguous matches.
- Reject overlaps, out-of-bounds edits and changes beyond configured size limits.
- Do **not** fall back to whole-file overwrite on mismatch.
- Preserve encoding and line-ending policy; avoid silent content normalization.
- Compute the complete candidate new content **in memory**; do not write yet.

**Current state:** No edit/patch implementation.

**Acceptance checks:** Valid proposals produce exact candidate text; ambiguity, stale bases and malformed offsets fail closed; no disk changes before approval.

### 6.6 Diff Preview & Review

**Purpose:** Present the **entire** proposed change using the native VS Code diff editor.

**Required capabilities**

- Open a read-only virtual document for proposed content; compare to original snapshot with `vscode.diff`.
- Show target filename, base version, proposal description and changed line counts.
- Do not truncate the diff or hide extra modified files.
- Clearly distinguish the reviewed snapshot from possible subsequent editor modifications.
- Provide explicit Accept / Reject controls; show warnings for oversized/complex edits.
- Support accessibility: keyboard navigation, VS Code themes, screen-reader labels.

**Current state:** No diff view.

**Acceptance checks:** Review shows all additions/deletions; Cancel/Reject never writes; repeated open/close does not leak virtual documents or pending state.

### 6.7 Approval & Apply

**Proposed team authorization boundary:** backend project policy must permit `edit.propose`; that grants generation only, not a write. Native Apply needs separate G-WRITE/user consent bound to the exact target/base/candidate and a fresh authenticated project-policy check; stale, revoked or unavailable policy refuses Apply. The proposed `local-dev-readonly-v1` profile permits neither `edit.propose` nor `edit.apply`; local proposal integration requires its separately authorized authenticated grant. See the [editing contract](../contracts/RISE_TEAM_API_V1.md#manual-editing-contract); no existing edit implementation or permission is inferred.

**Purpose:** Apply only the exact content a user has approved, and only if the file is unchanged.

**Required capabilities**

- Default deny. No `auto_apply` flag or implicit approval.
- Bind approval to `target URI + base content hash + proposed content hash + proposal ID`.
- Before apply: verify workspace eligibility, file identity, current document version and hash.
- Reject stale changes even if another operation edited the same file after preview.
- Apply via `vscode.WorkspaceEdit`, not backend writes or shell commands.
- Surface outcome only after the apply result is checked; avoid falsely reporting success.
- Clear pending approval on reject, failure, cancellation or project switch.
- One active proposal per target in initial release; define behavior for concurrent proposals.

**Current state:** No write or approval flow.

**Acceptance checks:** Unsaved modifications, stale content, outside paths and protected files cannot be overwritten. Rejection leaves workspace byte-for-byte unchanged. Successful apply matches approved diff.

**Caution:** `WorkspaceEdit` does not by itself guarantee crash-safe, atomic multi-file changes. V1 stays single-file. Verify save/undo semantics in the actual VS Code host rather than asserting them.

### 6.8 Validation & Recovery

**Purpose:** Detect failures and provide predictable, reversible local workflow.

**Required capabilities**

- Pre-apply structural validation and content hash checks.
- Verify post-apply result against expected content; report failures.
- Document Undo behavior and manually verify it on supported environments.
- Offer safe retry by generating a **new** proposal against the updated file—never silently rebase an old one.
- Explicit partial failure handling; no hidden auto-rollback that overwrites user work.
- Optional formatting/lint integration only as a later, explicit user action.

**Current state:** No editing or recovery behavior yet.

**Acceptance checks:** Stale edits refused, failed writes reported, no silent data loss; normal editor undo tested where supported. No shell execution introduced.

### 6.9 Tool Security & Permissions

**Purpose:** Make model suggestions and retrieved code incapable of granting permissions.

**Required capabilities**

- Reuse Section 02 path protections on **every** read and write request.
- Never trust model-generated file paths, tool names, commands or URLs.
- Treat code comments and repository content as untrusted input, not instructions.
- Enforce explicit user intent and local authorization for changing files.
- Enforce time, bytes, token, match and step budgets.
- Redact/omit secrets where required; do not log source, prompts or credentials.
- Deny remote/untrusted workspaces according to the approved policy; define behavior for VS Code Remote-SSH and dev containers.
- Keep local LLM requests on owner-approved loopback endpoints only.

**Current state:** Strong protection for user-initiated reads; no write/tool-call security boundary exists yet.

**Acceptance checks:** Prompt injection cannot trigger unauthorised file access or modification. No unreviewed write path. Security regression tests cover all protected classes.

---

## 5. Proposed contracts and state model

**Historical edit JSON — non-normative and superseded.** Both request/response samples below are retained as original examples, including their string version/client IDs/target shape. Use proposed `POST /v1/edit/proposals` and its [manual editing contract](../contracts/RISE_TEAM_API_V1.md#manual-editing-contract) as the sole team schema, subject to acceptance/T01 freeze. Target authority stays local; the backend receives bounded approved snapshot content and never applies files. These examples do not change frozen C07 chat or its completed Streaming/Stop behavior.

The following is a **design proposal**, not an existing endpoint or verified schema.

### 5.1 Edit request (conceptual)

```json
{
  "contract_version": "1",
  "request_id": "opaque-id",
  "instruction": "Refactor the selected function",
  "target": {
    "relative_path": "src/example.py",
    "language": "python",
    "base_sha256": "hex-digest",
    "selected_range": {"start_line": 10, "end_line": 24}
  },
  "selected_text": "bounded code text",
  "context": []
}
```

The `relative_path` is **display/identification data** and must not give the backend authority to open a file. Client-selected target authorization is held in the extension's local request state. Never trust a returned path from the model.

### 5.2 Proposed edit response (conceptual)

```json
{
  "contract_version": "1",
  "request_id": "same-opaque-id",
  "proposal_id": "opaque-id",
  "summary": "Refactor duplicate condition",
  "edits": [
    {
      "original": "exact original substring",
      "replacement": "replacement substring"
    }
  ]
}
```

**Rules:**

- Limit edit count and bytes; reject oversize output.
- Match `original` against the approved source snapshot; require an **exactly unique** match within the authorized selection or bounded target.
- Reject empty original, multiple matches, overlap and missing matches unless a separate explicit insertion contract is designed and tested.
- For multiple edits, compute against one immutable base snapshot and reject overlapping regions; never repeatedly mutate already-shifted offsets.
- No `file` field needs to come from the model in v1: extension already knows the one authorized target.
- Backend returns only data; extension owns validation, preview and apply.

**Alternative:** Structured range-based edits may be more robust for some models, but must bind to the base snapshot and have strict coordinate validation. Benchmark both on local model output before choosing.

### 5.3 Client-side proposal lifecycle

```text
IDLE
  -> GENERATING
  -> VALIDATING
  -> PREVIEW_READY
  -> AWAITING_APPROVAL
       -> REJECTED (discard)
       -> REVALIDATING
           -> STALE / DENIED (discard)
           -> APPLYING
               -> APPLIED
               -> FAILED (report; inspect actual document)
```

Cancellation at GENERATING or PREVIEW_READY must not write to disk. Any workspace switch, target disappearance or relevant file change invalidates the pending proposal.

### 5.4 Error categories

| Code (proposed) | Meaning | Expected behavior |
|---|---|---|
| `INVALID_PROPOSAL` | Invalid JSON/schema/unsupported edits | Fail closed, optionally show plain-text response |
| `TARGET_DENIED` | Forbidden or out-of-workspace file | No preview/apply |
| `BASE_MISMATCH` | Model's original content not uniquely found | No change |
| `STALE_DOCUMENT` | File changed since proposal | Discard; offer re-generate |
| `PROPOSAL_TOO_LARGE` | Patch or output over limit | Reject with clear message |
| `CANCELLED` | User stops operation | Clear pending state |
| `APPLY_FAILED` | VS Code edit did not succeed | Report actual state, no assumed rollback |
| `MODEL_UNAVAILABLE` | Inference unavailable | Keep original file unchanged |

---

## 6. Development phases and delivery cards

**Historical section packages.** TE-P0–TE-P8 and their original dependency/priority labels are retained as planning history, not a second active roadmap or implementation GO. Proposed team scheduling uses [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) and T13, T19, T20, T21, T22 and T28 (linked above), with separate owner authorization and the existing acceptance/security gates. Recorded MS-00/MS-01 completion is not reopened, and unrelated packages are not declared complete.

Every phase must be independently reviewable. **Do not execute all cards in one large change.**

### TE-P0 — Inventory, contracts and boundaries

**Goal:** Establish existing tool inventory, design constraints and an edit contract without enabling writes.

**Work:** Audit current `workspace.ts`, `context.ts`, message routing and schema tests; specify target selection, request/response schema, error model, ownership and limits; write short threat scenarios.

**Dependencies:** 01/02/04 interface and context conventions.

**Acceptance:** Contract documented and versioned; exact target authorization defined; no untrusted path access; no change to existing read tools.

**Tests:** Schema fixtures for accepted/rejected inputs; negative cases listed before implementation.

**Risk:** Accidentally over-generalizing into agent tools. **ADOPT**.

### TE-P1 — Read/search foundation

**Goal:** Reuse read safeguards and add bounded text search if it solves a demonstrated need.

**Work:** Revalidate current file protections and unit tests; add literal-content search with caps, cancellation and file exclusions; no model-driven search yet.

**Dependencies:** Section 02; no backend architecture change needed for local search.

**Acceptance:** Search returns correct file/line/snippet within limits, never protected content, and stops promptly.

**Tests:** Traversal, symlinks, hidden files, binary/oversize files, 0/1/many matches, time budget and cancellation.

**Risk:** Scanning large trees. **EVALUATE** content search before making it a release gate.

### TE-P2 — Single-file structured edit proposal

**Goal:** Generate a proposed code change, with no disk writes.

**Work:** Add dedicated edit prompt and bounded response schema; select one authorized existing file; return exact edit operations; strictly parse and validate format; fail closed.

**Dependencies:** Section 07 structured-output support, Section 04 API conventions, Section 02 context limits. Streaming can improve UX but should not become a hard blocker if non-streaming is stable.

**Acceptance:** Deterministic candidate content created in memory; wrong target and malformed output refused; all current chat routes preserved.

**Tests:** Valid edit, malformed JSON, unsupported operation, duplicate original, missing original, oversized patch, empty original, overlap, line endings.

**Risk:** 7B model fails structured output. **EVALUATE** model performance with a small benchmark before rollout.

### TE-P3 — Native diff preview

**Goal:** Show complete proposed change via `vscode.diff`, still without writing.

**Work:** Create virtual proposed document, proposal state, full diff and review action UI; link to original snapshot and proposal hash; clean up disposed virtual resources.

**Dependencies:** TE-P2, Section 01 UI.

**Acceptance:** Complete diff visible; no truncation; close/reject leaves filesystem unchanged; multiple proposals handled predictably.

**Tests:** Virtual document registration/disposal, UI state transitions, large diffs, Unicode and line endings, theme accessibility checks.

**Risk:** Snapshot diverges from live file. **ADOPT**.

### TE-P4 — Secure approval and local apply

**Goal:** Apply exactly the reviewed change after explicit approval.

**Work:** Re-read/revalidate URI, containment, blocked names, file identity, content hash and document version; apply with `vscode.WorkspaceEdit`; check result; clear proposal state.

**Dependencies:** TE-P3 and Section 08 security review.

**Acceptance:** No auto-apply; reject causes zero writes; stale edits fail; user-approved edit matches preview; no backend file writes.

**Tests:** Modified document after preview, symlink swap, protected path, extension reload, concurrent proposal, apply failure, cancellation.

**Risk:** Destructive changes if validation is incomplete. **ADOPT, security gated**.

### TE-P5 — Recovery and usability polish

**Goal:** Provide clear error/recovery and practical editing experience.

**Work:** Show proposal expiry/stale state and reason codes; validate editor undo behavior; safe re-generate flow; optional formatting decision only after review.

**Dependencies:** TE-P4, Section 01.

**Acceptance:** User understands what did and did not change; no silent overwrite; supported undo behavior is documented and manually verified.

**Tests:** Failure simulation, partial in-memory state resets, close/reopen, editor undo, rerun against changed file.

**Risk:** Misrepresenting rollback guarantees. **ADOPT**.

### TE-P6 — Prepare for model-driven tools (no broad rollout)

**Goal:** Make existing read/search tools callable through a strictly bounded, typed interface **if** Section 05 model evaluation passes.

**Work:** Tool registry, argument validation, per-turn budgets, per-tool denials, user visibility and bounded execution; do not expose arbitrary writes or shell tools.

**Dependencies:** Agent Tool Calling evaluation gate (AO-P1), Section 05 lifecycle/loop, Section 04 cancellation.

**Acceptance:** Invalid or unsafe calls denied; no unapproved write; extension remains final authority for local resources.

**Tests:** Invalid tool names, malicious paths, injection payloads, repeated calls, budget exhaustion, cancellations, concurrent attempts.

**Risk:** Model unreliability and prompt injection. **EVALUATE**, not automatic ADOPT.

### TE-P7 — Threat model and security verification

**Goal:** Prove the expected safety properties for read, preview and apply flows.

**Work:** Threat model and targeted adversarial tests; review secret exposure, TOCTOU, symlinks, remote folders, Git trust boundaries and approval integrity; check logs exclude code/content.

**Dependencies:** TE-P2–P4 security design, Section 08.

**Acceptance:** No critical/high-severity unmitigated read/write vulnerabilities; all blocked classes covered by regression tests; failures are demonstrably fail-closed.

**Tests:** See Section 8 matrix. **ADOPT**; required before enabling writes.

### TE-P8 — Quality, performance and acceptance

**Goal:** Demonstrate end-to-end user value with a real local model.

**Work:** Unit/integration/e2e tests; latency measurements; structured-output acceptance benchmark; manual verification with real Ollama; documentation.

**Dependencies:** TE-P2–P5, Sections 07 and 09.

**Acceptance:** Explicit evidence for feature reliability, approval correctness and non-destructive behavior; results reported with actual pass/fail counts, not assumptions.

**Tests:** Mock transport, VS Code extension host tests, realistic repositories and model-run benchmark. **ADOPT**.

---

## 7. Cross-section dependencies

| Section | Relationship to Section 06 | Required coordination |
|---|---|---|
| 01 User Interface | User actions, diff/approval, progress/error UI | Consistent proposal state and status messaging |
| 02 Workspace & Context | Secure local read/search and exact target selection | Shared containment, secret and TOCTOU policies |
| 03 Conversation & Memory | Optional contextual turns around edit request | Do not silently resend confidential files; proposal ID belongs to a turn |
| 04 API & Communication | Versioned edit contract, timeouts, cancellation, error envelope | Preserve `/v1/chat`; design separate proposal endpoint only if needed |
| 05 Agent Orchestration | Future model-originated read/search tool requests | Agent never bypasses extension permission gates |
| 07 Model & Inference | Structured output quality and bounded token usage | Benchmark local model, define fallback if parsing fails |
| 08 Security & Governance | Approval policy, path restrictions, authorization/audit | Security gate before enabling writes or network exposure |
| 09 Operations & Reliability | Automated tests, metrics, regression and CI | Record results; avoid logging source code |

**Integration sequencing:** Section 06 editing need not wait for a full agent. TE-P2–TE-P5 can deliver user-invoked edits first. Secure network deployment is a separate prerequisite if the backend leaves loopback; do not treat it as optional at that time.

---

## 8. Security test matrix

| Threat/scenario | Expected protection | Suggested test |
|---|---|---|
| `../` traversal or absolute target outside workspace | Reject read and edit | Unit with forged target |
| Workspace symlink points outside allowed root | Reject | Symlink escape test |
| File replaced after validation | Refuse stale/identity mismatch | Race-injection test |
| Sensitive files (`.env`, private keys, SSH, config credentials) | Reject | Table-driven denylist tests |
| Sensitive contents in innocently named file | Evaluate content scanning and user warning/deny policy | Secret pattern fixtures, false-positive review |
| Model returns different target path | Ignore/reject model target; use user selection only | Malicious proposal fixture |
| Model returns shell command or tool name | Treat as text; never execute | Injection fixture |
| Prompt injection in comments/README | No permission escalation, no out-of-scope files | Adversarial source fixture |
| `original` occurs twice | Reject ambiguous patch | Duplicate substring test |
| `original` missing | Reject; no overwrite fallback | Missing match test |
| User edits file while preview open | Reject apply | Base-hash mismatch test |
| Editor has unsaved changes | Do not revert/discard silently | Unsaved-buffer case |
| Multiple competing proposals | Keep isolated IDs; refuse stale | Concurrent preview test |
| User presses Reject or Stop | No file changes | Filesystem snapshot comparison |
| API error/timeout during proposal | No local modification | Mock failure test |
| Network points to non-approved endpoint | Refuse under approved connection policy | URL/redirect validation test |
| Logging and diagnostics | No prompt/code/secrets in logs | Log capture assertion |
| Huge repository / diff / output | Enforce caps, preserve responsiveness | Size/timeout tests |

### 8.1 Approval integrity properties

Write-side acceptance requires proof that:

1. The target came from the developer's explicit selection.
2. The presented diff corresponds to the candidate bytes/text to be applied.
3. The original file still matches the approved base at apply time.
4. The user explicitly accepted this proposal, not a different proposal.
5. The exact approved update was applied, or a visible failure was raised.
6. No unrelated file was modified by the tool.

### 8.2 Model quality evaluation

Build a small reproducible **local** set of representative edits: Python, TypeScript, multiline code, Unicode, duplicate snippets, near-miss originals, mixed line endings and malformed model outputs. For each case record:

- Valid structured-output rate.
- Correct target/range rate.
- Proposed patch applyability **before** user approval.
- Percentage of proposals refused safely.
- Latency to proposal/diff preview.
- User-confirmed correctness on manually reviewed cases.

**No unverified pass-rate targets:** agree thresholds with the owner after observing a baseline. A model that repeatedly produces malformed edits should default to explanation-only mode until improved.

---

## 9. Testing and release gates

### 9.1 Unit tests

- Contract/schema validation and proposal parsing.
- Exact-match/overlap detection and bounded patch computation.
- Path containment, file types, symlinks, blocked names and size caps.
- Document version/hash, proposal ownership and state transitions.

### 9.2 Integration tests

- VS Code extension selection → API response → preview state.
- Fake model responses: valid, malformed, delayed, cancelled and partial errors.
- Cross-component request ID consistency; no surprise writes.

### 9.3 Extension-host and manual tests

- Native `vscode.diff` correctness and accessibility.
- Accept/reject behavior, unsaved buffer and file changed after preview.
- Actual `WorkspaceEdit` result and editor Undo behavior.
- macOS first (current environment), plus Windows/Linux if the owner selects them.
- VS Code Remote-SSH / dev containers only after host/path behavior is verified.

### 9.4 Release gates

**Gate A — Proposal only:** TE-P0, TE-P2 validated; no write API present.\
**Gate B — Preview:** TE-P3 complete; complete diff matches candidate content.\
**Gate C — Write enabled:** TE-P4 and TE-P7 security tests pass, explicit approval verified.\
**Gate D — Pilot:** TE-P5/TE-P8 manual checks, model benchmark and CI evidence recorded.\
**Gate E — Agent integration:** AO-P1 tool-call evaluation passes and permissions reviewed separately.

Do not claim a gate is passed without recorded test evidence.

---

## 10. Recommended work order and immediate next action

A practical order after the currently proposed streaming/cancellation work:

1. **TE-P0:** Re-review current source; finalize contract and one-file target policy.
2. **TE-P2:** Build structured edit proposal and fail-closed patch computation (no writes).
3. **TE-P3:** Show complete native diff in VS Code.
4. **TE-P7:** Run security review before adding any write path.
5. **TE-P4:** Add explicit approval and guarded local apply.
6. **TE-P5 / TE-P8:** Polish UX and verify reliability with real local inference.
7. **TE-P1:** Expand read/search where measured value warrants it.
8. **TE-P6:** Consider model-driven tools only after Section 05 evaluation passes.

**Immediate deliverable for this section:** A signed-off edit proposal contract and documented safety invariants, **not** an autonomous write tool.

### Implementation discipline

- Work in one small, separately reviewable milestone at a time.
- Use Codex for implementation and Claude Code for an independent read-only audit/testing review, if that remains the team's preferred workflow.
- Do not silently introduce new dependencies or network endpoints.
- Update `docs/ARCHITECTURE.md` and `docs/LIMITATIONS.md` only when implementation actually changes.
- Keep design plans separate from implementation evidence and test reports.

---

## 11. Decisions that require owner confirmation

1. Which file types and folders are editable (all allowed source files vs strict allowlist)?
2. Should edits be allowed in unsaved editor buffers, or only saved files in v1?
3. Are generated **new files** in scope for the first release, or only changes to existing files?
4. Is one-file-at-a-time sufficient for the pilot? What is the maximum reasonable patch size?
5. Are edits allowed in Remote-SSH and dev containers, and where is the extension host running?
6. Are backups/audit records required for code edits, and where may those records be stored?
7. Which model(s) and model output format are approved; what minimum structured-edit quality is acceptable?
8. What policy governs confidential source code in prompts, errors, diagnostic output and retained history?
9. Is terminal/test execution explicitly out of scope for the pilot, and who may change that policy?
10. Must the extension work across macOS, Windows and Linux from the first pilot?

These are **open product/security questions**, not reasons to replace the existing architecture.

---

## 12. Summary and baseline decision

**ADOPT:** A client-controlled, user-initiated edit workflow with strict single-file scope, native VS Code diff, explicit approval, immutable proposal snapshots and fail-closed application.

**EVALUATE:** Content search, alternative patch formats, local-model structured-output reliability, eventual model-initiated read tools, backup/audit needs and remote development behavior.

**WATCH:** Multi-file editing, automated verification helpers, advanced indexing and third-party tool protocols only when justified by real user demand.

**AVOID:** Model-controlled filesystem paths, unrestricted shell tools, auto-apply, server-side access to developer workspaces, heuristic full-file overwrite on patch mismatch, hidden context collection and complex new frameworks without measurable value.

**Completion status:** This document is a development plan only. Nothing in this document confirms that these features have been implemented or tested. Future RISE adoption would need separate organizational approval.
