# RISE Local AI Coding Assistant — Development Workflow

- **Document ID:** RISE-HARNESS-WORKFLOW-01
- **Revision:** 1.1 — proposed team workflow, 2026-12-11
- **Intended location:** `harness/docs/DEVELOPMENT_WORKFLOW.md`
- **Status:** DRAFT FOR TEAM REVIEW — not effective until the replacement Harness is accepted under Engineering Policy §1.

## 1. Purpose and governing inputs

This workflow operationalizes `../policy/ENGINEERING_POLICY.md` §§3–8. It does not define new product scope, permissions, acceptance criteria, or approval authorities. Use RISE-MASTER-00 v4 §§9–10, 11–12 and 14; RISE-DEVELOPMENT-CARDS-01 v3 §§2–4 and the assigned card; and RISE-TEAM-API-V1 v3 where applicable. Use the exact accepted revisions and actual installed paths. T01 establishes the reviewed shared interface; accepting the planning baseline does not itself accept all proposed wire details. Preserve frozen C07 and historical verification records. Until replacement acceptance, the current effective Harness and authorization rules remain in force.

Jira tracks work; repository documents define technical requirements; GitLab holds source, MR, CI and review evidence. Keep one logical task, snapshot and review record, using the corresponding sections of existing Jira/MR records where sufficient. Do not copy entire cards into Jira or maintain a second backlog, status database, or custom synchronization service. The Harness is not the product Agent Engine.

## 2. Roles and records

| Role or record | Operational responsibility |
|---|---|
| Team | Select the executable card, record scope and applicable permission, name implementer and separate human reviewer, resolve shared-file order and accept work within its authority. |
| Human implementer | Inspect baseline; deliver authorized changes, tests and safe evidence; fix in-scope review findings; maintain the card branch. |
| Human peer reviewer | Review actual final diff and evidence against original criteria, including negative cases and applicable gates; record independent disposition. Never self-review or self-approve. |
| Temporary integrator (when needed) | Coordinate shared-file changes and integration order; no permanent ownership or extra approval monopoly. |
| Supervisor / applicable RISE authority | Resolve decisions, access, data, infrastructure, product risk and release matters within their remit. Team agreement alone does not grant these permissions. |
| Optional AI assistance | Assist an accountable human only within authorized scope and D-24. AI cannot grant permission, replace human review, approve or merge work autonomously. |
| TASK / SNAPSHOT / REVIEW | Record bounded authorization; actual post-change evidence identity; independent findings and disposition, respectively. Templates are supporting formats, not additional gates. |

## 3. Start a card

Use the dependency matrix in Development Cards §3, including additional acceptance dependencies. A prerequisite that gates only acceptance does not automatically prevent separately authorized preparatory implementation. Aggregate parents T03/T07/T08/T11/T12/T14/T15 are not additional executable cards. Do not silently drop a prerequisite or reinterpret a parent's criteria.

Before implementation, record the following in a linked task record:

- Card ID, accepted revision, original objective and acceptance references; accountable implementer and different reviewer; Jira issue reference.
- Accepted start dependencies and supporting evidence; outstanding acceptance dependencies; applicable CAP, SI, QG, diagnostic and release criteria; open decisions and explicit gate status.
- Actual base SHA, working-tree status and pre-existing changes; consumed API/contract/profile revisions; exact permitted paths and exclusions resolved from the actual repository, not a broad directory wildcard.
- Approved test plan, evidence tiers, synthetic fixtures, environment, tools, permitted access, and any restrictions on external disclosure, services or dependencies.
- Named development branch and explicit applicable commit/push permission; scope of routine implementation, testing and in-scope corrections. No permission is inferred from this checklist.

Confirm D-22 written bounded team authorization before affected authentication/project-policy work and D-24 before affected external AI disclosure. Check other applicable decisions and gates at their actual boundary. Record missing authorization or prerequisite as a blocker for affected work, not a grant to bypass it. Readiness is not authorization. A card authorization does not start another card.

## 4. Implement and coordinate parallel work

