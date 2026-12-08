# RISE-T01 — Team contracts and decision readiness

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** Cross-cutting. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Sahar — provisional, owner approval required.

**Separate human reviewer:** Philip — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** M (review/load signal, not a duration estimate).

## Purpose and scope

Ratify the proposed team release profile, interface revision, trust boundaries, testing tiers and unresolved decision register; no application implementation.

## Dependencies and readiness

**Requires:** None among team cards; preserved MS-00/MS-01 baseline required.

**Decision / external gate:** Owner acceptance of the documentation/contract and provisional assignments; D-02/D-03/D-04/D-05/D-19 as applicable.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `docs/development-plan/00_MASTER_PLAN.md; docs/contracts/RISE_TEAM_API_V1.md; harness/policy/ENGINEERING_POLICY.md; this card`. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

Record D-24 as PENDING: applicable data owner and RISE policy must approve permitted data classifications, external developer-AI destinations (Codex, Claude and others), retention/access restrictions and evidence before confidential RISE content is sent. No approval is inferred from roadmap acceptance or this documentation pass. Record the separate bounded C-09/D-22 authentication/policy implementation decision and its downstream gates, not an unrestricted Enterprise GO. After baseline acceptance, an exact reviewed snapshot needs a separately owner-authorized baseline commit; this card/planning pass does not stage or commit.

Contribution/licence/ownership decision prerequisite (RV-09/RV-18): record who must confirm applicable repository contribution terms, licence and ownership arrangements before contributions requiring them proceed. Do not invent agreements, create a licence or claim RISE legal approval. Planning closes once its defined contract/decision-register requirements and explicit downstream gates are accepted; unresolved model/access/legal terms block only affected contributions/downstream work, not independent documentation planning.

Owner records accepted planning/interface revision and a complete decision register with named owners and explicit downstream gates. T01 can close without resolving every runtime/access/contribution term: only its defined planning and contract requirements must be accepted; unresolved matters block the downstream work requiring them. No product tests or model access are required to close this documentation card. No implementation permission is inferred from contract acceptance.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Specify a reproducible reference local-model test profile: approved installed model tag/digest, runtime/version, adapter/protocol revision, loopback endpoint, context/output limits, decoding settings/seed where supported, synthetic fixture/scoring revision, launch/preflight/test commands and environment. Record unknowns and availability explicitly; no silent download or RISE target assumption. T02 consumes this profile for controlled jobs; reference-profile definition is planning, not an executed integration PASS.

Documentation review verifies every unresolved arrangement has a named decision owner/affected work gate; no legal compliance claim or demand to resolve all external facts before T01 closure.

Markdown links, capability/card traceability, dependency DAG, schema walkthrough and independent interface/security review.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

Preserve C01–C07, frozen C07 contract, MS-00/MS-01 and G01–G11. No ownership/IP or organizational sign-off invented.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
