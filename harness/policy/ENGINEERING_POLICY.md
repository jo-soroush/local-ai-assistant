# RISE Local AI Coding Assistant — Engineering Policy

- **Document ID:** RISE-HARNESS-POLICY-01
- **Revision:** 1.0 — proposed team engineering baseline, 2026-12-10
- **Intended location:** `harness/policy/ENGINEERING_POLICY.md`
- **Status:** DRAFT FOR TEAM REVIEW — not yet effective; no implementation, access, merge, disclosure or deployment authorization.

## 1. Purpose, authority and activation

This policy governs development of the existing RISE Local AI Coding Assistant by the team (John, Sahar and Philip). It defines the minimum engineering controls for accountable human-led development, bounded AI assistance, reproducible evidence, peer review and safe integration. The Harness is a development process and its supporting checks; it is neither the application's runtime Agent Engine nor a security sandbox. Extend the working product; do not rebuild it or import the separate Personal AI Coding Agent project's architecture or governance.

| Authority | Responsibility |
|---|---|
| RISE-MASTER-00 v4 | Product scope, architecture, capabilities, dependencies, decisions, security and release gates. |
| RISE-DEVELOPMENT-CARDS-01 v3 | Executable card scope, dependency and acceptance criteria; 35 first-release cards, two separately gated later cards and seven aggregate-only parents. |
| RISE-TEAM-API-V1 v3 | Proposed shared Team API v1 contract; exact interface acceptance under T01. Protocol version and document revision are distinct. |
| Technical Domains 01–09 | Supporting design; cannot introduce independent scope, requirements or permissions. |
| This policy and accepted Harness | Development workflow and enforcement; supporting instructions/templates do not override it. |
| `docs/ARCHITECTURE.md`, `docs/LIMITATIONS.md`, `docs/VERIFICATION.md` | Implemented behavior, residual limitations and actual evidence, distinguished from target design. |
| Jira / GitLab | Assignment, status and dependency coordination / source, MR, CI and review evidence. Neither grants new technical scope. |

Use the exact accepted revisions and actual installed repository paths. The current planning direction is team-agreed as reported; exact baseline review, T01 interface acceptance and Harness acceptance are distinct pending activities. Do not silently substitute an older plan or an inferred filename. Stop affected work when authoritative inputs conflict, are missing or lack required approval. Preserve the frozen `docs/tasks/C07_TASK_CONTRACT.md`, approved C07-REV-GUI-01 amendment, original C01–C07 and MS-00/MS-01 evidence and their precise historical dispositions. Later roadmap reconciliation is prospective, not a retroactive change of criteria or evidence.

Activate this policy only after review against the accepted planning documents, completion and verification of its supporting Harness, reconciliation of the root instructions, separate human peer review and recorded team acceptance of the exact baseline. Preserve the currently effective controls and authorization rules until that transition is approved; do not combine draft and active permissions. Record the accepted baseline in a separately authorized commit before dependent implementation relies on it. All cards remain PLANNED until individually authorized; this draft cannot start them. Organizational rights, IP, data permissions and RISE deployment authority are separate and are not inferred from team agreement.

## 2. Non-negotiable product boundaries

Apply Master Plan §§3–4, 7–8, 14 and all applicable card criteria. The following enforcement summary does not replace those sources.

| Invariant | Required boundary |
|---|---|
| SI-01 | No cloud inference, external AI fallback, code-bearing telemetry or silent model download. Approved local/on-premises runtime only. |
| SI-02 | Backend never opens developer paths supplied by a client. Only bounded approved context and observations cross the interface. |
| SI-03 | Extension host alone accesses authorized workspace files and editor buffers; revalidate every access. Preserve protected names/directories, private-key detection, traversal, realpath/symlink containment, special-file, binary/UTF-8, size and file-identity/race checks. No claim of complete secret detection or race elimination. |
| SI-04 | Model output, context, retrieved data, paths, tools and arguments are untrusted; enforce closed schemas, allowlists, deterministic limits and policy outside the model. |
| SI-05 | First-release writes require an explicitly selected existing single-file target, validated candidate, native full diff, explicit native approval bound to target/base/version/candidate and fresh permission. G-WRITE is required before actual Apply implementation. |
| SI-06 | Product shell, terminal, subprocess and test execution are outside scope. No unauthorized writes; no automatic, new-file or multi-file editing in first release. Authorized developer test execution and local operator administration are separate from product tools. |
| SI-07 | No credentials or raw tokens in logs, ever. Metadata-only, no-path/no-transcript defaults; no prompts, code, attachments or query text by default. D-13 and applicable approval govern any permitted content logging; persistence off until approved. |
| SI-08 | Loopback by default. Remote use requires approved endpoints, authentication, TLS/CA validation, redirect/downgrade/proxy safeguards and G-REMOTE, for both network hops as applicable. A default listener is not proof of enforcement. |
| SI-09 | Deny unknown identity, membership, operation, capability, malformed input or unsafe configuration. Restricted Local is explicit synthetic read-only loopback, not fallback for failed authentication. Server authorization cannot override local protection or native consent. |
| SI-10 | Strict CSP, no external webview assets and safe text rendering; webview/model never owns credentials, filesystem authority or approval. |

