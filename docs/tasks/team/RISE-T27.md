# RISE-T27 — First RISE release and pilot acceptance

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-11/MS-16/MS-E6 release gate. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Sahar — provisional, owner approval required.

**Separate human reviewer:** Philip — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Verify complete capability evidence, release compatibility/runbooks, G01–G11 and security decisions; prepare owner acceptance for first team release.

## Dependencies and readiness

**Requires:** [RISE-T02](RISE-T02.md), [RISE-T24](RISE-T24.md), [RISE-T25](RISE-T25.md), [RISE-T26](RISE-T26.md)

**Decision / external gate:** All release prerequisites, final independent review and explicit owner/required RISE operational acceptance.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `README.md; docs/ARCHITECTURE.md; docs/LIMITATIONS.md; docs/VERIFICATION.md append current release record; evidence only, no product features`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

RV-08/RV-17: Sahar is the provisional implementer and Philip the separate human reviewer; John acts separately as owner. Require both independent human-review and Claude-review dispositions for the exact release snapshot before owner acceptance. Mandatory RISE Agent Tool Calling NO-GO blocks the unchanged first release; no silent scope removal or self-supplied technical PASS.

No missing mandatory evidence at applicable mock/local/RISE/GUI tiers; G-REMOTE/G-WRITE/G-AGENT/G-MULTIUSER recorded; CI and supply-chain evidence complete; independent Claude PASS/review disposition and separate owner decision for exact release snapshot. No automatic release/deploy.

Require final T25 evidence for every G01–G11 variant before pilot/release/MS-11/V1 closure. Relevant T05/T18/T22 UI changes require repeating affected variants on the final qualifying build; an early baseline PASS alone cannot satisfy an affected final check. Unaffected evidence needs an explicit reviewed applicability rationale. Any unexecuted/missing variant remains UNVERIFIED and blocks acceptance; planned future testing is never PASS.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Verify recorded independent dispositions precede owner acceptance; missing/rejected mandatory evidence remains BLOCKED. Review the real target decision gate and any explicit separately reviewed amendment.

Release evidence audit plus required reruns only where changed inputs invalidate applicability; pinned package/backend/profile, compatibility failure and rollback records; owner decision remains PENDING until actually supplied.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

Historical closure unchanged, residual limits explicit; conditional features excluded; no pilot/organizational deployment before G01–G11 and relevant security gates.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
