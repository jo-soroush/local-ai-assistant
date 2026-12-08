# RISE-T25 — Outstanding C07 G01–G11 manual verification

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-11 transferred GUI gate. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Sahar — provisional, owner approval required.

**Separate human reviewer:** John — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Execute only remaining G01–G11 scope from approved amendment and VERIFICATION §12 on identified current build; reuse qualifying existing evidence.

Early execution may establish baseline evidence, not final release acceptance. After relevant T05 sessions, T18 Activity UI and T22 Apply/Undo changes are integrated, repeat every affected G01–G11 variant on the final qualifying build. This is a final-verification readiness condition, not a blocker to the separately authorized early baseline session.

## Dependencies and readiness

**Requires:** [RISE-T01](RISE-T01.md)

**Decision / external gate:** Owner-authorized manual session and fixtures/model support; no GUI execution authorized by creating card.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `docs/VERIFICATION.md append evidence; authorized private GUI artifacts; no application/source changes`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

Every G01–G11 variant has actual result/identity/timing and independent review, or gate remains BLOCKED. No reopening MS-01; no synthetic helper test becomes GUI PASS. Final T25 completion requires post-change execution of affected variants after relevant T05/T18/T22 changes, with evidence applicable to the final qualifying UI/build. Retain early results as baseline history; reuse an unaffected result only with an explicit applicability rationale reviewed at T27. All variants remain mandatory before pilot/release/MS-11/V1 closure; an unexecuted variant stays UNVERIFIED, never PASS because future work is planned.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Actual Extension Host manual checklist and requested numerical timings; G11 only separately authorized isolated safe comparison; never bypass production precheck/security.

Use the authoritative [G01–G11 checklist and execution instructions](../../VERIFICATION.md#12-pending-g01g11-manual-gui-execution). Record baseline and post-change results separately, build/source/VSIX identities and which UI changes required each rerun; preserve failures and missing evidence. This documentation pass performs no GUI checks.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

All eleven UNVERIFIED until executed; before any pilot/organizational deployment. Faults use isolated services, never shared production.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
