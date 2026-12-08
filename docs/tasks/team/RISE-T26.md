# RISE-T26 — GX10 operations deployment and rollback evidence

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-E2/MS-E5. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Philip — provisional, owner approval required.

**Separate human reviewer:** Sahar — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Document actual topology/access/model inventory, deployment/upgrade/rollback, bounded diagnostics, identity recovery and operational ownership; execute authorized rehearsal.

## Dependencies and readiness

**Requires:** [RISE-T09](RISE-T09.md), [RISE-T11b](RISE-T11b.md), [RISE-T23](RISE-T23.md)

**Decision / external gate:** Named RISE infrastructure/security contacts and approved rehearsal environment.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `new docs/deployment/RISE_RUNBOOK.md; component READMEs; approved deployment/test scripts only if separately authorized in task; no automatic deployment`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

RV-13 CAP-53: maintain named operational/security/data/model approval roles, actual model/runtime/digest/source/licence inventory, approvals and dated exception owner/expiry records. Unconfirmed licence/ownership matters stay unresolved and gate affected use; no invented legal approval.

Another developer can diagnose and roll back pinned extension/backend/runtime config; credential rotation/revocation and incident ownership documented. Retention and topology match actual deployment; unknowns block relevant claims.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Audit inventory/provenance and exception expiry/approval references against actual supplied records before deployment claims.

Actual authorized synthetic deployment/rollback rehearsal, install/diagnose by non-author, model/runtime/profile inventory and artifact provenance.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

No secrets/internal sensitive locators committed, no production deployment or service disruption without task authorization; signed-off topology, least access.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
