# RISE-T07 — Individual credentials and backend token lifecycle

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-E1 identity slice. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Philip — provisional, owner approval required.

**Separate human reviewer:** John — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Implement approved per-user authentication including secure token issuance/generation, expiry, rotation/revocation and operator procedures; protect backend application routes.

## Dependencies and readiness

**C-09/D-22 authorization prerequisite:** before implementing authentication/project-policy infrastructure, obtain a written, bounded owner decision revising the prototype no-authentication-platform constraint for the named cards, selected mechanism, permitted paths and loopback test environment. Accepting Master Plan §18 or T01 alone does not grant this exception or unrestricted Enterprise scope. T09 additionally requires topology/TLS/data decisions and G-REMOTE before remote use; no remote development-profile fallback. D-22 remains OPEN until that decision is recorded.

**Requires:** [RISE-T01](RISE-T01.md), [RISE-T03](RISE-T03.md)

**Decision / external gate:** D-03 issuer/registry/lifetime/revocation latency and credential administration approval.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `new backend/app/auth.py; backend/app/config.py; main.py; schemas.py; corresponding tests; backend/README.md`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

Missing/invalid/expired/revoked token refused; server derives principal independently of body; only deliberately minimal liveness may be unauthenticated. Document token issuance/storage and active-stream expiry/revocation enforcement; no raw credential retained in registry/logs.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Deterministic token/clock/revocation and 401/403 tests; concurrent revocation and active-stream cancellation with FakeProvider; sentinel checks; real authenticated local/RISE path verified at later integration gates.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

Prefer approved RISE issuer if available; otherwise approved opaque-token hash registry. No shared-token default, arbitrary token minting endpoint or invented SSO platform.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
