# RISE-T18 — Agent Activity UI and permission visibility

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-15 read-only slice. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Philip — provisional, owner approval required.

**Separate human reviewer:** Sahar — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** M (review/load signal, not a duration estimate).

## Purpose and scope

Render host-owned run/step/tool request, permission, bounded result/error and verified outcome state; controls driven by real controller events.

## Dependencies and readiness

**Requires:** [RISE-T05](RISE-T05.md), [RISE-T16](RISE-T16.md)

**Decision / external gate:** Accepted event contract; no dependency on completed editing.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `vscode-extension/src/webview.ts; extension.ts; agent.ts; view.ts; UI/wiring tests`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

RV-19: implement the minimal closed, typed [webview/host boundary](../../contracts/RISE_TEAM_API_V1.md#typed-webview-to-host-boundary), including trusted view epoch/session binding and host-derived identity/policy. No webview Apply/approve/execute-tool authority.

Each action/denial/result is visible without inventing success; actual counters/limits shown, Stop available during run, stale events ignored. No misleading completion from model text; keyboard/theme/narrow-view behavior checked. Integration uses T17 at T24.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Reject wrong/unknown versions/types/fields, stale/replayed IDs and forged path/project/credential/action messages before side effects; verify native approval cannot be synthesized by model/webview content.

Model-independent event/wiring/UI tests and authorized real Extension Host checks; local/RISE end-to-end coverage at T24.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

Strict CSP and textContent retained; no token, raw diagnostics or webview Apply authority; read consent not blanket write approval.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
