# RISE-T11 — Retained split parent: RISE discovery and adapter integration

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-E1 provider slice; CAP-39/42/46. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Philip — provisional, owner approval required.

**Separate human reviewer:** Sahar — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

**Disposition: SPLIT PARENT — no independent implementation unit.** RV-05 retains this ID/path for traceability. [RISE-T11a](RISE-T11a.md) owns early discovery; [RISE-T11b](RISE-T11b.md) owns adapter integration. Earlier broad scope is narrowed into those units, with the pre-correction card preserved in private recovery.

## Purpose and scope

Track the accepted completion/evidence of T11a and T11b; do not duplicate either implementation or renumber other cards.

## Dependencies and readiness

**Requires:** [RISE-T11a](RISE-T11a.md), [RISE-T11b](RISE-T11b.md)

Team governance remains inactive until owner acceptance of §18. Each child needs separate authorization. Parent coordination does not block early discovery or grant implementation access.

## Permitted work boundaries after separate authorization

This parent has no independent source/configuration/test changes. Only record child references and disposition; candidate integration paths are governed by T11b.

## Acceptance criteria

Both split units have independently reviewed evidence and owner dispositions; unresolved target/compatibility facts remain explicit. This aggregate reference is not another completed capability or an extra release gate beyond its children.

## Required tests and evidence

Documentation/reference and child-evidence consistency only; no duplicate model runs. Retain all child Mock/local/RISE evidence boundaries.

## Security considerations

No model downloads, external fallback, production disruption or bypassing G-REMOTE; redact private deployment locators in published artifacts.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
