# RISE-T24 — Integrated security and feature regression

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-11/MS-16 integration verification. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Philip — provisional, owner approval required.

**Separate human reviewer:** John — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Execute complete applicable quality/security/diagnostic matrix across auth, projects, chat/history/context, tools/agent, edits and failure handling on pinned packages/backend.

## Dependencies and readiness

**Requires:** [RISE-T02](RISE-T02.md), [RISE-T12](RISE-T12.md), [RISE-T18](RISE-T18.md), [RISE-T22](RISE-T22.md), [RISE-T23](RISE-T23.md), [RISE-T28](RISE-T28.md)

**Decision / external gate:** All prerequisites; actual local and RISE access; approved GUI/test window.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `Product test suites/evaluation evidence; docs/VERIFICATION.md append actual results; no opportunistic features`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

All required negative paths refuse, diagnostic L-01–L-09 coverage and zero-leak tests pass, legacy C07 compatibility preserved; real RISE chat/history/agent/edit behaviors verified per capability. Required failures/missing evidence block acceptance; no test-tier substitution.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Mocks/FakeProvider deterministic full suites, actual local-model integration and actual RISE compatibility/security runs; real GUI/new-feature checks with runtime identity; no unperformed PASS.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

Injection/replay/spoof/stale/permission/expiry/cancel/concurrency failures, write invariants and required gates independently reviewed.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
