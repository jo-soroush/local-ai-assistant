# RISE-T08 — Server-enforced project and tool policy

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** CAP-63 new project policy; MS-E1/MS-E4. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Sahar — provisional, owner approval required.

**Separate human reviewer:** Philip — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Implement project membership, operation capabilities and versioned effective policy checks on every application operation and run/tool continuation.

Configure and verify the backend security settings for the [restricted loopback-only development profile](../../contracts/RISE_TEAM_API_V1.md#restricted-loopback-development-profile): its fixed synthetic development identity/project and fixed read-only access policy. T10 owns the shared Host allowlist enforcement and its negative tests; T08 consumes that enforcement and verifies the effective restricted configuration, without duplicate middleware. T13 consumes this profile; it does not implement backend binding or Host enforcement. T08 first creates `vscode-extension/src/policy.ts` with the minimal effective-policy types/client checks; T09 and tool/edit cards extend or consume it through coordinated changes, never create competing copies.

## Dependencies and readiness

**C-09/D-22 authorization prerequisite:** before implementing authentication/project-policy infrastructure, obtain a written, bounded owner decision revising the prototype no-authentication-platform constraint for the named cards, selected mechanism, permitted paths and loopback test environment. Accepting Master Plan §18 or T01 alone does not grant this exception or unrestricted Enterprise scope. T09 additionally requires topology/TLS/data decisions and G-REMOTE before remote use; no remote development-profile fallback. D-22 remains OPEN until that decision is recorded.

**Requires:** [RISE-T01](RISE-T01.md), [RISE-T03](RISE-T03.md), [RISE-T07](RISE-T07.md), [RISE-T10](RISE-T10.md)

**Decision / external gate:** Approved membership/capability administration and role-to-capability matrix.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `new backend/app/policy.py; backend/app/config.py; auth.py; main.py; schemas.py; corresponding tests; new vscode-extension/src/policy.ts; extension.ts`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

Serve `GET /v1/projects/{project_id}/policy` and own the effective-policy schema. The fixed read-only profile permits conversation `chat`/`history` under the contract identity/project and fresh host session, but refuses `edit.propose`/`edit.apply`. Authenticated loopback edit-proposal grants require a separately recorded owner decision and explicit project membership; no development-profile permission widening. T12/T19 must consume these route guards.

Unknown project/action denied; spoofed principal, cross-project run/result and stale policy rejected; local policy may only narrow server permissions. Policy changes/revocation cancel or refuse pending work as defined by contract.

The development profile derives the fixed synthetic principal `11111111-1111-4111-8111-111111111111` and project `22222222-2222-4222-8222-222222222222` internally. Its fixed policy permits only the contract's bounded read-only operations; it grants no edit/admin or production authorization and never substitutes for failed remote authentication. Refuse activation with remote mode, non-loopback or wildcard/LAN binding, or unsafe proxy configuration. Configure the profile's allowed loopback Hosts for T10's shared enforcement and verify it is active. Verify the actual server listener binding, including launch/server overrides, rather than trusting an application setting or default; if a supported launch path cannot establish a safe effective binding, fail closed before model/tool work.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Test new conversation and proposal requests with the correct/wrong synthetic project and forged principals; host tests reject stale/foreign sessions before sending. Backend session IDs are correlation, not authority or attestation of client history. Read-only edit proposals, non-loopback inference endpoints and failed remote authentication followed by local fallback must refuse before model work. Verify the configured Host restriction using T10's implementation/tests; do not write another Host middleware.

Permission matrix, deny-by-default, cross-user/project replay, active-run policy change and privileged-operation tests; property tests or exhaustive table cases using synthetic principals.

Mandatory profile negatives cover remote mode, non-loopback/wildcard/LAN listener addresses, unsafe proxy configuration, non-loopback inference endpoints, failed remote authentication with attempted local fallback, altered synthetic identity/project and requested write/admin escalation. Include isolated server-launch verification of the actual listening socket/address and cases where CLI/server binding overrides conflict with a loopback application setting. Unsafe or unverifiable effective binding must refuse the profile; also verify the permitted loopback read-only case. These are future acceptance tests, not tests run by this documentation correction.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

Project IDs and tool/model output are not authority. Server permissions cannot override protected files or native Apply approval; do not claim server attestation of an altered client’s filesystem behavior.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
