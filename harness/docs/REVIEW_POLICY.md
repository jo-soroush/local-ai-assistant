# RISE Local AI Coding Assistant — Review Policy

- **Document ID:** RISE-HARNESS-REVIEW-01
- **Revision:** 1.1 — proposed team engineering baseline, 2026-12-11
- **Intended location:** `harness/docs/REVIEW_POLICY.md`
- **Status:** DRAFT FOR TEAM REVIEW — not effective until the replacement Harness is accepted.

## 1. Purpose and authority

Define the independent human review and evidence requirements for a bounded change to the existing product. Apply the accepted Master Plan v4 (especially §§9–10, 11 and 14), Development Cards v3, applicable Team API v3 contract, Engineering Policy §§1–7 and Development Workflow. Their exact accepted revisions and original card criteria govern. This document elaborates the review process; it cannot change scope, requirements, dependencies, permissions or gates. Resolve conflicts before affected work proceeds. Preserve the frozen C07 contract, approved C07-REV-GUI-01 and historical MS-00/C07 records.

The current effective review and authorization controls remain in force until the exact replacement baseline is independently reviewed and accepted. This draft grants no implementation, access, merge, external disclosure or release authority.

## 2. Accountability and independence

| Role | Responsibility |
|---|---|
| Human implementer | Deliver the authorized change, inspect the actual diff, test it and provide reproducible evidence; correct confirmed in-scope findings. |
| Separate human peer reviewer | Independently assess the actual change and evidence against the original criteria; record findings and a disposition for the identified snapshot. |
| Team and applicable authorities | Assign roles, authorize scope/risk changes, resolve disagreements and accept the card or applicable gate within their authority. |
| Optional AI assistance | Assist implementation or review only within approved scope and D-24; supply evidence and observations, not human approval or risk acceptance. |

Select the implementer and a different human peer at card start. Rotate assignments; no permanent ownership, self-review or self-approval. Human review is required even if an AI review or all automated tests pass. A reviewer who becomes an implementer of the change must not supply its independent approval; arrange another human reviewer. This proposed independence clarification does not require an additional permanent role. Independent security and release reviews remain mandatory where required by the existing gates.

Review is non-mutating with respect to the candidate: do not repair code, change criteria, modify the MR, stage, commit, push or reconfigure services as part of review. Authorized reproducible checks may create isolated build/test artifacts; identify their locations and effects, protect the reviewed snapshot and unrelated work, and report actual access/sandbox restrictions. Use an approved environment rather than bypassing restrictions. Do not claim that a read-only boundary was technically enforced unless it was verified. D-24 applies equally to AI reviewers, evidence uploads and source excerpts. Never read/copy/hash protected secrets for inventory. Use approved synthetic fixtures and safe artifact references.

## 3. Review inputs and snapshot identity

Obtain the original bounded TASK record (card/revision, permitted paths, exclusions, criteria, prerequisite evidence and authorization), the actual SNAPSHOT record and MR/diff. Inspect the accepted contract, relevant domain design, product source and tests, applicable decisions and gates. A summary or an AI implementation report cannot replace these inputs. Check missing or contradictory inputs and record blockers rather than assume approval.

Identify the base and candidate commit SHAs, actual diff, changed files, dirty/untracked changes relevant to the candidate, consumed contract/dependency/model-profile revisions, CI pipeline and artifact identities, and applicable build/package identity. HEAD alone is not proof of the contents of a dirty tree, generated build or installed extension. Verify actual authorized non-secret artifact hashes when relevant. Record reviewer identity, date, method, environment and review scope; distinguish local pre-CI evidence from qualifying CI evidence. Do not infer identity or approval from a self-reported field or checksum.

## 4. Review procedure

Inspect the actual diff and relevant unchanged context; do not rely solely on the implementer's self-assessment. Review depth is proportionate to risk, but the original mandatory criteria and independent peer review are not optional.

