# RISE Local AI Coding Assistant — 06 Tools & Code Editing

**Document ID:** RISE-DOMAIN-06  
**Revision:** 1.0 — rebuilt technical design, 2026-12-10  
**Status:** Proposed for team review; not implementation authorization or executed evidence.  
**Repository destination:** `docs/development-plan/06_TOOLS_CODE_EDITING.md`

## 1. Purpose and authority

Provide a small, protected read-only tool surface and a separate, deterministic manual code-editing workflow in VS Code. Let the model propose a change to one explicitly selected existing file, let the extension validate and preview the complete candidate, and permit modification only after the applicable policy, security gate and native user approval. Preserve existing workspace protections and frozen chat compatibility.

This document describes domain responsibilities and technical behavior, not a second API contract, task roadmap, or authorization record.

| Authority | Revision | Responsibility |
|---|---|---|
| `RISE_MASTER_PLAN_v4.md` | v4 | Product scope, architecture, capabilities, decisions and gates |
| `RISE_DEVELOPMENT_CARDS_v3.md` | v3 | Executable scope, dependencies, tests and acceptance |
| `RISE_TEAM_API_V1_v3.md` | v3 | Proposed sole shared team API v1 and internal interfaces; acceptance through T01 |

Principal inputs: Master Plan §§3–4, 6, 7.1, 7.3–7.4, 8–12 and 14; Cards T04, T13, T14a/b, T15a/b, T19–T22, T24 and T28; Team API §§4, 6, 8–9, 11–15. T29 is later, separately gated. Preserve the frozen legacy and C07 boundaries and evidence in `../tasks/C07_TASK_CONTRACT.md` and `../VERIFICATION.md`. Exact wire fields, numeric bounds, state transitions and error codes are governed by the contract, not redefined here. Resolve conflicts with the team before affected work. Use card IDs rather than obsolete per-card paths; settle canonical document placement during baseline adoption. Existing security controls and Harness restrictions remain until an accepted replacement exists.

## 2. Scope and reported baseline

| Area | Reported existing behavior | Target first-release behavior |
|---|---|---|
| Workspace tools | User-initiated filename search, explicit context and protected reads | Shared bounded host-side policy, typed read-only registry and literal content search |
| Agent tools | No implemented model-driven registry or execution loop | Evaluated, permissioned read-only tool calls and observations |
| Code suggestions | Ordinary chat/model output; no structured proposal workflow | Versioned structured proposals for one user-selected permitted existing file |
| Patch and preview | No implemented candidate validator or native diff | Exact in-memory candidate and complete read-only native diff |
| Apply and Undo | No authorized product write capability | Explicit native approval, fresh permission, guarded single-file edit and verified Undo after G-WRITE |
| Authorization and diagnostics | Loopback prototype, limited diagnostics | Authenticated project policy and safe, correlated evidence; restricted mode remains read-only |

The baseline is reported in the governing documents, not freshly verified in this authoring step. Reinspect source, tests and exact accepted contracts at the card snapshot.

**Exclusions:** model-controlled writes, arbitrary paths, backend access to developer files, new-file and multi-file edits, automatic apply, shell/terminal/subprocess, package installation, product test execution, cloud inference, external diff services, a second tool implementation and durable proposal storage. Auto Mode and Web Search are subsequent work only.

## 3. Tools and editing architecture and ownership

```mermaid
flowchart TD
  U[Developer] --> H[VS Code extension host]
  H --> R[Shared protected read-only tools]
  R --> W[Allowed workspace files]
  H --> S[Explicit target and base snapshot]
  S --> B[FastAPI authorization and proposal validation]
  B --> M[Approved model through neutral adapter]
  M --> B
  B --> V[Host proposal validation and candidate]
  V --> D[Native read-only diff]
  D --> A{Explicit native approval}
  A -->|Reject or close| X[Discard without write]
  A -->|Approve| P[Fresh server permission and local revalidation]
  P -->|Denied or stale| X
  P -->|Allowed after G-WRITE| E[Single-file WorkspaceEdit]
  E --> C[Verify buffer and guarded Undo]
```