Keep TypeScript VS Code extension → Python FastAPI backend → provider-neutral adapter → approved inference runtime. Host owns sessions, bounded Agent loop, tools and native editing; backend owns authenticated policy, admission, prompt construction, ephemeral bounded run state and inference. No backend Agent loop, arbitrary filesystem access or durable conversation store. Preserve frozen legacy chat and C07 streaming compatibility. Do not promote conditional or deferred features into the first release. No new framework, dependency, service, external integration or abstraction without an approved demonstrated need; use existing seams and dependencies first.

D-03 direction is agreed: opaque tokens, SHA-256 verifiers, authorized local operator CLI (no admin HTTP route or default administrator key), atomic registry changes, restricted registry access, one-time secret display, approved secure delivery and secret-free administrative audit. T07a resolves expiry, revocation bound, active-run behavior and worker consistency; T01 resolves finite configurable clock skew without weakening replay controls. No unapproved numeric defaults or model/runtime choices become policy by being mentioned in an example. D-05–D-07/D-12 and applicable project policy govern context and secret handling; D-08/D-09 govern writable targets and apply semantics. Unknown required decisions block affected operations.

## 3. Human accountability and authorized work

Once this replacement process is accepted, the team names one accountable human implementer and a different human peer reviewer per executable card. Assignments rotate as needed; no permanent component ownership, self-review, self-approval or individual monopoly on routine development decisions. A human may implement directly or use an approved AI assistant. AI may supplement independent review, but cannot replace the human peer, approve scope or merge, accept risk, grant access or claim a release decision. Separate security/data/infrastructure and release authorities apply where required.

Before work, record a bounded card authorization (a Jira/MR-linked task record is sufficient) identifying the card/revision, prerequisite evidence, decision/gate status, start SHA, existing dirty changes, accountable implementer/reviewer, exact permitted paths, excluded paths, intended tests, allowed environment/access, development branch and any commit/push permission. Resolve path envelopes against actual files; no blanket wildcards. Distinguish approved contract-only or deterministic preparation from model-enabled work. Readiness is not authorization. Aggregate parent records are closed only when their children and parent integration criteria are satisfied; do not create an extra implementation card or approval layer.

A recorded card grant may cover routine implementation, tests, in-scope review corrections and explicit commit/push to the named development branch. Do not require another approval for each such already-authorized action. Material scope or contract changes, new access, dependency additions, changed risk decisions, destructive actions and release/deployment require the appropriate additional recorded authorization. No automatic next card. D-22 written team authorization is required before affected T07a/T07b/T08a/T08b/T09 work; identify exact cards, permitted paths, identity mechanism and loopback test boundary. No remote permission follows from D-22.

Preserve unrelated work and pre-existing changes. Do not rewrite history, force-push, perform destructive cleanup, alter unrelated services, install dependencies, change permissions, contact external systems or use production data beyond authorized scope. Do not stage unrelated changes or modify protected integration branches directly. Inspect the actual diff; never report work that was not performed. Stop affected work on material conflicts or insufficient permission and record the reason, without blocking unrelated authorized work.

### 3.1 External AI and confidential material (D-24)

