# RISE-T09 — Secure client and gated remote transport

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-E1 G-REMOTE. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** John — provisional, owner approval required.

**Separate human reviewer:** Sahar — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Consume T08's existing `vscode-extension/src/policy.ts` and T10's shared Host enforcement; do not create competing policy types or Host middleware. Coordinate extension.ts/client.ts integration with T05's bounded routing extraction and T06/T12 shared types.

Implement SecretStorage credential commands, authenticated transport, remote HTTPS/host policy and fail-closed remote backend startup; preserve local development mode.

## Dependencies and readiness

**C-09/D-22 authorization prerequisite:** before implementing authentication/project-policy infrastructure, obtain a written, bounded owner decision revising the prototype no-authentication-platform constraint for the named cards, selected mechanism, permitted paths and loopback test environment. Accepting Master Plan §18 or T01 alone does not grant this exception or unrestricted Enterprise scope. T09 additionally requires topology/TLS/data decisions and G-REMOTE before remote use; no remote development-profile fallback. D-22 remains OPEN until that decision is recorded.

**Requires:** [RISE-T03](RISE-T03.md), [RISE-T04](RISE-T04.md), [RISE-T06](RISE-T06.md), [RISE-T07](RISE-T07.md), [RISE-T08](RISE-T08.md)

**Decision / external gate:** D-02/D-04/D-05 topology/TLS/data clearance; G-REMOTE security review and written opening.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `vscode-extension/src/client.ts; stream.ts; extension.ts; package.json; new auth.ts; backend/app/config.py; main.py; corresponding tests; component READMEs`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

Before remote deployment/code sharing, T03 legacy provider-error sanitization and T04 context/attachment protection parity are evidenced; no Host/URL/configuration leakage or weaker editor-context exception.

No token in settings/webview/logs/package; all HTTP clients use one endpoint/auth policy; bad certificate/host/redirect/downgrade rejected. Non-loopback startup refuses incomplete security configuration; auth/project/expiry failures have safe UI outcomes.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Mock transport plus real isolated TLS/credential tests; negative startup/certificate/host/redirect tests and legacy local-mode regression. G-REMOTE requires actual permitted topology evidence and explicit owner opening before remote use.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

Trust approved CA; no certificate bypass or credential forwarding across origins; no remote connection to current unauthenticated prototype.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
