# RISE Local AI Coding Assistant — V1 Development Cards

**Current-status clarification — supersedes historical status summaries below.** **C07/MS-01: CLOSED — Owner-approved, 2026-11-27**, under C07-REV-GUI-01. The [recorded closure](docs/VERIFICATION.md#11-c07ms-01-closure-2026-11-27) includes the automated regression correction; references below to an unresolved automated-test closure blocker are historical and superseded. G01–G11 remain **UNVERIFIED**, mandatory before MS-11/V1 closure, any pilot or organizational deployment. The original C07–C18 draft and its acceptance criteria are historical and do not supersede proposed [Master Plan §18](docs/development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) or its 30 team cards. §18 remains **NOT OWNER-ACCEPTED**, team governance is inactive, and all team cards remain **PLANNED / NOT AUTHORIZED**.

**Current authority.** The owner has adopted the Master Plan as the working personal-development roadmap, with CI mandatory for V1 completion. This draft’s `dd407a9` traceability, provisional card numbering and historical status are retained; adopting the Master Plan does not authorize these individual draft cards. RISE policies/organizational approvals apply only if future RISE adoption is proposed.

**Status:** DRAFT — NOT APPROVED / NO IMPLEMENTATION AUTHORIZATION  
**Basis:** Committed `docs/development-plan/00_MASTER_PLAN.md` at `dd407a9` (`dd407a92ef8933aa86d722a5f4b62c5f9f2a2c19`), including owner-committed V1 requirements and §9.5 L-01–L-09 diagnostics (proposed / UNVERIFIED).  
**Scope:** Historical V1 draft cards for MS-01 through MS-11 plus parallel MS-CI, mandatory for V1 completion. The current owner-accepted MS-01 disposition below does not authorize any remaining card.  
**Project boundary:** This is the independently developed, personally owned Local AI Coding Assistant, distinct from the separate Personal AI Coding Agent project. RISE-branded filenames/titles are retained; they do not establish ownership or sponsorship.  
**Authority:** Codex implements and tests; Claude independently reviews read-only; the owner approves every card and milestone. No approval transfers automatically to the next card.  
**Historical state (superseded by the clarification above):** MS-00 remains closed. C07 implementation is committed and MS-01 was owner-accepted on 2026-11-27; the approved C07-REV-GUI-01 transfers G01–G11 to UNVERIFIED mandatory MS-11/V1 verification. The final C07 review is owner-reported; the Low automated-test gap’s disposition remains the closure blocker. The other cards remain DRAFT and unauthorized. This document’s historical summaries do not supersede frozen contracts or establish policy-compliant closure; see [verification §9](docs/VERIFICATION.md#9-approved-ms-01-criteria-revision-and-final-review).

**Numbering:** Every C07–C18 label below is provisional; the owner assigns the actual card number in approval order (Master Plan §12), including the parallel CI card. Labels do not imply authorization or a fixed execution order.

## Rules common to every card

1. Before implementation, freeze an owner-approved task contract: exact scope, files, dependencies, test cases, evidence and acceptance. Approval of the draft alone does not open a milestone.
2. Preserve VS Code Extension → stateless FastAPI → local Ollama/model and all existing behavior. Extension remains the only workspace reader/writer. No cloud AI, model shell access, unrestricted filesystem tools or auto-apply.
3. Changes outside a card's scope, new dependencies, new network endpoints or security-policy relaxations need explicit owner authorization. Maintain the existing `/v1/chat` contract.
4. Run relevant existing and new automated tests, and manual real-model checks where specified; record commands, commit, versions, pass/fail/skip and observed limitations. **UNVERIFIED** must never be reported as PASS.
5. End-to-end diagnostic events must be safe and consistent with §9.5 L-01–L-09. Never log code, prompt/response text, transcript, file content, sensitive paths or secrets. Persistent logging remains off until the unresolved D-13 policy is approved.
6. Claude reviews code, security and architecture independently, read-only; Critical/High issues require owner-authorized remediation or explicit owner acceptance; owner signs off each milestone before moving forward.
7. Each card incorporates its **complete** corresponding Master Plan §12.1 milestone at baseline `dd407a9`: scope, exclusions, dependencies, security checks, automated/manual tests, acceptance and milestone-specific DoD, plus §12 DoD-Common items 1–8. Summaries below do not replace or waive those requirements. Apply §6.2 capability acceptance, §9.3 V1 exit gates, §9.5–§9.6, §13.1 QG-01–QG-08 and §13.2 SI-01–SI-10; check gates applicable to the current stage without inventing passed evidence for future functionality.
8. Nothing in these drafts resolves C-09, D-13, D-06–D-12 or Enterprise gates. No V1 card authorizes Enterprise deployment, an Agent Engine or model-selected Agent Tools.

---

## C07 (provisional) — MS-01: Streaming and Cancellation

**Traceability (`dd407a9`):** Master Plan §12.1 **MS-01** (complete milestone and its DoD); capabilities: CAP-02, 03, 04, 05, 06 (new error cases), 10, 39 (stream), 40, 61 (partial). §6.2; §13.1 QG-01–QG-08; §13.2 SI-01–SI-10; §12 DoD-Common (1–8).

**Status:** Historical proposal, implemented under the separate frozen [C07 contract](docs/tasks/C07_TASK_CONTRACT.md). Implementation is committed; owner acceptance is recorded on 2026-11-27. The final C07 review is owner-reported; its Low automated-test gap still requires disposition against unchanged automated criteria. The [closure amendment](docs/tasks/C07_CLOSURE_AMENDMENT_PROPOSED.md) is owner-approved under §4.1; G01–G11 are UNVERIFIED mandatory MS-11/V1 checks. The original acceptance summary below is retained unchanged.

**Objective:** Display output as generated and stop active generation safely, without changing legacy chat.

**In scope:** Versioned stream events (`start`, `token`, `done`, `error`) with authoritative request ID and exactly one terminal event; in-band `error` after the response starts; `finish_reason` reports length cut-off and a maximum event size is specified; `LLMProvider.stream()` beside preserved `generate()` and Ollama stream handling; `POST /v1/chat/stream` reuses unchanged `ChatRequest` and existing middleware; idle timeout on the stream path; SSE client parser and UTF-8 safe rendering; request state machine; per-view one-active-request guard; Stop, busy-state UX and cancellation propagation; distinguish completed, failed and stopped partial output. Preserve context/overflow checks, CSP and redirect/loopback rules.

**Out of scope:** Conversation history, code edits, model-selected tools, queue/cap, full logging overhaul, new framework, auth/TLS or remote access.

**Tests/evidence:** Fake-provider ordering/terminal/error tests; Unicode and split-frame parser tests; timeout/disconnect/abort tests; stale-event and double-Send checks; existing `/v1/chat` regression. Real Ollama: visible first token before completion, Stop behavior, upstream termination observed as YES/NO and measured, backend/model interruption, hidden/reopened view, first-token timing.

**Acceptance:** Stream is incremental; Stop returns controls to usable state; no overlapping requests or duplicate terminal outcomes; all relevant existing suites pass. A failed upstream stop is FAIL unless the owner explicitly accepts the measured limitation. In every manual run text precedes completion; 100% of defined fault-injection cases reach exactly one terminal state; all tests passing at MS-00 still pass. Record TTFT with/without pre-check; keep window/overflow checks. The event contract is committed, measurements recorded and LIMITATIONS updated per MS-01 DoD. Privacy/security rules remain intact. Claude read-only PASS and owner approval required.

---

## C08 (provisional) — MS-02: Safe Diagnostic Logging, Readiness and Admission Control

**Traceability (`dd407a9`):** Master Plan §12.1 **MS-02** (complete milestone and its DoD); capabilities: CAP-57, 07, 08, 13, 06 (busy), 61, 51 (defaults). §6.2; §13.1 QG-01–QG-08; §13.2 SI-01–SI-10; §12 DoD-Common (1–8).

**Status:** DRAFT / NOT APPROVED. **Dependency:** MS-01 closed and separately authorized C08 contract.

**Objective:** Build the V1's end-to-end diagnostic foundation so failures can be located and classified without logging confidential content.

**In scope:** §9.5 L-01–L-04 and L-06–L-09 on all *currently implemented* execution paths; structured safe events and correlation through VS Code, FastAPI and model adapter; request/error/timeout/Stop outcome; measured pre-check/inference timings and token counts with measured/estimated/unavailable provenance; safe exception/startup diagnostics; bounded diagnostics with safe failure/eviction behavior without implicitly enabling persistent storage; diagnostics configuration subject to D-13. Add `/v1/ready` with model availability distinctions; enforce bounded active requests and typed `busy` error; loopback Host-header allowlist; privacy-safe model/readiness UI states.

**Out of scope:** Conversation/edit events for capabilities not yet implemented (they follow in C10–C16), queue, Enterprise monitoring/audit, multi-user, authentication, external telemetry, invented GPU or queue timing.

**Tests/evidence:** Correlated event chain; staged synthetic faults in extension/HTTP/backend/adapter/Ollama; error classification and localization; real versus unavailable metric treatment; cancellation requested versus upstream-confirmed; startup/unhandled exceptions; bounded buffer/access/eviction and logging-unavailable behavior; required-event assertions **and** zero sentinel leakage; live/not-ready/model-missing; saturated-cap and slot-release cases; Host refusal and existing-route regressions.

**Acceptance:** Executed passing evidence for §9.5 foundation diagnostics, useful trace of failure source, zero sensitive data in captured events, no fabricated measurements, three readiness states, cap and resource release, Host allowlist and compatibility. Logging must not pass solely by emitting nothing. Claude read-only review and owner approval required.

---

## C09 (provisional) — MS-03: Context Policy and Secure Read Regression

**Traceability (`dd407a9`):** Master Plan §12.1 **MS-03** (complete milestone and its DoD); capabilities: CAP-16, 19, 22, 17 (tests), 15 (tests), 54 (read part), 21 (decision). §6.2; §13.1 QG-01–QG-08; §13.2 SI-01–SI-10; §12 DoD-Common (1–8).

**Status:** DRAFT / NOT APPROVED. **Dependency:** MS-00 COMPLETE; resolve D-06 (context default) and D-07 (live buffer versus saved disk) before implementing affected behavior; separate authorization.

**Objective:** Make sent context transparent and test existing file protections thoroughly.

**In scope:** Owner-decided editor-context default and source labeling; payload-derived “what was sent” summary; common request-limit table; file-name search and multi-root regression matrix; record supported-platform statement (D-17) and D-12 secret-scanning policy decision without automatically introducing a scanner.

**Out of scope:** Content search, automatic ranking, scanning new file types, multiple attachments, protocol-level context envelope, Enterprise data sharing.

**Tests/evidence:** No-context payload exactness; dirty/unsaved buffer and disk-source manual checks; summary/payload match; traversal, symlink, absolute path, specials, binary/oversize, private keys and secret-name denies; multi-root duplicate filenames and race seams; existing tests still pass.

**Acceptance:** Every protected case fails closed, no widened workspace access, source and summary match real payload, chosen D-06/D-07 behavior is recorded/tested. Owner and Claude gates apply.

---

## C10 (provisional) — MS-04: Host-Owned In-Memory Conversation Session

**Traceability (`dd407a9`):** Master Plan §12.1 **MS-04** (complete milestone and its DoD); capabilities: CAP-23, 26 (labels), 10. §6.2; §13.1 QG-01–QG-08; §13.2 SI-01–SI-10; §12 DoD-Common (1–8).

**Status:** DRAFT / NOT APPROVED. **Dependency:** MS-01 closed; separate authorization.

**Objective:** Preserve conversation display when the webview is re-resolved and support a reliable New Chat control, without adding multi-turn model memory yet.

**In scope:** Extension-host in-memory session/turn store; render/replay from host; New Chat clears session and invalidates/cancels active work; completed/cancelled/failed status; stale-event suppression; §9.5 L-01/L-04/L-06/L-08 content-free diagnostics for session/reset/turn outcomes.

**Out of scope:** Sending prior turns to backend, persistent conversation history, multiple sessions/threads, server-side conversation IDs.

**Tests/evidence:** Transcript replay after view re-resolution; reset during stream; stale late events ignored; hidden/revealed view; reload clears in-memory data; diagnostic events emitted with no transcript leakage.

**Acceptance:** No lost transcript on re-resolve, New Chat truly resets, no disk persistence, no stale response applied, existing chat stays compatible, diagnostics and review pass.

---

## C11 (provisional) — MS-05: Multi-Turn History and Token-Budget Trimming

**Traceability (`dd407a9`):** Master Plan §12.1 **MS-05** (complete milestone and its DoD); capabilities: CAP-24, 25, 41, 26, 22, 39. §6.2; §13.1 QG-01–QG-08; §13.2 SI-01–SI-10; §12 DoD-Common (1–8).

**Status:** DRAFT / NOT APPROVED. **Dependency:** MS-04 closed; MS-03 limits table available; separate authorization.

**Objective:** Make follow-up questions use prior completed turns without exceeding model or API limits.

**In scope:** Optional history schema (user/assistant only); server-enforced total-history and separate assistant per-message caps; raise `MAX_BODY_BYTES` only with the GAP-01 limits-table derivation; ordered prompt construction; deterministic newest-complete-turn retention within token budget using provider token counting/window interface CAP-41 and the reply reserve; never drop the system prompt/current message; if the current message alone exceeds budget return existing `context_too_large`; omitted-turn notice; context and file attachments **not carried over** unless separately included on that turn; L-01/L-03/L-06/L-08 diagnostic counts and errors without text disclosure.

**Out of scope:** Persistent memory, summarization/RAG, multi-thread sessions, model-controlled tools, server-owned session state.

**Tests/evidence:** Bad-role/size/budget failures; unchanged old-chat payload and empty-history behavior; deterministic trimming; Unicode edge cases; oldest-first complete-turn drop; failed/stopped turns excluded; real-model follow-up; no history/context in logs.

**Acceptance:** Real follow-up works, predictable trimming and user notice, no window overflow in tested cases, exact legacy compatibility, diagnostics and read-only review pass.

---

## C12 (provisional) — MS-06: Model Evaluation Harness and Edit-Format Decision

**Traceability (`dd407a9`):** Master Plan §12.1 **MS-06** (complete milestone and its DoD); capabilities: CAP-45, 46 (baseline), 29 (input). §6.2; §13.1 QG-01–QG-08; §13.2 SI-01–SI-10; §12 DoD-Common (1–8).

**Status:** DRAFT / NOT APPROVED. **Dependency:** MS-00 COMPLETE; can progress separately from streaming with owner authorization; D-10 edit-threshold/fallback decision before final GO.

**Objective:** Measure whether the approved local model produces reliable, safely valid edit proposals before implementing editing.

**In scope:** Reproducible synthetic-fixture evaluation harness with edit-proposal, baseline chat and performance suites; candidate exact-match versus alternative formats evaluated only if justified; record model digest, environment, settings, raw counts, variance, warm/cold first-token timings, throughput, pre-check overhead and cancel measurements; propose GO/LIMITED GO/NO-GO for edit proposal development.

**Out of scope:** Implementing edit APIs, agent tool evaluation (MS-12), fine-tuning, private source fixtures, unapproved engines.

**Tests/evidence:** Deterministic scoring tests; Python/TypeScript, multiline, Unicode, duplicate/near-miss, CRLF and malformed-response synthetic cases; repeated real-model runs; explicitly measured performance provenance. Distinguish direct Ollama model-level TTFT/cancellation from extension → backend → adapter end-to-end timings; record boundary, cold/warm state, model digest/settings/hardware and run count. A closed socket is not proof of generation/GPU stop; measure termination only with supporting observations, otherwise UNVERIFIED.

**Measurement limitation:** Master Plan MS-06 is independent of MS-01 yet asks for cold/warm TTFT and cancellation latency. Before streaming exists, direct Ollama measurements can be reported as model-level only; backend whole-response TTFT and unobservable termination/stop latency are unavailable/UNVERIFIED, not inferred from total latency. Record this inherited ambiguity for owner clarification without adding MS-01 as a dependency or treating an unavailable metric as passed. The model-evaluation harness is separate from the installed RISE Dual-Agent development `harness/` and is outside the shipped runtime.

**Acceptance:** Reproducible evidence and documented edit format; owner decision against agreed threshold, with explain-only fallback if necessary; no misleading performance claims, no confidential data, independent Claude review.

---

## C13 (provisional) — MS-07: Structured Edit Proposal and Validation — No Writes

**Traceability (`dd407a9`):** Master Plan §12.1 **MS-07** (complete milestone and its DoD); capabilities: CAP-29, 30, 33 (eligibility check), 39. §6.2; §13.1 QG-01–QG-08; §13.2 SI-01–SI-10; §12 DoD-Common (1–8).

**Status:** DRAFT / NOT APPROVED. **Dependencies:** MS-02, MS-03, MS-04 and MS-06 closed; authorized edit-format decision; explicitly resolve D-07 (buffer/disk base) and D-10 (quality threshold/fallback) for affected work; separate authorization.

**Objective:** Let the model propose bounded modifications to one user-selected existing file; validate them and compute a candidate **in memory**, without preview or applying.

**In scope:** Active-editor target controlled by user (never model-supplied path); bounded snapshot/hash; approved proposal schema and new route; fix route form in the contract (non-streaming JSON or aggregated stream) and preserve GAP-13: do not assume disconnect cancels generation; strict schema/edit-count/content validation; unique exact-match original snippets, no overlap/empty source, preserved line endings; typed failures/plain-text fallback; L-05/L-06/L-08 proposal/validation diagnostics.

**Out of scope:** Diff preview, apply, file writes, multi-file/new-file edits, agent tools, formatting, terminal access.

**Tests/evidence:** Malformed/unknown fields and model path refusal; duplicates, overlap, missing original, CRLF/Unicode and oversized cases; candidate computed exactly; old API regression; QG-04 static gate: no filesystem write, `child_process` or `WorkspaceEdit` imported/used; file hashes before/after real-model attempts; no secret/content leakage into diagnostic events.

**Acceptance:** All denial cases fail closed, existing files unchanged, valid proposals yield exactly tested candidate, diagnostics visible and safe, independent review/owner acceptance.

---

## C14 (provisional) — MS-08: Native VS Code Diff Preview — No Writes

**Traceability (`dd407a9`):** Master Plan §12.1 **MS-08** (complete milestone and its DoD); capabilities: CAP-31, 10. §6.2; §13.1 QG-01–QG-08; §13.2 SI-01–SI-10; §12 DoD-Common (1–8).

**Status:** DRAFT / NOT APPROVED. **Dependency:** MS-07 closed; separate authorization.

**Objective:** Preview the complete difference between immutable base snapshot and candidate inside VS Code before any possible approval.

**In scope:** Read-only virtual document providers for snapshot/candidate, native `vscode.diff`, summary and change counts, Reject/close cleanup, proposal invalidation on document/target/workspace change, host-owned proposal identity; L-05/L-06/L-08 diagnostics for diff open, rejection/close and stale refusal.

**Out of scope:** Apply/approval action, writable preview documents, partial/hunk apply, multi-file or agent edits.

**Tests/evidence:** Byte-exact preview in Unicode/CRLF and long changes, stale version changes, repeated open/close disposal, spoofed webview protection, reject leaves workspace unchanged, zero content/diff leaked to logs.

**Acceptance:** Full correct diff, clean reject/close, no writes and correct stale prevention, passing diagnostic and security tests, Claude/owner review.

---

## C15 (provisional) — MS-09: Write-Path Security Gate — Still No Apply

**Traceability (`dd407a9`):** Master Plan §12.1 **MS-09** (complete milestone and its DoD); capabilities: CAP-47, 54, 33. §6.2; §13.1 QG-01–QG-08; §13.2 SI-01–SI-10; §12 DoD-Common (1–8).

**Status:** DRAFT / NOT APPROVED. **Dependency:** MS-08 closed; owner decision D-08 on allowed/denied file classes; separate authorization.

**Objective:** Establish and verify write-side protections *before* implementing any real write/apply operation.

**In scope:** Threat model, conservative write-target eligibility policy for user-selected files; deny protected/secret/execution-adjacent targets (including relevant `.vscode`, scripts, CI workflows, locks/hooks); native-only approval and hash/version checks specified as refusal invariants; refusal-stub tests (always deny application); L-05/L-06/L-08 diagnostics on protected/stale/spoofed refusals.

**Out of scope:** Production Apply, actual filesystem/editor mutation, blanket approval, terminal/shell tools.

**Tests/evidence:** Protected/symlink/path-escape/race cases; stale hash/version and spoofed webview; adversarial injection fixtures; fail-closed policy matrix; tests against **refusing stub only**; zero writes and zero sensitive diagnostic leakage.

**Acceptance:** Owner-approved threat model/policy, passing security tests and **explicit written owner G-WRITE gate opening** before later MS-10 implementation; independent Claude review. This card itself never authorizes writes.

---

## C16 (provisional) — MS-10: Explicit Approval and Guarded Single-File Apply

**Traceability (`dd407a9`):** Master Plan §12.1 **MS-10** (complete milestone and its DoD); capabilities: CAP-32, 34, 31, 10. §6.2; §13.1 QG-01–QG-08; §13.2 SI-01–SI-10; §12 DoD-Common (1–8).

**Status:** DRAFT / NOT APPROVED. **Dependency:** MS-09 closed with owner-opened G-WRITE; D-07 dirty-buffer/source policy and D-09 apply/save semantics remain explicit owner decisions before affected work; separate C16 implementation authorization.

**Objective:** Apply exactly one reviewed candidate after explicit native VS Code user approval. Buffer-only apply with user save is the proposed default pending D-09, not a finalized owner decision.

**In scope:** Native Apply and Reject; bind approval to proposal/target URI, base hash, document version and candidate hash; re-validate policy, identity, source and freshness at apply; `vscode.workspace.applyEdit` for one existing file's buffer under the proposed D-09 default (no automatic save unless separately decided/authorized); verify actual outcome and Undo; refusal/error outcomes; L-05/L-06/L-08 diagnostics for approval, rejection, stale/security refusal, apply success/failure.

**Out of scope:** Auto-apply, direct save/disk write under the proposed D-09 default (any different decision requires explicit scope authorization), new files, multi-file, terminal commands, Git commits, agent-controlled writes.

**Tests/evidence:** Native approval boundary, stale/dirty/concurrent proposals, hash mismatch, protected path, spoofed message, failed `applyEdit`, recovery/Undo, workspace snapshots and no unexpected writes; QG-04 static checks: no filesystem writes or `child_process`, `WorkspaceEdit` only inside MS-10 reviewed code; no sensitive event leakage, real-model end-to-end review.

**Acceptance:** No action without native approval, every negative case leaves the buffer unchanged, positive edit exactly equals previewed candidate and Undo restores base, all relevant suites pass, Claude has no unresolved High/Critical write-path finding without owner action.

---

## C17 (provisional) — MS-11: V1 Release Candidate and Acceptance

**Traceability (`dd407a9`):** Master Plan §12.1 **MS-11** (complete milestone and its DoD); capabilities: CAP-59, 60, 61, 12. §6.2; §13.1 QG-01–QG-08; §13.2 SI-01–SI-10; §12 DoD-Common (1–8).

**Status:** DRAFT / NOT APPROVED. **Dependencies:** MS-02, MS-05 and MS-10 closed and all other required V1 capability gates satisfied; separate authorization.

**Objective:** Demonstrate that all V1 functionality, security and **end-to-end diagnostic logging** operate together as a reproducible local single-user assistant.

**In scope:** Align README, ARCHITECTURE, LIMITATIONS and VERIFICATION with actual implementation; compatibility/mismatch behavior; setup, troubleshooting and rollback runbook; complete automated and manual regression; supported-platform statements; D-23 minimum VS Code version/accessibility standard remains open; applicable §13.1 QG-01–QG-08 and §13.2 SI-01–SI-10; accessibility checks; V1 twelve-area acceptance index; full §9.5 L-01–L-09 diagnostic verification across chat, context, stream/cancel, history, edit/diff/approve/apply, failure handling.

**Out of scope:** New product features, agent engine/tools, multi-user deployment, Enterprise auth/TLS, unapproved external services.

**Tests/evidence:** Canonical Python/TypeScript suites; clean-profile real-model end-to-end workflow; executed setup/troubleshooting with environment/steps/pass-fail; actual rollback to previous extension package/backend tag followed by working chat demonstration; version compatibility/mismatch tests; keyboard/themes/narrow-view accessibility cases; synthetic fault-injection proves safe required events, correlation, diagnosis and zero content leak; logging buffers/access/disposal and any host-managed persistence limits under current D-13 defaults (no content, paths or transcripts); application-managed persistent logging stays off unless explicitly approved. Test rotation/retention only if separately authorized; this card does not settle D-13.

**Acceptance:** Every applicable V1 quality gate and twelve-area criterion PASS with executable evidence; no unverified feature claimed complete; real rollback and diagnostics work; docs correspond to pinned commit; labelled **independent personal project, local, single-user**; future RISE adoption requires separate organizational approval; Claude independently reviews and owner explicitly accepts V1.

---

## C18 (provisional) — MS-CI: Local/Approved-Runner Continuous Integration Gate

**Traceability (`dd407a9`):** Master Plan §12.1 **MS-CI** (complete milestone and its DoD); capabilities: CAP-56. §6.2; §13.1 QG-01–QG-08; §13.2 SI-01–SI-10; §12 DoD-Common (1–8).

**Status:** DRAFT / NOT APPROVED. **Track:** Parallel, **not** a replacement for MS-01–MS-11. **Dependency:** MS-00 COMPLETE plus owner decision **D-18** on hosted versus owner-approved self-hosted runner/artifact placement. Its card number C18 is **provisional**, not an approval-order claim.

**Objective:** Turn the existing regression checks into repeatable blocking integration gates without exposing confidential code to owner-unapproved hosted infrastructure; any future RISE data use additionally requires its organizational permission.

**In scope:** Separate Python and TypeScript build/test jobs; static forbidden-API checks; existing and later log-leak/security tests; failing-test demonstration; reports/artifacts traceable to commit SHA; no automatic deployment.

**Out of scope:** Choosing a runner without D-18, public or hosted execution without clearance, release automation and secrets-bearing logs.

**Tests/evidence:** A deliberately failing test blocks the integration, then passing suites produce traceable evidence; runner location and confidentiality rules verified; no credentials in logs.

**Acceptance:** Owner-approved runner arrangement, demonstrably blocking tests, source/privacy controls and traceable evidence; Claude review and owner approval.

---

## Draft coverage and sequencing check

| Card | Milestone | Objective | Major blockers/dependencies |
|---|---|---|---|
| C07 | MS-01 | Streaming and Stop | C-09, event contract, explicit owner GO |
| C08 | MS-02 | Diagnostic logging, readiness, admission | MS-01, D-13 controls on persistence |
| C09 | MS-03 | Context policy and secure reads | D-06, D-07; can follow MS-00 |
| C10 | MS-04 | In-memory host transcript | MS-01 |
| C11 | MS-05 | Multi-turn history and token budget | MS-04, MS-03 limits |
| C12 | MS-06 | Model/edit evaluation harness | MS-00, D-10 decision |
| C13 | MS-07 | Edit proposal and validation, no write | MS-02, MS-03, MS-04, MS-06; D-07, D-10 |
| C14 | MS-08 | Native diff, no write | MS-07 |
| C15 | MS-09 | Write security gate, refusing stub | MS-08, D-08 |
| C16 | MS-10 | Approval and guarded buffer apply (proposed default pending D-09 owner decision) | MS-09 and written G-WRITE; D-07, D-09 |
| C17 | MS-11 | V1 full release acceptance and diagnostics | MS-02, MS-05, MS-10 and other V1 criteria |
| C18 (provisional) | MS-CI | Parallel CI gates | D-18; runner/privacy approval |

**Important:** Card IDs C07–C18 here are provisional draft identifiers aligned to the current Master Plan progression; final card numbering must follow owner authorization and the project's existing “C07 and up in order of approval” rule, especially if parallel MS-CI is authorized earlier. This is a planning artifact only. Do not claim these drafts are source-of-truth, implemented, reviewed or approved. Do not add them to the project without separate owner authorization.