After applicable authorization, work on one bounded card branch. Inspect existing source, tests, manifests, contracts and current effective controls before editing. Prefer minimal changes using existing components; preserve frozen chat/SSE behavior and current security protections. Add relevant regression and negative/security tests with permitted synthetic data. Do not change unrelated work, dependency versions, permissions, services or protected paths. No force-push, history rewriting, destructive cleanup, or direct integration-branch modification. Preserve existing dirty work; use approved durable recovery for non-secret ignored/untracked instructions before overwriting, as defined in Engineering Policy §3.2.

| Shared integration area | Coordination required by Master Plan §9.2 |
|---|---|
| `main.py`, `schemas.py` | Agree on base SHA, shared contract revision, relevant endpoint/schema ownership for the card and merge order before conflicting changes. T03 and T07 share one accepted contract. |
| `extension.ts`, `webview.ts` | T05 typed message routing merges before conflicting T03b/T04/T10 extension changes. Independent backend work may continue. |
| Provider interfaces | Coordinate T06 neutral types, T12a common stream parser, T15a/b Agent subset and affected consumers. Keep runtime-specific formats inside the adapter. |
| Policy interfaces | Coordinate T08's `policy.ts` introduction and affected callers; keep restricted-local policy separate from authenticated acceptance. |

When conflicts are expected, agree on the order and a temporary rotating integrator in the existing task/MR discussion. After a relevant shared change, check compatibility against the new consumed revision and repeat affected verification and review. A clean textual merge is not proof of semantic compatibility. No independent feature branches may invent alternative shared schemas. Resolve material scope, contract or risk changes by recorded reviewed decision before implementation; in-scope fixes may use the original card grant.

## 5. Verify the actual change

Apply Engineering Policy §5, the card's exact requirements and all applicable quality gates QG-01 through QG-08. Before functioning CI, record reproducible local evidence under Master Plan §10; do not describe the planned CI as already operational. Run existing approved commands in their stated directories, after verifying the actual scripts and environment:

| Working directory | Command / check |
|---|---|
| `backend/` | `.venv/bin/python -m pytest -q` |
| `vscode-extension/` | `npm run typecheck` |
| `vscode-extension/` | `npm test` |
| Repository root | `python3 -B -m unittest discover -s harness/tests -v` |
| `harness/` | Current approved integrity check against `SHA256SUMS.txt`. |

Use approved platform/CI equivalents and record exact invocation. Root npm scaffold is not the extension suite. T02 establishes the approved runner, mandatory pipeline, evidence/artifact handling, dependency/provenance/licence/vulnerability audit and verified failing-test merge block under D-18/D-19/D-24. Do not invent a new runner, script or enforcement mechanism here. Do not disable tests or weaken controls to make a run green. If sockets, access or fixtures are unavailable, record the actual restriction and use an approved environment; missing mandatory evidence blocks acceptance.

Keep deterministic mocks/FakeProvider, real local model and actual approved RISE target evidence distinct. T14a/b and D-10/D-11 govern profile evaluation and measured limits. Do not activate model-enabled behavior without the required capability evaluation and applicable gate. Do not infer inference termination from a transport close, target support from a mock, or GUI behavior from a helper test. Never silently substitute models, download models or contact an unapproved endpoint. Record exact post-change SHA, dirty diff/build identity, consumed revisions, actual changed files, commands/cwd, environment, exits, counts, skip reasons, warnings, method and safe evidence references. Review actual diff for permitted scope and applicable documentation accuracy; preserve failed attempts and original results.

## 6. Review, integrate and close

