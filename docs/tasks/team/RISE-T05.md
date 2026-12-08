# RISE-T05 — Host-owned sessions and New Chat

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-04. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Philip — provisional, owner approval required.

**Separate human reviewer:** John — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** M (review/load signal, not a duration estimate).

## Purpose and scope

A limited extraction of the existing message dispatch into proposed `vscode-extension/src/messageRouter.ts` is permitted only to separate validated routing from session state; first define the team UI union in `uiProtocol.ts`. Preserve legacy C07 handlers, guards, cancellation and public behavior with regression evidence; no general extension refactor. T08, not T05/T09, first creates `policy.ts`. Coordinate later T09/T12/T18/T22 integrations against this routing boundary.

Add one in-memory host-owned conversation, completed/failed/stopped turn states, New Chat and replay after view re-resolution.

## Dependencies and readiness

**Requires:** [RISE-T01](RISE-T01.md)

**Decision / external gate:** Contract accepted; no model availability gate for state logic.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `vscode-extension/src/extension.ts; view.ts; webview.ts; new conversation.ts; new messageRouter.ts; new uiProtocol.ts; corresponding tests`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

RV-19: New Chat/chat requests and host session replay use the closed typed team webview/host contract; validate view epoch/session/message identity before side effects, without broadening the preserved legacy C07 flow.

New Chat cancels old work, clears state and rejects late events; view re-resolution replays exact host state; identity/project/endpoint switch resets or explicitly partitions state and pending approvals. View-only disposal cancels work/drops pending attachments and approvals but retains the host transcript for re-resolution; New Chat/logout/account/project/endpoint change or extension deactivation clears it. This explicitly revises the future MS-04 disposal assumption; actual reload loses state and does not claim durable recovery.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Include unknown/wrong-type/extra-field, stale-view/session and replayed team-message negatives; no forged message may send model content, attach arbitrary paths or acquire native Apply authority.

Pure store/lifecycle tests, existing fake-host wiring tests, hidden/replaced/disposed view cases and GUI session checks where authorized.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

No transcript persistence/logging; old view cannot select a new session or consume attachments; credentials never enter store.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
