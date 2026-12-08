# RISE-T11a — RISE target discovery

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-E0/MS-E1 target-discovery slice; CAP-39/42/46/53 facts. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** John — provisional, owner approval required.

**Separate human reviewer:** Philip — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** M (review/load signal, not a duration estimate).

## Purpose and scope

Discover the actual RISE protocol/model/runtime, context limits, structured Tool Calling, streaming, finish reasons and cancellation using approved synthetic inputs. This is an early facts/evidence task, not product adapter development.

## Dependencies and readiness

**Requires:** [RISE-T01](RISE-T01.md)

**Decision / external gate:** T01 accepted early discovery scope/contract; approved RISE access, synthetic inputs and relevant RISE contacts. Unresolved target facts are the purpose, not prerequisites to knowing them. Dependency-ready is not authorization. Team governance requires explicit owner acceptance of Master Plan §18, then this card separately needs owner GO. This is one split unit of [RISE-T11](RISE-T11.md); no unrelated identifier is renumbered.

## Permitted work boundaries after separate authorization

Future permitted changes: a documentation/evidence addendum to this card and approved private discovery artifacts only. No product/test/CI/runtime configuration code changes, service disruption or model installation. Existing authorized tools may contact only the approved target during a separately authorized window; no current product remote mode or authentication bypass is used.

## Acceptance criteria

Record endpoint/protocol identity (private locator where appropriate), model/runtime/version/digest and available licence/source metadata (CAP-53), capability supported/unsupported/unknown states and actual measured boundaries. Unknown facts remain unknown. Synthetic tool/stream/context/cancel observations include method/result and provenance; discovering unsupported mandatory Tool Calling opens the explicit RV-17 decision gate, not a feature PASS. No product integration is claimed.

## Required tests and evidence

Review supplied runtime/API/configuration facts and perform only separately permitted synthetic discovery probes against the actual target. No FakeProvider/local substitute for these RISE facts. T01 planning/early discovery contract, named access/data permission and test window suffice; T06/T09/T10/T12 product completion is not required.

Keep Mock/FakeProvider, real local-model and actual RISE evidence distinct. No mock/local PASS establishes RISE support; no inference contact occurs in this documentation correction.

## Security considerations

Approved access with required TLS/auth/data controls using existing approved tools; never expose or repoint the unauthenticated prototype. No confidential workspace inputs or production disruption. Facts do not self-certify licence/IP/organizational approval.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
