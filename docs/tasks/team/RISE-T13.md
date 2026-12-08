# RISE-T13 — Protected agent tool registry and file listing/reading

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-13 model-independent slice; CAP-15/17/35. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Sahar — provisional, owner approval required.

**Separate human reviewer:** John — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** M (review/load signal, not a duration estimate).

## Purpose and scope

Create strict extension-side tool registry/router reusing readFile/searchFiles safeguards; expose list_files and read_file under run permission.

## Dependencies and readiness

**Requires:** [RISE-T04](RISE-T04.md), [RISE-T08](RISE-T08.md)

**Decision / external gate:** T01 tool contract and approved read-permission granularity.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `vscode-extension/src/workspace.ts; new tools.ts; policy.ts; extension.ts; corresponding tests`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

RV-04/RV-16: local development consumes the restricted [loopback read-only profile](../../contracts/RISE_TEAM_API_V1.md#restricted-loopback-development-profile) implemented by T08; no production auth bypass. T13 verifies extension-side profile, project/root/session and read-only permission restrictions; backend profile activation, listener-binding and Host enforcement belong to T08, not T13. Implement paired bounded file-line ranges and capped list recursion exactly as the contract, preserving whole-file guards.

Unknown tools/keys, invalid path/root/ranges, protected content and resource excess fail closed; every call has typed result/denial and cancellation. Listing has no implicit content reads; no model tool execution is enabled by this card alone.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Consume T08's backend security evidence. T13's extension-side negatives cover a remote endpoint presented as a local profile, incorrect profile/project/root/session, write/admin-capability escalation and range/depth/entry/byte/time limits; denied calls cause zero unauthorized reads/writes. T13 does not implement or own backend bind/Host checks.

Existing filesystem/race suite plus registry/schema/permission/cancellation/budget tests using synthetic workspaces; zero writes/static forbidden-API check.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

No second weaker read path; native consent and effective server policy required; no backend client-path reads.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
