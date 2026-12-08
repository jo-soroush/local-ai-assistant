# RISE-T22 — Explicit Apply Reject and verified Undo

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-10. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Sahar — provisional, owner approval required.

**Separate human reviewer:** Philip — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Implement native explicit Apply/Reject for one existing eligible file using guarded WorkspaceEdit; verify resulting buffer and Undo.

## Dependencies and readiness

**Requires:** [RISE-T21](RISE-T21.md)

**Decision / external gate:** T21 closed and G-WRITE explicitly open; D-09 finalized.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `new vscode-extension/src/apply.ts; proposal.ts; diff.ts; policy.ts; extension.ts; corresponding tests`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

RV-12/RV-19: L-05/L-06/L-08 diagnostics explicitly cover native approval/rejection, guarded Apply success/failure, stale/security refusals and verified Undo outcomes. Events match actual buffer results; no webview/model message grants Apply.

No write without valid current native approval; recheck identity/path/policy/version/base/candidate; negative cases leave state unchanged. Success means buffer equals previewed candidate; Undo returns exact base; truthful failed/partial outcome with no overwrite rollback.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Correlate actual native approval/apply/refusal/failure/Undo outcomes and test zero code/diff/path/token leakage, logging failure and forged webview Apply messages.

Deterministic negative/mocked apply results plus real Extension Host Apply/Reject/stale/Undo cases; local-model proposal-to-apply integration; RISE generation/edit acceptance in T24.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

Buffer-only/user save proposed default unless D-09 decides otherwise; no automatic agent edit, direct fs writes, new/multi-file, shell or Git operations.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
