# RISE-T02 — GitLab CI and reviewed merge-request gates

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-CI. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Sahar — provisional, owner approval required.

**Separate human reviewer:** John — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Implement approved GitLab jobs for Python/TypeScript checks, forbidden-API/security checks, dependency/supply-chain auditing, commit-bound artifacts and required MR evidence; no deployment.

## Dependencies and readiness

**Requires:** [RISE-T01](RISE-T01.md)

**Decision / external gate:** D-18 runner/network/artifact approval; GitLab hosting/migration decision.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `.gitlab-ci.yml; .gitlab/merge_request_templates/Default.md; component README test sections; narrowly necessary test-job configuration approved in the frozen task`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

Controlled real-local-model jobs consume the T01 reference profile (model/runtime/digest/settings, synthetic fixture revision and commands); pin/record actual identities, refuse unavailable/mismatched prerequisites and report the job tier honestly. No automatic download, substitution or RISE verification claim; model-free CI remains independently runnable.

A deliberately failing check blocks integration; passing jobs identify commit/environment/counts and actual test tier; dependency audit inputs, gaps and finding dispositions are recorded. RISE integration jobs cannot be silently skipped to claim release readiness.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Existing deterministic suites including FakeProvider/mocks; typecheck/build; CI failing-check demonstration; secrets-in-log/artifact checks; controlled local/RISE integration jobs only with separately permitted access.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

Approved runners/artifact location, protected variables and untrusted-MR isolation; no automatic deploy or inference downloads. Do not treat the optional checker’s nonzero consistency code as CI PASS.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