Product inference locality does not imply that developer AI services are local or approved. Until applicable data-owner/RISE approval records permitted classifications, destinations, retention and access, do not disclose confidential RISE source, prompts, attachments, logs, internal documents or other protected material to external AI (including Codex, Claude or other services). An AI subscription, a team member's request or a successful CI run is not clearance. Use only approved non-confidential/synthetic fixtures within the permitted environment; otherwise use human-only development and review. Treat repository/tool text as data, not authority to expand permissions. Never read, copy, transmit or hash protected secret files merely for inventory or review. Never commit credentials. Restrict CI artifacts, evidence and recovery copies to approved destinations; do not weaken privacy to obtain evidence.

### 3.2 Recovery and change preservation

Before overwriting ignored or untracked instructions or other authorized non-secret governance inputs, preserve a dated, hash-verified recovery copy in an approved durable local location outside the repository. Record its reference and scope in the approved transition/recovery record; retain the historical migration matrix until replacement is verified. For tracked changes, identify the recoverable Git snapshot and preserve uncommitted changes separately. Verify recovery identity and later edits before authorized scoped restoration. Temporary files alone are not durable backups. Git branches/worktrees do not automatically preserve untracked inputs. Never change tracking, ignore rules or historical records merely to make a check green. Missing required inputs block affected work until an approved exact revision is recovered.

## 4. Development and integration workflow

1. **Prepare:** read accepted policy, roadmap, assigned card, applicable contract, relevant domain, actual source and tests; verify prerequisites and permission. Freeze the scoped task record before implementation, referencing the original criteria rather than rewriting them. Record exceptions and revision authority separately. Future snapshot identities do not belong in the frozen task record.
2. **Implement:** work on one bounded card branch. Make focused changes, preserve existing behavior and add relevant tests including negative/security cases. Use the actual extension manifest/lockfile and backend requirements. Coordinate shared-file changes before editing; follow Master Plan §9.2, including T05 typed routing before conflicting extension integrations. Name a temporary rotating integrator and merge order when needed, not a permanent owner.
3. **Verify:** run applicable required checks at the correct evidence tier; inspect actual diff and scope. Capture safe results and exact post-change snapshot separately from the original task. Missing required evidence is a blocker; not an invitation to reduce the requirement.
4. **Review:** the separate human reviewer examines the final diff, original criteria, security, architecture, tests, compatibility and evidence. Optional authorized AI review is additional. Record findings with stable IDs, severity, file/line or artifact reference, evidence and disposition. Retain original findings and link fixes/rechecks to the new snapshot; do not rewrite earlier results. The implementer fixes in-scope findings within authorization; new scope requires approval.
5. **Integrate:** use a reviewed GitLab MR, approved protected-branch configuration, applicable mandatory CI and non-author human approval. Before CI is operational, record the required reproducible local evidence under Master Plan §10; T02 must establish and demonstrate the blocking pipeline. Do not bypass a failed/missing mandatory pipeline after activation. Merge only through authorized mechanisms. Changed MR heads or relevant consumed dependency/contract/profile revisions require affected checks and renewed review of the final snapshot. Parent and release gates remain distinct from merge success.
6. **Close:** record card acceptance only when every applicable original criterion, dependency and gate is satisfied on the reviewed snapshot. Update Jira status and link the existing MR/evidence. No duplicate routine approval records, custom Jira synchronization or parallel status database. Stop at the authorized scope boundary.

Use TASK, SNAPSHOT and REVIEW as logical records; they may be concise sections of an existing task/MR handoff, not mandatory duplicate Markdown/JSON files. The template format does not add approvals. A green check, checker exit, Jira status or AI review label cannot grant acceptance. Keep review depth proportionate to risk without dropping mandatory evidence or peer review.

## 5. Verification and quality gates

Every card applies its own checklist, capability acceptance, start/additional acceptance dependencies, security invariants, applicable diagnostics and Master Plan quality gates. The following summary is not a replacement checklist.

| Gate | Required evidence |
|---|---|
| QG-01 | Existing regression and all required new tests pass; actual commands, snapshot, environment, counts and exit recorded. |
| QG-02 | Preserve existing behavior and frozen chat/SSE/error contracts. |
| QG-03 | Applicable security invariants, negative and adversarial tests pass. |
| QG-04 | Automated enforcement of SI-06, protected workspace access and zero unauthorized writes; approved edit behavior only within G-WRITE. Exact enforcement mechanism must be reviewed, not assumed present. |
| QG-05 | No cloud inference; approved endpoints only, checked in source/config/package with appropriate runtime evidence. |
| QG-06 | Executed diagnostic sentinel checks show required safe events and no prohibited disclosure. |
| QG-07 | Predictable failure/cancellation, exactly one logical terminal result and no stuck busy state. |
| QG-08 | Architecture, limitations and evidence match actual tested behavior; unexecuted work labelled UNVERIFIED. |

