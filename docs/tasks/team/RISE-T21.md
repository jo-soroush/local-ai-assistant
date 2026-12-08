# RISE-T21 — Write-path security and permission gate

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-09 G-WRITE. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Philip — provisional, owner approval required.

**Separate human reviewer:** Sahar — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Specify/test target policy, hash/version/workspace/project binding and spoof-resistant native approval using refusing stub before Apply implementation.

## Dependencies and readiness

**Requires:** [RISE-T08](RISE-T08.md), [RISE-T20](RISE-T20.md)

**Decision / external gate:** D-08/D-09/D-07; explicit written owner G-WRITE opening.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `new extension write-policy helper or policy.ts; proposal.ts; security tests; task threat/decision record; no production Apply`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

RV-12: L-05/L-06/L-08 diagnostics explicitly cover write-policy/protected/stale/spoofed approval refusals against the refusing stub, with zero writes and zero code/path/credential disclosure.

Protected/execution-adjacent paths, symlink/race/stale/dirty/version changes and forged approvals fail with zero writes. Owner approves threat model and explicitly opens G-WRITE in writing; this card alone never permits writes.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Assert typed correlated security-refusal events exist as well as sentinel non-disclosure; a silent diagnostic sink is not useful-evidence PASS.

Policy matrix, adversarial fixtures, webview spoof, concurrent proposal and refusing-stub invariant tests; independent Claude security review.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

File/apply permission is separate from ability to propose; approval binds principal/project/session/target/base/candidate and invalidates on change.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
