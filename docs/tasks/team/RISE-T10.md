# RISE-T10 — Readiness and bounded admission

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-02 readiness/admission slice. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Sahar — provisional, owner approval required.

**Separate human reviewer:** John — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** M (review/load signal, not a duration estimate).

## Purpose and scope

Primary owner of `GET /v1/ready` and the single shared Host allowlist/DNS-rebinding enforcement for legacy and team routes. T08 configures the restricted profile and tests effective startup/listener safety; T09 integrates approved remote settings. No duplicate enforcement in those cards.

Implement bounded readiness/cache and global admission slots for legacy and streaming paths, safe busy errors and UI status. Add per-principal limits when T07 is available; T23 verifies service-wide limits.

## Dependencies and readiness

**Requires:** [RISE-T03](RISE-T03.md), [RISE-T06](RISE-T06.md)

**Decision / external gate:** Approved initial cap; local-model access only for real sample.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `backend/app/main.py; config.py; llm/base.py; llm/ollama.py; new admission.py; vscode-extension/src/client.ts; extension.ts; webview.ts; tests`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

RV-07: enforce explicit Host name/port allowlists for local and separately approved remote modes, including the restricted local development profile. Foreign/attacker Host headers and unapproved origins refuse before request/model work; loopback binding alone is not DNS-rebinding protection. No localhost-policy weakening.

Liveness and ready/model-missing/unavailable states differ; readiness reveals no internal secrets. Slots free on success/error/timeout/cancel/disconnect/header failure; logs distinguish request acceptance and observed upstream release.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Negative Host tests include a remote domain resolving to loopback, attacker Host with a loopback socket, incorrect port, wildcard and proxy-forwarded host spoofing; do not trust forwarded headers without an explicitly configured trusted proxy. Permitted loopback names/ports still work.

FakeProvider concurrency/cleanup tests and mocked readiness faults; real local-model saturation/cancel sample; RISE capacity verified only in T23.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

Fail fast initially; no queue, unbounded registry or multi-worker global-limit claim. Single-worker default until coordinated accounting is approved.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