| Area | Required review questions |
|---|---|
| Scope and authority | Does the change match the authorized card, allowed paths and dependencies? Are D-22 and other applicable decisions/gates recorded? Is unrelated work preserved? |
| Correctness and regressions | Are requirements traceable to code and actual tests? Do negative, boundary, failure, cancellation and recovery cases cover the intended behavior? Are existing assertions and frozen legacy/C07 contracts preserved? |
| Architecture and maintainability | Are the host/backend/provider boundaries preserved, interfaces compatible and shared-file changes coordinated? Is new complexity justified? No duplicate Agent loop or policy authority. |
| Security and privacy | Apply applicable SI-01–SI-10; verify deterministic deny rules, least privilege, secret protection, safe diagnostics, allowed endpoints and untrusted model/context handling. Test failure paths and bypass attempts, not just happy paths. |
| Evidence and quality | Apply applicable QG-01–QG-08 and L-01–L-09. Inspect actual commands, exit codes, counts, skip reasons, warnings, output and provenance. Reproduce relevant checks within authorization when needed to establish the required evidence. |
| Documentation and integration | Do architecture, limitations and verification distinguish implemented, planned and unverified behavior? Are dependency changes, compatibility, rollback and MR/CI state accounted for? |

Preserve all applicable original acceptance criteria. A test count increase is not proof that a missing scenario is covered. Inspect changed test assertions, fixtures, mocks and skips; refuse weakened tests, accidental exclusions and unapproved substitutions. Before functioning CI, use the canonical local checks in Engineering Policy §5 under the approved transition procedure. After activation, required CI must pass on the applicable final snapshot; no bypass. A failed or missing required check cannot become PASS through a reviewer statement.

## 5. Evidence and findings

Record method separately from result: independently executed, directly human-observed, statically inspected, relayed/reported or inferred. Preserve the historical classifications in `docs/VERIFICATION.md`. Identify which checks the reviewer actually ran and which were inspected or relayed. Static inspection proves only inspected properties; a helper or fake webview test is not a real GUI check. Keep deterministic mocks/FakeProvider, real local model and actual approved RISE target evidence distinct. No transport-close-to-GPU-stop inference, mock-to-target equivalence or AI answer-to-test-result inference.

For each finding record a stable ID, original criterion or risk, severity, actual file:line or artifact reference, concrete observation, consequence, required correction or disposition recommendation, and reviewed snapshot. If evidence is insufficient, identify the missing evidence and mark the concern accordingly; do not invent a defect or claim an untested property holds. Preserve original findings and link new correction/recheck evidence rather than rewriting the earlier review.

The following severity vocabulary is proposed for consistent reporting, not a new acceptance threshold:

| Severity | Meaning |
|---|---|
| Critical | Fundamental security, data-integrity or safety failure with severe impact; immediately stop affected work or integration and escalate to the applicable authority. |
| High | Serious security, correctness or architectural failure with material impact; prevent affected acceptance pending proper disposition. |
| Medium | Material defect or meaningful risk in required behavior, compatibility or evidence. |
| Low | Limited defect, maintainability concern or minor evidence gap. |
| Observation | Non-defect clarification or improvement opportunity. |

Severity alone does not determine whether a criterion is mandatory. A Low mandatory regression gap blocks acceptance just as an unavailable mandatory test does. No unresolved Critical/High finding may be silently waived. All findings need an evidenced disposition: FIXED (fix and affected recheck), NOT APPLICABLE (reason), or explicit permitted residual-risk/deferral decision with authority, rationale and scope. No residual-risk decision can waive a non-waivable gate or mark an unmet mandatory criterion satisfied. Disagreement or uncertain authority is escalated to the team/applicable authority; the reviewer does not rewrite requirements or grant extra access.

## 6. Review disposition, correction and integration

| Review disposition | Meaning |
|---|---|
| PASS | All applicable mandatory review criteria supported on the identified candidate at required evidence tiers; findings resolved or explicitly and permissibly dispositioned. Not itself card acceptance or release permission. |
| FAIL | A mandatory criterion has failed; identify evidence and remediation. |
| BLOCKED | Mandatory evidence, approval or prerequisite is missing or unavailable, and no known mandatory failure takes precedence. |