| Boundary | Responsibility |
|---|---|
| Webview | Present safe text, tool activity and outcomes; never hold credentials or grant write authority |
| Extension host | Own local roots, consent, protected reads, tool execution, target URI, snapshot/candidate, native approval, local permission checks, Apply and Undo |
| Backend | Derive identity, enforce project/operation policy and budgets, validate requests/proposals, issue bound identifiers/permission decisions, maintain only approved ephemeral state, supply versioned prompt |
| Provider / model | Produce structured tool or edit proposals through approved provider-neutral capability; no local file execution or approval |
| Development Harness and CI | Independently exercise security and correctness on disposable fixtures; no product test-running tool |

Read-only Agent tools and manual editing are different paths. The Agent controller remains in the extension host (Domain 05). Manual proposal generation is independent of the Agent loop and T12 history; neither grants access to the other. The backend never resolves client-supplied paths or directly opens the developer's filesystem. Model text, tool observations, webview messages and repository content are untrusted.

## 4. Functional design

### 4.1 Protected read-only registry

Reuse the protected workspace layer described by Domain 02; do not create an alternate less-restricted read path. Under Team API §8.2 the proposed neutral registry contains the following tools:

| Tool | Purpose and boundary |
|---|---|
| `list_files` | Bounded listing in a consented root/directory; names only |
| `search_filenames` | Bounded literal filename query; names only |
| `read_file` | Read whole approved bounded text from one root-relative target, with source label |
| `search_content` | Bounded literal text matches with relative path, line and snippet; same protected read checks |

Use the contract's closed arguments, tool-specific results, call IDs and ordered observations. No extra arguments, arbitrary options, limit overrides, glob/regex engine or executable textual pseudo-calls. Root aliases distinguish multiple roots; host resolves actual permitted paths. Reject absolute/URI/drive/UNC paths, unsafe separators, traversal, invalid names, unknown roots, symlink escapes, special/binary/oversize/private-key and blocked targets. Preserve race defenses and platform-equivalent checks. D-12 governs content secret policy; do not claim perfect detection. Enumeration/search limits are explicit, not silent file clipping or scope expansion.

Filter the registry by server policy and validate arguments on both sides; the host independently checks current local policy, root scope, consent and remaining budget immediately before each read. Execute only allowed slots from a complete validated tool batch and its awaiting-observations terminal; rejected slots cannot execute. Return only contract-valid bounded results or typed safe denial/failure; no raw exception or denied content. Preserve ordered correlation, cancellation, revocation and expiry under Domain 05 and Team API §§8–11. No implicit attachment or broad scanning. G-AGENT and evaluated D-11 profiles precede actual model-initiated use; separately approved deterministic fixtures can precede activation.

### 4.2 Manual edit eligibility and source snapshot

Require real authenticated project permission `edit.propose` and explicit user selection of one existing permitted file. Restricted Local cannot grant proposal or Apply permission; failed authentication cannot fall back to Restricted Local. Remote access needs applicable G-REMOTE approval. The host checks approved root, write-target policy, source/dirty state, consent, secret policy, selection and bounds before sharing the snapshot. D-07/D-08/D-12 decide applicable source, target and confidentiality details; read access alone is not write eligibility. Unknown or prohibited targets fail closed.

Keep the actual target URI local. Use the contract's fresh opaque `target_ref`, exact base SHA-256, document version, approved source, encoding, line endings and optional authorized range. The backend checks permission, schema, size, digest consistency and evaluated model capability without opening a path. Account the full input, system prompt and expected output against approved body and model context limits. Never silently trim the user's selected code. Exact encoding and line-ending convention must be reviewed; the proposed contract uses UTF-8 and LF/CRLF, rejecting mixed/unknown endings unless approved. Do not silently normalize bytes or choose a new target.

### 4.3 Structured proposal and candidate validation (T19)

Use the proposed `/v1/team/edit/propose` contract (§13). Backend owns the versioned system prompt and provider-neutral structured-edit request. Only an evaluated profile with the required capability may generate a proposal; no hidden model/runtime fallback. Backend validates the closed output and binds the server-issued proposal identity to the original request, current policy, profile, prompt and snapshot. A model cannot supply target path, approval, user identity or executable action. Treat explanation-only output as a distinct non-edit outcome if approved by D-10; malformed output otherwise receives a typed `invalid_proposal` error. A plain-text suggestion never becomes executable edits.

