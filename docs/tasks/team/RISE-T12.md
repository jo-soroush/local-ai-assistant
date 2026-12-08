# RISE-T12 — Multi-turn history and context budgeting

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-05. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** John — provisional, owner approval required.

**Separate human reviewer:** Philip — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Add bounded history, completed-turn inclusion, server validation and deterministic disclosed trimming using provider-aware budgets.

## Dependencies and readiness

**Requires:** [RISE-T04](RISE-T04.md), [RISE-T05](RISE-T05.md), [RISE-T06](RISE-T06.md), [RISE-T08](RISE-T08.md)

**Decision / external gate:** D-07 source semantics; approved limits/counting policy.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `backend/app/schemas.py; prompt.py; main.py; llm/base.py; llm/ollama.py; new history.py; backend/app/team_protocol.py; extension conversation.ts; client.ts; teamProtocol.ts; new team-stream.ts; stream.ts only preserved legacy/shared-safe helpers; tests`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

Use T08 identity/project/session and `chat`/`history` authorization in every new conversation request, including the fixed read-only development profile. Own `/v1/conversation/stream` and common team SSE validation/serialization/parser using the accepted shared envelope and conversation subset; no new legacy C07 event types. Trim metadata precedes output, and Failed/Stopped/cut-off replies are excluded from completed history.

Reject client system roles and oversize inputs; preserve current message/system and response reserve; omit oldest complete turns deterministically with notice. Context/attachments do not silently carry into later turns. Empty history preserves legacy behavior; limits derive from actual profile.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Cover both development and authenticated request binding, denied/mismatched projects, host-rejected stale/foreign sessions, malformed session UUIDs, missing permissions, shared-envelope framing/IDs/order, trim counts, terminal/error/truncated-stream handling and Stop/disconnect cleanup; zero side effects on invalid input. T15 consumes this parser and adds Agent-subset tests rather than another envelope.

Deterministic Unicode/trim/boundary/property tests with mock counts; real local-model follow-up/context-limit checks; actual RISE budget compatibility in T23/T24.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

No transcript logs/persistence; project/account/session binding; unknown context capacity cannot produce a false fit guarantee.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
