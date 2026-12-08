# RISE-T14 — Real-model edit and tool capability evaluation

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-06; MS-12 local-development slice. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** John — provisional, owner approval required.

**Separate human reviewer:** Sahar — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

No host conversation/history implementation is needed: use the existing bounded single-turn adapter/prompt fixtures and scoring inputs. Define scoring independent of runtime, then use the approved local model to evaluate edit format and structured-tool behavior with repeatable synthetic tasks and predeclared scoring; no product agent implementation.

## Dependencies and readiness

**Requires:** [RISE-T06](RISE-T06.md)

**Decision / external gate:** D-10/D-11 thresholds, approved local model and allowed experiment scope; actual RISE evaluation additionally requires T11b/access authorization.

Dependency-ready never means authorized. Owner freezes the actual task scope/paths, contract revision, shared-file coordination, tests and permitted access before implementation. Baseline [MS-01 closure](../../VERIFICATION.md#11-c07ms-01-closure-2026-11-27) remains unchanged.

## Permitted work boundaries after separate authorization

Candidate paths: `evaluation/` (new synthetic model-evaluation runner, fixtures and deterministic scoring tests, outside shipped extension/backend and separate from the engineering harness); this card’s evidence addendum. No application changes. These are future implementation boundaries, not permission in this documentation task. Freeze an explicit path list before work; a new dependency, endpoint, configuration exception or deployment action needs applicable owner authorization. No unrelated refactor, publication, branch/history rewrite, auto-commit or push. Preserve all original applicable requirements under the [Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft).

## Acceptance criteria

Use T06 provider-neutral structured call/result types and the accepted team contract semantics; adapt model-specific wire formats only through the approved provider adapter. Evaluation must use approved endpoint/transport/proxy/TLS/data rules and cannot invent an incompatible tool protocol or bypass transport to obtain a better score. If the T06 adapter lacks the minimum structured evaluation seam, record the gap for a bounded owner-authorized T06 revision before those runs; do not silently implement T15 product transport inside evaluation.

Report actual model/runtime/digest/settings, raw outcomes/variance and GO/LIMITED GO/NO-GO per operation. Owner sets thresholds before scored runs; local GO is only local-development evidence. If the local model lacks a required capability, record NO-GO/unsupported for that profile, not a product-wide veto. The same procedure may evaluate the actual RISE profile once T11b and its access authorization are complete; record that evidence separately. At least one real approved profile must pass the relevant thresholds before enabling its model-dependent integration. Existing overflow protections remain active.

All relevant original milestone acceptance/DoD obligations remain unless an explicit prospective revision in Master Plan §18 changes scope/dependencies. No silent waiver of tests or security gates; frozen C07 criteria/history are not revised.

## Required tests and evidence

Mock tests for scoring logic; real local-model edit/tool runs, negative/injection examples and timings. Actual RISE evaluation, if available here, is separate from local results; T23/T24 still require the complete target security/performance/integrated acceptance. Conditional dependency: actual RISE runs here additionally require [RISE-T11b](RISE-T11b.md); local/scoring work does not wait for it.

Use the final [three-tier test policy](../../development-plan/00_MASTER_PLAN.md#183-testing-and-evidence): deterministic mocks/FakeProvider, real local model, actual RISE server. Record exact commands/cwd, source/package/profile identity, environment, counts/results, tier and limitations. Local/mock PASS never establishes RISE compatibility. No execution evidence exists for this card yet. Missing model access blocks only affected verification and dependent gates; unrelated cards can progress after authorization.

## Security considerations

No confidential repositories, auto-edit/test execution, model downloads or bypass of precheck to improve score.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