The host independently validates the response binding and constructs a complete candidate in memory:

1. Verify current session/project, target reference, base digest, document version, proposal ID and applicable limits.
2. Check schema, edit count/bytes, nonempty exact `original` strings, allowed replacement text and authorized range against the same immutable base snapshot.
3. Require exactly one match per original in that base. Reject missing/ambiguous matches, overlap and invalid range. Empty replacement is allowed for deletion within the eligible existing file; empty original is not allowed.
4. Construct the exact full candidate from nonoverlapping edits against the base; preserve approved encoding and line endings. Check final size and compute candidate SHA-256.
5. Keep bounded ephemeral local base/candidate and proposal binding. Refuse mismatched, stale, malformed or oversized input without any write or full-file overwrite fallback.

Candidate computation is a deterministic check, not execution or a correctness guarantee. T19 records Proposed when a valid proposal exists and Not Tested absent qualifying evidence; no diff implementation or actual Apply under T19. D-10 and T14 determine measured edit quality and fallback policy.

### 4.4 Native diff preview (T20)

Use the native VS Code diff editor with read-only virtual documents representing the exact entire base and candidate; no temporary workspace files, external service, truncation or hidden changes. Bind the preview to proposal ID and base/candidate hashes. Make the target and proposed status clear, with safe native review controls. Rejection or close discards pending proposal state without writing. Clean up virtual documents when the proposal is no longer active.

Isolate concurrent/late proposals. Invalidate pending proposals and approval on reload, New Chat, identity/project/endpoint change, stale/changed/dirty state or policy invalidation. Do not let a previous approval carry to another candidate. T20 coordinates with T21; preview cannot grant permission and has no functional write path.

### 4.5 Write policy, native approval and fresh permission (T21)

Extend the existing host policy with the reviewed D-08 allowed/denied target matrix and execution-adjacent denylist. Preserve realpath, identity, race, source, version and protected-content checks; do not treat read permission as write permission. Threat-model malformed model output, spoofed UI, symlink replacement, stale/dirty targets, replay, revoked access, concurrent proposals and reload. Unknown policy fails closed.

Bind explicit native approval to all five values: `proposal_id`, actual target URI, base SHA-256, document version and candidate SHA-256. A server grant, model instruction, chat message or webview event alone cannot constitute native consent. Recheck approval and snapshot after any intervening state change; stale approval is invalid.

The proposed `/v1/team/edit/permission` interface (§13) separately authorizes `edit.apply` or `edit.undo` for the actual authenticated principal/project and matching proposal binding. Server decision has finite validity; host binds it to the exact local operation and consumes it once. Reject expired, revoked, forged, foreign, stale or replayed decisions and conflicting reports. No unchecked cached grant. Backend may retain only approved short-lived binding/decision metadata; no durable proposal content. Candidate/base digests are sensitive internal metadata, not log fields. Review the proposed ephemeral binding registry or equivalent authenticated mechanism through T01/T19/T21; a client-supplied proposal ID alone is insufficient. Purge on applicable invalidation/expiry/terminal state under the reviewed contract. D-03/D-08/D-09/D-11/D-13 determine unresolved timing, state and audit details.

**T21 is refusing-stub work only.** Even an otherwise valid attempt must not mutate files or buffers. Submit threat model, matrix and adversarial no-write evidence for a written G-WRITE decision by the applicable authority. No working `WorkspaceEdit`, permissive stub or self-approval in T21. T22 implementation requires accepted T21 and written G-WRITE, not merely a green test or an approved card.

### 4.6 Apply, Reject and verified Undo (T22)

After the gate, immediately before the approved Apply, revalidate realpath/identity, target matrix, current project permission and decision validity, native consent, document version, exact base/candidate hashes, encoding and current source state. Fail closed on dirty/stale/changed/unauthorized state, race or any mismatch. Use a single-existing-file VS Code `WorkspaceEdit` only. D-09 proposes buffer-only Apply with user-controlled save; no direct disk write or silent save unless expressly reviewed. Do not assume a VS Code API success flag proves exact content or on-disk persistence.

