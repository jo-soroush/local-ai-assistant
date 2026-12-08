# RISE-T06 — Provider selection and capability foundation

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** CAP-39/41/42; MS-E1 portability slice. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** John — provisional, owner approval required.

**Separate human reviewer:** Philip — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** M (review/load signal, not a duration estimate).

## Purpose and scope

Primary owner of `GET /v1/capabilities`, capability/profile schemas and minimal provider-neutral tool-call/result types needed by T14. First create `backend/app/team_protocol.py` and `vscode-extension/src/teamProtocol.ts` with the contract types; do not implement an Agent loop/transport. T12 adds the common stream validation/parser and T15 implements its Agent subset. Protect/filter the capabilities route using T07/T08 when available; until then the route must remain unavailable/deny-by-default rather than exposing unauthenticated metadata.

Add minimal neutral provider configuration, factory selection, capability/profile types and readiness/counting seams; preserve existing Ollama implementation and configuration compatibility.

## Dependencies and readiness

**Requires:** [RISE-T01](RISE-T01.md)

**Decision / external gate:** Provider-neutral contract; final RISE protocol not needed to build this foundation.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `backend/app/config.py; llm/base.py; llm/factory.py; llm/ollama.py; schemas.py; main.py; new backend/app/team_protocol.py; new vscode-extension/src/teamProtocol.ts; corresponding tests; backend/README.md`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

Supported adapter can be selected by validated configuration; unknown provider/unsupported capability fails clearly; extension/controller imports no Ollama/Qwen formats. Capabilities are supported/unsupported/unknown with profile identity and evidence tier; unknown required capability disables that operation.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Configuration/adapter contract tests with mocks plus existing local-Ollama regression and real-model checks. Actual RISE compatibility remains for T11b; no RISE PASS from these tests.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

No universal framework, cloud fallback, runtime auto-install or loopback-policy relaxation. Credentials remain separate from endpoint URLs and public metadata.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
