# RISE-T04 — Context policy and protected-read regression

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-03. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Philip — provisional, owner approval required.

**Separate human reviewer:** Sahar — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** M (review/load signal, not a duration estimate).

## Purpose and scope

Set buffer/disk and remote-sharing behavior, derive what-was-sent summary from actual payload, document limits and lock existing read safeguards.

## Dependencies and readiness

**Requires:** [RISE-T01](RISE-T01.md)

**Decision / external gate:** D-05/D-06/D-07/D-12 and supported-platform decision.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `vscode-extension/src/context.ts; workspace.ts; extension.ts; webview.ts; corresponding tests; docs/LIMITATIONS.md`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

RV-11: before remote code sharing, editor-context eligibility must match or exceed attachment protection, including .git/.aws, .npmrc/.netrc/.pypirc, secret/key names, protected path components and symlink real targets. Reuse shared policy or prove parity; never weaken attachments to match context.

Summary matches serialized input; context-off sends no editor content; all original traversal/symlink/protected/binary/size/special-file/race cases remain covered; project/account changes clear stale context/attachments.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Run the same protected-name/path/realpath/private-key fixture matrix through both editor context and attachment selection; protected context never reaches serialized payload. T09 now requires T04.

Deterministic filesystem/editor/serialization tests with synthetic files; manual unsaved-buffer and multi-root checks under separate authorization; no new model required for policy checks.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

No widening reads; client/server path metadata never authorizes backend file access; retain acknowledged race/secret-detection limits.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