Verify the actual resulting buffer equals the candidate before reporting a verified result. Reject/close must cause zero changes. Handle failed or partial application with truthful status and reviewed recovery; do not silently overwrite later edits or unrelated work. For Undo, enforce current permission and the reviewed binding/lifecycle and verify the current state permits safe restoration of the original base. Verify the restored buffer exactly equals base; refuse stale Undo that would overwrite unrelated user work. Distinguish buffer verification from disk state and from test execution. Test actual VS Code save/undo behavior on approved supported hosts.

### 4.7 Outcomes, diagnostics and later scope

| Label | Required evidence |
|---|---|
| Proposed | Valid proposal exists; no modification implied |
| Applied | Authorized operation actually applied the change |
| Checked | Specific deterministic check completed, with scope/result identified |
| Tests Passed / Tests Failed | Trusted actual independent test evidence for the relevant snapshot |
| Not Tested | No qualifying test execution is evidenced |

Keep these labels independent from operation lifecycle (completed/failed/stopped/denied). Labels can coexist, e.g. Applied + Checked + Not Tested; a validated candidate is not a successful Apply and a verified buffer is not passing tests. Report rejected, stale, partial, denied or failed outcomes without claiming a successful change. Never derive outcomes from model prose. Product has no shell or test execution tool.

Use the shared diagnostic contract and L-05/L-06 with applicable L-01–09: correlate proposal, preview, approval/refusal, Apply, check, Undo and failure using approved safe metadata and typed codes. Keep credentials, raw paths, source, prompts, diffs, hashes and transcripts out of default logs; D-13 controls persistence/access/retention and any separately approved content policy. Host outcome records are not independent attestation or authorization. Verify all sinks with synthetic sentinels. Do not log secrets even under approved content logging.

T29/CAP-64 remains later, separately gated. Automatic application requires accepted full T08/T21/T22, reviewed D-08/D-09 scope and G-WRITE, explicit enablement, equivalent validation, fresh permission, verified Undo and dedicated regression/security evidence. Existing permitted files only; multi-file scope open and excluded now. No new files, multi-step autonomous operations, product test execution or shell. First release does not depend on T29 or T30.

## 5. Delivery traceability

This mapping is explanatory, not an alternative dependency graph. The Development Cards own all exact prerequisites, acceptance and authorized paths.

| Cards | Contribution | Principal requirements |
|---|---|---|
| T04, T08a/b | Shared local safety, consent and effective project permission | CAP-15–19, CAP-21–22, CAP-63 |
| T13, T15a/b, T28 | Closed registry, protected read/search and ordered observations | CAP-15, CAP-17–18, CAP-35, CAP-63 |
| T14a/b | Evaluated structured tools/edits, limits and scoring | D-10, D-11, G-AGENT as applicable |
| T19 | Structured edit proposal and exact in-memory candidate | CAP-24, CAP-29–30 |
| T20 | Complete native preview; no write | CAP-31 |
| T21 | Write policy and refusing stub; gate evidence | CAP-32–33, CAP-54, G-WRITE |
| T22 | Explicit native Apply/Reject and verified Undo | CAP-32–34, CAP-57, G-WRITE |
| T17/T18, T24/T25 | Evidence-based outcomes, UI and integrated regression | CAP-11–14, CAP-54–55, CAP-57; applicable GUI checks |
| T29 (later) | Separately approved Auto Mode | CAP-64, D-08/D-09, G-WRITE |

T19 requires full T08 and explicit authenticated `edit.propose` plus its exact card prerequisites. T19 → T20 → T21 → written G-WRITE → T22. Read-only Agent delivery is not dependent on manual editing. Coordinate shared host routing, policy, prompt and provider changes under Master Plan §9.2 and common card rules. No permanent role assignments, added dependencies or work authorization from this document.

## 6. Verification and acceptance

