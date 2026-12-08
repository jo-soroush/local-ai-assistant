# RISE-T03 — Privacy-preserving diagnostic foundation

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-02 diagnostic slice. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** John — provisional, owner approval required.

**Separate human reviewer:** Sahar — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Implement allowlisted diagnostics and request/session/run correlation for existing paths; bounded output and safe exception reporting; retain Master Plan §9.5 L-01–L-04/L-06–L-09 obligations.

## Dependencies and readiness

**Requires:** [RISE-T01](RISE-T01.md)

**Decision / external gate:** D-13 approved defaults or explicit retention/access decision.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `backend/app/main.py; backend/app/config.py; backend/app/streaming.py; new backend/app/diagnostics.py; vscode-extension/src/client.ts; stream.ts; extension.ts; new diagnostics.ts; corresponding tests`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

RV-10: include the legacy non-streaming provider error paths in safe public error handling; URLs, model/configuration details, raw provider bodies and exception text must not leak before remote deployment. Preserve envelope/status/code compatibility; any intentional message sanitization is documented in its authorized security task, never retroactive C07 rewriting.

Injected faults produce required useful stage/code/correlation events and zero payload sentinels. Missing/unobservable metrics are labelled; caps, logging failure and disposal never leave work busy. Persistent application-managed logs remain off absent D-13 approval.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Sentinel/captured response/log tests cover legacy unavailable/model-missing/timeout/malformed and unexpected exceptions, not just streaming; T09 remote acceptance requires this evidence.

Mock/FakeProvider fault matrix across legacy/stream/cancel paths, sentinel capture at all applicable sinks, bounded-log exhaustion/failure tests; local-model diagnostic sample separately attributed.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

No prompts, content, sensitive paths, transcript or token values in events. Use approved opaque correlation IDs; safe fallback logging only.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