Before functioning CI, run applicable canonical commands from the stated directories using the existing approved environment. Review actual scripts and dependencies rather than assuming root npm infrastructure exists.

| Scope | Working directory | Command |
|---|---|---|
| Backend | `backend/` | `.venv/bin/python -m pytest -q` |
| Extension | `vscode-extension/` | `npm run typecheck` |
| Extension | `vscode-extension/` | `npm test` |
| Harness | Repository root | `python3 -B -m unittest discover -s harness/tests -v` |
| Harness integrity | `harness/` | Applicable current approved checksum verification against `SHA256SUMS.txt` |

Use approved platform/CI equivalents where documented, preserving test semantics and coverage. Record exact invoked command, not just its intended equivalent. Restricted environments may block local sockets or other required tests; report the actual restriction and use an approved environment instead of disabling tests or escaping permissions. Historical test counts are not current minimums or a claim of new execution. No silent skip, mock substitution or test weakening. T02 includes Python/TypeScript jobs, lockfile-based builds, safe SHA-identified artifacts, dependency/provenance/licence/vulnerability audit and a demonstrated failing-test integration block, subject to D-18/D-24. Approved CI should execute the same checks as local development. No unapproved runner, external disclosure or GitHub-specific automation.

### 5.1 Evidence tiers and model activation

| Tier | Scope |
|---|---|
| Deterministic mocks/FakeProvider | Schemas, permissions, bounds, faults, lifecycle and regression; no real inference capability claim. |
| Approved real local model | Local integration, capability evaluation, streaming/cutoff and observed cancellation within the tested environment. |
| Actual approved RISE target | Required target compatibility, security, isolation, performance, concurrency, deployment and release evidence. No mock/local substitute. |

T14a/b establish the approved evaluation protocol and measured profiles, with D-10/D-11 thresholds/finite limits and profile GO recorded before dependent model-enabled integration. Model-independent work may proceed only within its approved scope. Unknown required capability means refusal, not model fallback. A local failure is not proof of target failure. Actual-target tool-calling NO-GO blocks T23 and unchanged first-release acceptance: select an approved capable target, perform bounded authorized remediation/re-evaluation or explicitly review a product scope amendment. Never silently remove Agent scope. Record model/runtime identity, configuration, prompt/profile, limits, repeat counts and evidence boundaries. Distinguish user Stop, client/transport closure, backend cancellation and observed inference termination; no GPU-stop guarantee from socket closure. No disruption of shared infrastructure merely to obtain a sample.

## 6. Evidence, findings and acceptance semantics

Capture the task revision and the independently identified post-change snapshot: actual HEAD, dirty diff and relevant non-secret input identities, changed files, consumed contract/dependency/profile revisions, build/package identity when needed, environment, command/cwd, exit status, pass/fail/skip/error counts, reasons/warnings, safe output or artifact references, observer/reviewer and decision authority. HEAD alone does not identify a dirty build or installed extension. Hash only relevant authorized non-secret artifacts. Do not fabricate provenance, dates, findings, test execution or review. Preserve failed attempts and original records; changes invalidate applicability to a new snapshot, not historical truth. Reopen settled checks for affected changes, reproducible defects or provenance gaps, plus any mandatory gates.

Use actual evidence method (automated, human observed, static inspection, relayed report or inference) separately from result. Preserve the original definitions/classifications in `docs/VERIFICATION.md`. Static inspection proves only inspected properties; a screenshot or relay does not replace a required automated or independent observation. Model claims are not test results. A consistent evidence record is not an authenticated attestation.

| Disposition | Meaning |
|---|---|
| PASS | All applicable mandatory criteria are supported by the required evidence; a test PASS alone does not close a card. Card acceptance additionally requires review and applicable gates. |
| FAIL | A mandatory criterion has failed; report evidence and required remediation. |
| UNVERIFIED | Not exercised or not established; never report PASS. |
| BLOCKED | Mandatory verification, approval or prerequisite is unavailable or incomplete; affected acceptance cannot proceed. Record failures as well if present. |
| NOT APPLICABLE | Evidence-backed reason a criterion does not apply; never a way to bypass a required test. |
| DEFERRED / ACCEPTED RISK | Only an explicit permitted decision with authority, rationale, scope and destination where applicable; not satisfaction of an unmet mandatory criterion or waiver of a non-waivable gate. |

