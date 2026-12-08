# RISE-T16 — Bounded agent lifecycle kernel

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-14 model-independent slice. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** John — provisional, owner approval required.

**Separate human reviewer:** Philip — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** M (review/load signal, not a duration estimate).

## Purpose and scope

Implement pure host run controller with preparing/awaiting model/awaiting permission/executing tool and terminal states, finite budgets and stale suppression.

## Dependencies and readiness

**Requires:** [RISE-T01](RISE-T01.md), [RISE-T05](RISE-T05.md), [RISE-T13](RISE-T13.md)

**Decision / external gate:** Accepted run contract; no actual RISE dependency for kernel tests.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `new vscode-extension/src/agent.ts; conversation.ts; view.ts; tools.ts; lifecycle tests; no new runtime-specific adapter code`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

Every defined transition terminates or stays under finite deadline/counter; Stop is idempotent and aborts active operation; New Chat, view/account/project switch prevent stale updates. No background/durable auto-resume or retries of mutating actions.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Direct transition/property tests, scripted FakeProvider/transport events, timeout/cancel races, one-active-run and invalid/duplicate call tests. Real end-to-end agent behavior is T17.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

Host owns controller; backend separately enforces access/quotas; run IDs are not credentials; no editing or shell tools.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