| Verification focus | Expected evidence |
|---|---|
| Registry and reads (F02/F03/F06) | Closed schemas, bounded exact results, blocked paths, no implicit sharing, ordered observations, denied/revoked/late actions refused |
| Proposal/candidate (T19/F09) | Correct exact-match edits, deletion with nonempty original, rejected duplicate/no-match/overlap/empty original/invalid range/encoding/budget, stable base/candidate hashes, zero writes |
| Preview (T20/F09) | Entire exact snapshot/candidate diff, read-only virtual docs, no hidden truncation, rejection/close/reload/stale/concurrent cleanup, unchanged workspace |
| Write policy (T21/F09) | Approved target matrix, symlink/race/spoof/replay/revoke/dirty/stale refusal, five-value approval binding, refusing stub changes nothing even with valid request |
| Apply/Undo (T22/F09) | Written gate, current permission, one eligible existing target, exact buffer candidate/base checks, unrelated files unchanged, no stale Undo or false success on failure |
| Model and prompt (T14/F07/F12) | Evaluated profile and D-10 scoring/fallback; trusted ground truth, scope and real capability evidence; no unsupported fallback |
| Diagnostics (F10) | Safe L-05/L-06 and other applicable events; sentinel leakage tests on success, denial, failure, cancellation and exception paths |
| Integrated regression (T24/T25/F01/F12) | Frozen contracts, project isolation, existing read/context/Stop/UI behavior, exact applicable GUI criteria and evidence-based outcomes |

Use deterministic synthetic fixtures and existing Python/TypeScript tests first, approved installed real local model for local capability integration, and actual approved RISE target for required compatibility, isolation and capacity. T14 adapts research tasks to allowed read-only or manual single-file proposal scope; no research-only tool or auto-approval is inherited. Predeclare ground truth, thresholds, repeats, prompt/profile, expected and forbidden state changes; independently score actual observed behavior. No mock/local PASS establishes RISE compatibility. Actual-target tool NO-GO blocks T23 and unchanged first release.

All applicable SI-01–SI-10 plus project isolation, QG-01–08, L-01–09 and release gates remain binding. T25 uses exact G01–G11 criteria from preserved evidence, not newly invented definitions. Capture exact snapshot, command/cwd, environment, actual outcomes, warnings and safe evidence under common Definition of Done; manual GUI and actual-target evidence remain outstanding where not executed. Separate human review is mandatory; AI review is supplemental subject to D-24. No unresolved Critical/High finding silently waived.

## 7. Decisions and review constraints

- D-07/D-08/D-09: source and dirty-buffer behavior, existing-file target policy, execution-adjacent exclusions and save/Undo semantics remain open; buffer-only/user save proposed, not authorized by this document.
- D-10/D-11: edit scoring, explain-only fallback, evaluated capability/profile and finite limits remain subject to T01/T14 and applicable approvals. No numeric defaults are invented here.
- D-03/CAP-63/D-22: current identity, operation permissions, revocation and one-use decision semantics require reviewed contract, T07a/T08 decisions and applicable written team scope. G-AGENT and G-WRITE are distinct gates; G-REMOTE applies to remote use.
- D-05/D-06/D-12/D-13/D-24: approved consent, confidential data sharing, secret policy, safe evidence and diagnostics, retention and developer-AI permissions remain binding. No unapproved external disclosure.
- D-17/D-23: platform/VS Code support and actual GUI, race, save and Undo behavior require qualifying evidence; no cross-platform claim from source review alone.
- T29/T30 remain later; no auto-write, multi-file/new-file work, external search or runtime execution is introduced in the first release.

**Design decision:** ADOPT existing host-side protected tools, deterministic candidate validation and native diff/approval with fresh policy and exact-state checks. Benefit: bounded authority, smaller blast radius, testable changes and no extra service. Trade-off: exact-match edits may be refused more often, and concurrent buffer changes require regeneration or safe refusal; this is preferable to ambiguous overwrites. EVALUATE model edit quality and finite permissions under the governing cards. AVOID autonomous write tools, custom diff infrastructure, new frameworks, and speculative durable proposal/rollback stores. The relevant AI Engineering Playbook and Technology Catalog principles support deterministic authorization, least privilege, human approval and verified recovery; they do not add requirements or dependencies to the agreed product.

**Review status:** Newly authored from the three specified planning revisions, following the Domain 01–05 format without using the superseded Domain 06 as design authority. No product code edits, tests, builds, inference, exact repository path validation or independent acceptance were performed. Canonical document placement, actual frozen contract compatibility, T01 acceptance, outstanding decisions and replacement Harness remain pending. The three governing documents are unchanged.
