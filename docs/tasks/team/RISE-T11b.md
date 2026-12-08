# RISE-T11b — RISE adapter integration

**Authorization: PLANNED / NOT AUTHORIZED.** Documentation draft for independent Claude review and owner acceptance. Creating this card does not authorize implementation, tests, servers, dependencies, CI execution, remote access or deployment.

**Milestone traceability:** MS-E1 provider slice; CAP-39/42/46. Existing milestone IDs are retained; this planning ID is not a new completed milestone or a final C-number assignment.

**Primary implementer:** Philip — provisional, owner approval required.

**Separate human reviewer:** Sahar — provisional, owner approval required.

**Independent review:** Claude, read-only, in addition to human peer review.

**Relative complexity:** L (review/load signal, not a duration estimate).

## Purpose and scope

Implement only provider/configuration/transport changes justified by T11a discovery. Compatible protocol plus validated semantics should be configuration-only; otherwise isolate the supported target protocol in an adapter.

## Dependencies and readiness

**Requires:** [RISE-T06](RISE-T06.md), [RISE-T09](RISE-T09.md), [RISE-T10](RISE-T10.md), [RISE-T11a](RISE-T11a.md)

**Decision / external gate:** T11a facts, owner-selected target/protocol, accepted provider/transport contracts and approved real-server test access. Dependency-ready is not authorization. Team governance requires explicit owner acceptance of Master Plan §18, then this card separately needs owner GO. This is one split unit of [RISE-T11](RISE-T11.md); no unrelated identifier is renumbered.

## Permitted work boundaries after separate authorization

Future candidate paths: backend/app/llm/base.py, backend/app/llm/factory.py, backend/app/config.py, one protocol-specific adapter if justified, corresponding adapter tests, backend/README.md and evidence. Freeze exact paths before authorization. No unrelated controller/UI rewrite, universal framework, server installation or implicit runtime switch.

## Acceptance criteria

Actual target chat/stream/cutoff/context/error/cancellation compatibility is recorded on the discovered profile; no unsupported capability is advertised. The agent/extension remain provider-neutral and C07 wire contract stays unchanged. CAP-44 runtime switching remains conditional; implementing an approved target protocol is CAP-39/42, not blanket permission to adopt vLLM.

## Required tests and evidence

Deterministic adapter/FakeProvider error/compatibility tests plus actual RISE target integration with approved synthetic inputs. Preserve local Ollama development tests; record model/profile/transport/environment. Tool reliability and multi-user/full release evidence remain T14/T23/T24.

Keep Mock/FakeProvider, real local-model and actual RISE evidence distinct. No mock/local PASS establishes RISE support; no inference contact occurs in this documentation correction.

## Security considerations

Require T09/G-REMOTE, credential/Host/TLS/redirect/proxy controls and T10 readiness/admission. No cloud fallback, downloads, insecure certificate bypass or shared production changes.

## Completion definition

Scope and applicable acceptance are evidenced; regressions and confidentiality checks pass at the required tiers; human review and independent Claude code/security/architecture review address the exact final MR snapshot; findings and later changes have explicit dispositions; owner gives separate acceptance. Jira links the task/contract, GitLab MR/CI evidence and integration dependency SHAs. Changed shared inputs require affected re-review. Record UNVERIFIED/BLOCKED rather than conditional PASS. No next card is automatically authorized.

[Back to authoritative Master Plan](../../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) · [Draft team interface](../../contracts/RISE_TEAM_API_V1.md) · [Harness](../../../harness/README.md)