UNVERIFIED describes an individual check or evidence that has not been exercised or established. Missing mandatory verification prevents PASS. A known mandatory failure takes precedence over blockers in the final disposition. Record both the failure and any blockers. Use Engineering Policy §6 and the [Evidence Format](EVIDENCE_FORMAT.md) for individual checks, accepted risk and deferral. No conditional PASS. Distinguish an optional improvement from an unmet criterion. Record the final PASS, FAIL or BLOCKED disposition, finding dispositions, exact final identity, remaining limitations and applicable acceptance dependencies in the [REVIEW record](../templates/REVIEW.md) or equivalent MR section. This is one logical record, not another parallel approval system.

If the optional checker receives a schema v2 review record with `conclusion: UNVERIFIED`, it treats the record as incomplete. That input value does not add a final human review disposition.

The implementer may correct confirmed in-scope defects under the original bounded grant. Scope, permissions or risk changes need the appropriate recorded authorization. Record the new snapshot and rerun affected checks. The reviewer rechecks fixes, regressions, scope and any changed evidence before issuing a final disposition. Changed MR heads or relevant consumed dependency/contract/profile revisions require affected checks and renewed review of the final identity. Preserve earlier reviews with their original identities; never carry forward an old PASS as approval of an unreviewed revision. If unchanged evidence is reused, state its identity and why the change does not affect it.

Integrate only through the approved protected-branch MR process, with applicable mandatory passing CI and non-author human approval. The pre-CI merge procedure and who may authorize its use remain open team decisions (RP-01). Until the team explicitly agrees and records both, pre-CI merges are blocked. Reproducible local evidence under Engineering Policy §4 does not grant merge authority. A merge is not acceptance, and neither is deployment authorization. The team records acceptance only after the card's original criteria, additional acceptance dependencies and gates are satisfied. Jira records disposition and links to the existing review/CI/evidence. Stop at the authorized boundary; no automatic next card.

## 7. Gate-specific review and transition

- G-REMOTE: verify actual approved topology, authentication, TLS/allowlist/redirect boundaries and negative tests before non-loopback use; D-22 does not grant remote permission.
- G-AGENT: verify required evaluated model capability, D-10/D-11 as applicable, finite limits, protected tools, lifecycle and adversarial evidence; require independent security review before model-tool activation. T14a/T14b evaluation is not actual target acceptance. An actual-target tool NO-GO blocks T23 and unchanged first release.
- G-WRITE: review T21 protected-target matrix, threat model and refusing-stub/adversarial tests before written authorization for T22. Preview and a stub are not Apply authority. Actual Apply/Undo requires verified native approval and fresh policy.
- G-MULTIUSER: verify actual RISE user/project/session/run isolation, concurrency and capacity evidence before shared pilot. G-PERSIST remains deferred; T29/T30 are separately gated later scope.
- T25/T27: preserve all exact G01–G11 criteria from the approved C07 amendment and `docs/VERIFICATION.md` §12. Early GUI evidence is not final acceptance. Repeat affected checks after T05/T18/T22 on the qualifying build. T27 requires T02/T24/T25/T26, applicable capability/diagnostic evidence, all gates, independent final review and team/applicable RISE acceptance. No mock/local substitute for actual RISE evidence or organizational approval.

Before activation, reconcile this policy with the accepted Engineering Policy, Development Workflow, REVIEW template, Evidence Format, root instructions and actual repository paths. Keep the existing review controls and historical records until the exact replacement baseline is independently reviewed, verified and accepted. This draft introduces no tool, dependency, additional approval layer or card. It does not assert a product review verdict.

**Design disposition — ADOPT as a proposal:** independent human peer review with optional authorized AI assistance and snapshot-bound evidence. Benefit: team accountability and reproducible acceptance without dependence on a particular AI tool. Trade-off: review requires human time and technical judgment; automation may detect consistency problems but cannot authenticate approval or prove unobserved behavior.

**Verification limits:** The [Development Workflow](DEVELOPMENT_WORKFLOW.md), REVIEW template and Evidence Format are available in the repository. This policy remains a draft. It establishes no verification of live GitLab controls or enforcement and no product test result.
