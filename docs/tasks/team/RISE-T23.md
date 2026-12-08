# RISE-T23 — RISE tool compatibility multi-user isolation and capacity

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-12 RISE slice; MS-E3/MS-E4. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** John — provisional, owner approval required.

**Separate human reviewer:** Sahar — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Validate actual RISE tool-call reliability against predeclared thresholds; run authenticated cross-user/project/session, expiry/revocation and concurrent read-agent/cancel tests; measure capacity.

## Dependencies and readiness

**Requires:** [RISE-T08](RISE-T08.md), [RISE-T10](RISE-T10.md), [RISE-T11b](RISE-T11b.md), [RISE-T12](RISE-T12.md), [RISE-T17](RISE-T17.md), [RISE-T18](RISE-T18.md)

**Decision / external gate:** RISE model/server access and capacity window; approved thresholds/data/topology; G-REMOTE open.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `Integration/evaluation tests and evidence; backend auth/policy/admission/agent.py only owner-authorized defect corrections; deployment test configuration approved separately`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

RV-17: if actual RISE Tool Calling fails mandatory reliability/safety/protocol thresholds, record NO-GO/unsupported or UNVERIFIED and block required agent/release acceptance. Owner must explicitly select an approved capable target, authorize bounded remediation/re-evaluation, or propose a separately reviewed scope amendment; no silent Agent removal or local/mock substitution.

Actual target GO or truthful unsupported/blocker per feature; no cross-user/project access or transcript mix-up; global/per-user caps and cancellation slot release proven for actual worker topology. Record cold/warm TTFT, precheck, throughput, limits and sample size without general GPU claims.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Retain failed target evaluations and test the unsupported-capability path; verify no agent enablement or release PASS under unchanged mandatory criteria.

Mock adversarial regression plus actual RISE-server integration with three test identities, denied/replayed IDs and synthetic inputs. Real server evidence mandatory; missing access BLOCKS only this card and dependent release.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

No shared production disruption or widening content access; audit limited opaque metadata; no queue absent measured need.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