1. **Handoff:** provide the original bounded TASK, actual SNAPSHOT and MR/diff references. Declare missing evidence, deviations, unresolved findings, and acceptance dependencies. Never mark an unexecuted check PASS.
2. **Human review:** the different human reviewer checks original criteria, final diff, security boundaries, compatibility, tests and evidence at the required tiers. The [REVIEW template](../templates/REVIEW.md) and [Review Policy](REVIEW_POLICY.md) are available for review. The policy remains DRAFT until formal team acceptance of the replacement Harness. Optional AI review is supplemental under D-24. Record findings with stable IDs, severity, evidence, and disposition. Do not claim independence for self-review.
3. **Correction:** fix confirmed in-scope defects under the existing grant; additional scope/access requires recorded approval. Capture the new snapshot and rerun affected checks. Retain the original review and link the correction/recheck. Any changed MR head or relevant consumed dependency/contract/profile needs affected review of the final identity.
4. **Merge:** use the approved GitLab MR process, protected integration branch, mandatory successful pipeline and non-author human approval. The pre-CI merge procedure and its approval authority remain open under RP-01 in [Review Policy §6](REVIEW_POLICY.md#6-review-disposition-correction-and-integration). Pre-CI merges remain blocked until both are explicitly agreed and recorded by the team. No bypass of failed or absent required CI after activation. Merge permission must be separately established by the applicable branch policy and authorization. A merge is not a release or necessarily card acceptance.
5. **Acceptance:** close only when original applicable criteria, additional acceptance dependencies, required gates and peer review are supported at the required snapshot/tier. Use Engineering Policy §6 dispositions. No conditional PASS, silent deferral or unresolved mandatory gap. Explicit residual-risk decisions require proper authority and cannot waive non-waivable criteria. Update Jira with the disposition and link existing MR/CI/evidence; stop at authorized scope.

Suggested human workflow labels (not a required Jira configuration): Planned → Ready for authorization → In progress → Review → Accepted, with Blocked when an affected prerequisite or required evidence is missing. Keep these operational states separate from technical test/review dispositions. A Jira label cannot authorize work or override a gate. Map to the team's actual Jira configuration when approved; do not create new statuses by this draft.

## 7. Gate-specific handoffs and baseline transition

- T01 accepts shared contracts and initial bounded experiment profiles; T02 consumes approved runner/migration decisions and establishes CI evidence. D-22 and D-24 remain separate permissions.
- T08a enables the restricted local read-only track under its prerequisites; T08b establishes authenticated policy. G-AGENT and approved D-11 profiles govern model-tool activation. Actual RISE integration needs T11b, full applicable policy/conversation evidence and G-REMOTE before non-loopback use.
- T19 → T20 → T21 → written G-WRITE → T22. A refusing stub or diff preview never grants Apply authority.
- T23 supplies actual target compatibility, isolation and capacity evidence; G-MULTIUSER is required before shared pilot. Actual-target tool NO-GO blocks T23 and unchanged first release; follow Master Plan §14, not a silent Agent removal.
- T25 preserves all exact G01–G11 criteria from the approved C07 amendment and `docs/VERIFICATION.md` §12. Early evidence is not final acceptance; repeat affected cases after T05/T18/T22 on the qualifying build. T27 requires T02/T24/T25/T26, applicable diagnostics L-01–L-09, all required evidence and gates, independent final review and applicable team/RISE approval. G-PERSIST is deferred; T29/T30 remain separately gated later scope.

Before adopting this workflow, reconcile actual repository paths and accepted document revisions, the new policy, review/evidence definitions, templates, tools/tests, root instructions and onboarding. Preserve and archive superseded non-secret records under approved recovery; never delete active controls before an accepted replacement. Review the exact transition diff independently and record team acceptance in a separately authorized baseline commit. No card implementation, GitLab migration, access expansion, external disclosure or deployment is granted by preparing this file.

**Design disposition — ADOPT as a proposal:** one human-led card/MR/CI flow with reusable evidence records. Benefit: less duplicated coordination and clearer accountability in parallel development. Trade-off: correct authorization, shared-file sequencing and acceptance still require human judgment; automation supports but does not replace these decisions. No additional framework, synchronization service or mandatory AI tool is proposed.

**Verification limits:** The [Review Policy](REVIEW_POLICY.md), [Evidence Format](EVIDENCE_FORMAT.md) and task, snapshot and review templates are available in the repository. Suggested Jira labels are illustrative. This workflow establishes no validation of live Jira/GitLab configuration or enforcement and no product test result.
