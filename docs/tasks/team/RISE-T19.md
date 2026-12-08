# RISE-T19 — Single-file proposal generation and patch validation

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-07. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Sahar — provisional, owner approval required.

**Separate human reviewer:** John — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Generate bounded neutral proposals for explicitly selected eligible file; validate exact-match edits into an in-memory candidate with no writes.

## Dependencies and readiness

**Requires:** [RISE-T03](RISE-T03.md), [RISE-T04](RISE-T04.md), [RISE-T05](RISE-T05.md), [RISE-T08](RISE-T08.md), [RISE-T14](RISE-T14.md)

**Decision / external gate:** D-07/D-10 and owner-accepted proposal format and real-profile evaluation; local unsupported may use T14 actual RISE evaluation after T11b, not mocked generation as a real PASS.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `backend schemas.py; prompt.py; main.py; new edits.py; extension new proposal.ts; client.ts; extension.ts; tests`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

Every proposal request is authenticated and bound to the current project/profile/session by T07/T08 with explicit `edit.propose`; the read-only development profile always denies it. A separately owner-authorized authenticated loopback grant is required for local real-model proposal integration; absent grant is BLOCKED, never an implicit development permission. Proposal generation cannot apply a file; native Apply remains separately gated by T21/T22/G-WRITE.

RV-12: L-05/L-06/L-08 diagnostics explicitly cover proposal creation, validation success/failure and safe refusal, with correlated typed outcome/IDs and zero prompt/base/candidate/diff/path leakage.

Unknown fields/model paths, missing/ambiguous/overlapping/empty/oversize edits refused; no whole-file overwrite fallback. Candidate equals exact intended change preserving line endings; invalid output gives safe explanation, not inferred edit.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Negative route tests cover synthetic read-only profile, missing/expired credentials, wrong project, host-rejected stale/foreign session, malformed session UUID and absent `edit.propose`, with no model call or file write. A separately approved authenticated loopback proposal succeeds only within its explicit grant and still performs zero writes.

Capture proposal/validation/error diagnostic sinks and assert required event fields plus zero synthetic content/token/path sentinels, including malformed output and logging failures.

Deterministic malformed/Unicode/CRLF/hash/overlap tests; static no-write checks; real local-model format cases from T14; actual RISE generation at T24.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

No target choice by model, writes/diff/apply/agent-editing; preserve protected targets and diagnostics confidentiality.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
