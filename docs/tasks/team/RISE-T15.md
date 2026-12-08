# RISE-T15 — Neutral structured tool turns and agent transport

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-13 model-dependent slice. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Philip — provisional, owner approval required.

**Separate human reviewer:** John — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Consume T06 neutral tool-call/result types and implement adapter normalization plus versioned Agent endpoints. Extend T12's common team stream parser with its Agent subset, never a second envelope/parser; retain C07 v1 unchanged.

## Dependencies and readiness

**Requires:** [RISE-T03](RISE-T03.md), [RISE-T06](RISE-T06.md), [RISE-T08](RISE-T08.md), [RISE-T12](RISE-T12.md), [RISE-T13](RISE-T13.md), [RISE-T14](RISE-T14.md)

**Decision / external gate:** Profile-specific real tool GO from T14 (actual RISE path also requires T11b); approved agent protocol; actual RISE evaluation later.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `backend/app/llm/base.py; active adapter; schemas.py; main.py; new agent.py; backend/app/team_protocol.py; extension new agent-client.ts; teamProtocol.ts; team-stream.ts; stream.ts only shared-safe helpers; tools.ts; tests`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

RV-03/RV-04: use the restricted loopback read-only profile for local runs. Server retains the bounded ordered call/result history throughout the active run, reconstructing all prior complete pairs on each turn; no single-observation consume-and-forget behavior.

Only complete schema-valid tool calls become actionable; model-specific formats stay in adapter. Pending call/result IDs, argument limits, ownership, replay and mismatches are enforced; incompatible client fails clearly. Model-dependent feature enabled only on the real evaluated profile; local unsupported does not establish RISE unsupported. An actual RISE GO may satisfy the profile gate through T14 with T11b complete.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Turn 3 must include accepted result 1 and result 2 with correct IDs/order. Test forged/replayed/cross-project observations, 96 KiB/record/context caps and complete cleanup on every exit. Local-profile negative tests follow the [contract](../../contracts/RISE_TEAM_API_V1.md#restricted-loopback-development-profile).

Deterministic split-frame/Unicode/schema/replay tests with FakeProvider and real tool round-trip on the approved passing local or actual RISE profile, recording the tier. Full RISE/security/multi-user claim still waits for T23; mocked tests alone never enable a claimed real integration. Legacy chat schema/events remain unchanged.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

No execution of partial JSON, unknown model tools, caller-provided system prompt or server-issued Apply approval.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