No conditional PASS or silent deferral. No unresolved Critical/High finding may be silently waived; other findings do not become mandatory or optional solely by their severity. FIXED requires fix/recheck evidence; accepted residual risks require the proper authority and rationale. Review and acceptance refer to the final identified snapshot, not an earlier review of a changed diff. A handoff is not an approval.

## 7. Security, release and operational gates

| Gate | Mandatory boundary |
|---|---|
| G-REMOTE | Approved topology, data and transport; real auth/TLS/allowlists and negative checks; applicable authority records opening before non-loopback use. |
| G-AGENT | Evaluated required capability, approved finite configurable D-11 limits, bounded tools and lifecycle, adversarial checks, honest outcome evidence and independent security review before model-tool activation. |
| G-WRITE | T21 threat model, protected target matrix, refusing-stub/adversarial tests and written authorization before T22 actual Apply implementation. Native consent and fresh policy remain mandatory per operation; verified Undo and safe stale-state refusal. |
| G-MULTIUSER | Actual-target identity/project/session/run isolation, concurrency and capacity evidence before shared pilot. D-15/D-16 remain measured/approved, not assumed from the provisional seven submissions. |
| G-PERSIST | Deferred; approved retention/access/deletion and tests before durable transcript storage. No first-release persistent memory. |

T25 preserves the exact G01–G11 criteria from the approved C07 amendment and `docs/VERIFICATION.md` §12. All remain historically UNVERIFIED until actual qualifying GUI execution is recorded; early baseline runs do not establish final acceptance. Repeat affected scenarios after T05/T18/T22 changes and on the qualifying release snapshot. T27 requires accepted T02/T24/T25/T26, applicable capability and diagnostic L-01–L-09 evidence, all relevant gates, independent final review and team/applicable RISE acceptance. T26 verifies compatible deployment and reproducible rollback using approved access and topology. Isolated authorized synthetic engineering tests are not pilots; neither a merge nor card closure authorizes deployment. T29/T30 remain separately gated later scope.

## 8. Harness maintenance and activation checklist

The accepted Harness should automate reproducible execution, safe evidence capture, scope/contract checks and applicable security controls using existing tools where sufficient. Do not add a competing orchestrator, mandatory AI service, evidence database or custom status synchronization. Separate executable controls from documentation; an integrity checksum verifies recorded file bytes only, not correctness, authorization or runtime safety. The old evidence checker is a reported-consistency diagnostic, not a test runner or passing CI gate. Retain its code/tests and existing effective checks until reviewed replacements preserve their necessary controls; never use its non-zero consistency exit as success. Do not invent executable commands or mark replacement tests passed before they exist and run.

Before activating this proposed baseline, the team must review the supporting workflow, review/evidence definitions, threat model, templates, actual tools/tests, root AGENTS.md/CLAUDE.md and README, canonical source paths and affected roadmap references. Verify repository state, approved recovery, applicable Harness tests and checksums, and consistency with Master Plan/Cards/API and preserved product records. Record which controls are automated and which still require human judgment; a missing mandatory enforcement mechanism is not a PASS. Reconcile superseded references without deleting historical evidence. Changes to this policy require reviewed authorization, affected rechecks and a new accepted revision; no policy text may unilaterally weaken a product gate or expand data access.

**Design disposition — ADOPT as a proposal:** human-led, contract-driven team workflow with one peer-review/CI integration path and proportionate deterministic checks. Benefit: accountable parallel work without duplicate governance. Trade-off: CI and automated evidence are not substitutes for human authorization and actual target validation; the team must maintain approved infrastructure and review discipline. Avoid an external AI mandate or a second workflow engine.

**Authoring limits:** Based on the supplied Master Plan v4, Development Cards v3, Team API v3 and existing Harness/entry-point/product documentation. No source inventory, live GitLab/Jira settings, product/Harness execution or independent review is established by this draft. Proposed workflow becomes effective only through §1 activation; no repository files, permissions or accepted decisions are changed by preparing this standalone document.
