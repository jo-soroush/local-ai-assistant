# RISE-T17 — Read-only agent integration and recovery

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-14 integration slice. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Sahar — provisional, owner approval required.

**Separate human reviewer:** Philip — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Wire evaluated profile’s structured model turns to the bounded controller and protected tools; safe failure/recovery and explicit new-run retry.

## Dependencies and readiness

**Requires:** [RISE-T10](RISE-T10.md), [RISE-T12](RISE-T12.md), [RISE-T15](RISE-T15.md), [RISE-T16](RISE-T16.md), [RISE-T28](RISE-T28.md)

**Decision / external gate:** Real profile-specific tool GO; independently reviewed preceding contracts/modules.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `extension agent.ts; agent-client.ts; extension.ts; tools.ts; backend agent.py; admission.py; integration tests`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

RV-03/RV-04: preserve all earlier accepted tool observations across a bounded investigation, using the contract’s server-owned history and [restricted loopback read-only profile](../../contracts/RISE_TEAM_API_V1.md#restricted-loopback-development-profile) for local development. Content search completion is required here (T28), not for T15 transport implementation.

Multi-step synthetic investigation has grounded tool results and one run outcome; step/invalid-call/time/permission budget exits are truthful. Stop during model/tool and failure/free-slot recovery are demonstrated; reload never claims durable recovery.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Demonstrate a multi-step investigation where a later turn needs two earlier tool results; assert stable IDs/order, no forged/replayed history, isolation, byte/context limits and cancellation/expiry cleanup. Test forbidden local-profile remote mode/binding and policy escalation.

FakeProvider failure matrix plus real read-only investigation/cancel/recovery on the approved passing local or actual RISE profile, with tier identified. A local profile lacking tool support is reported unsupported and does not veto an evaluated RISE profile. Actual RISE behavior, revocation and multi-user outcomes remain T23.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

No auto-apply, test/shell/web tools, parallel tools or replay of uncertain operations.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
