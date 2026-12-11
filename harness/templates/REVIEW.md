# REVIEW — Independent Human Peer Review

**Template:** RISE-HARNESS-REVIEW-TEMPLATE-01 | **Revision:** 1.0 (2026-12-10) | **Status:** DRAFT FOR TEAM REVIEW

Complete against the actual candidate, not the implementer's summary alone. Use one logical REVIEW record in the existing GitLab MR or a linked Jira record. Follow Engineering Policy §§4–8, Development Workflow, Review Policy and Evidence Format §§2–8. The effective Harness remains in force until the replacement is accepted. Replace placeholders with actual facts or explicit pending, blocked or unverified status and reasons. This template does not authorize implementation, access, merge or release.

## 1. Task, reviewer and reviewed identity

| Field | Record |
|---|---|
| TASK / SNAPSHOT / executable card | [original authorized task, exact revisions, criteria and approved amendments; actual snapshot reference] |
| Human implementer / independent human reviewer | [different named people; actual review date/time if known] |
| Jira / GitLab MR / CI | [issue, MR, base/head Git object IDs, applicable pipeline/job and safe artifact references] |
| Actual reviewed candidate | [full observed Git HEAD, actual diff, relevant dirty/untracked inputs, build/package/runtime identity as applicable; distinguish from tested candidate] |
| Consumed contracts and dependencies | [accepted Master Plan, Cards, API, policy and other applicable revisions, dependency and model/prompt/profile identities] |
| Method and review boundary | [actual inspection/execution environment, authorization, read-only limits and isolated test/build effects; missing access] |
| Optional AI assistance | [actual role and evidence reference, D-24 authorization boundary, or not used; no AI approval] |

Independently identify the candidate and original criteria. HEAD alone does not identify a dirty build or installed extension. Inspect the actual authorized diff, source and tests; verify relevant non-secret artifact identities where applicable. A self-reported name, digest or CI link is not authenticated approval. Do not repair implementation during review or modify the candidate. Keep unrelated work and historical evidence intact.

## 2. Scope, criteria and evidence review

| Review area | Actual observation, evidence and disposition |
|---|---|
| Authorized scope / prerequisite decisions | [allowed paths, exclusions, start and additional acceptance dependencies, actual deviations and required decisions] |
| Correctness / regression | [original requirements, negative and boundary cases, changed assertions/fixtures/skips, frozen legacy/C07 compatibility] |
| Architecture / maintainability | [component boundaries, contract compatibility, shared-file integration, justified complexity] |
| Security / confidentiality | [applicable SI-01–SI-10, permissions, local path and model trust boundaries, safe logs, D-22/D-24] |
| Quality / diagnostics | [applicable QG-01–QG-08 and L-01–L-09, actual check coverage, pipeline/artifacts and evidence tier] |
| Documentation / integration | [implemented versus planned behavior, limitations, affected dependencies, rollback and MR state] |

Use the original card criteria and applicable gates, not this table as a replacement. For each required criterion and relevant check record or link the following (repeat rows as necessary):

| Criterion / applicability | Reviewed/tested identity and tier | Method / attribution | Actual procedure and expected behavior | Actual result and evidence | Disposition / gap |
|---|---|---|---|---|---|
| [original criterion; required or supplementary] | [exact candidate/runtime; mock, real local, actual RISE or N/A] | [AUTOMATED / HUMAN_OBSERVED / STATIC_INSPECTION / REPORTED / INFERENCE; actual actor/source] | [executed command and cwd or reproducible procedure, fixture, expected result] | [observed behavior, actual exit, counts, timing, warnings/errors/skips where applicable; safe evidence reference] | [PASS / FAIL / UNVERIFIED / BLOCKED / NOT APPLICABLE with reason] |

Distinguish checks independently executed or directly observed by the reviewer from inspected implementer/CI evidence and relayed claims. Preserve failed attempts and scope limitations. Use N/A with reason for unavailable counters; do not invent commands, exits or results. Record reused evidence with its original identity and why it still applies. Missing mandatory evidence blocks acceptance; a green pipeline or test count is not proof of missing coverage. Preserve deterministic mock, approved real local and actual RISE tiers; no lower-tier substitution for required target evidence. Apply Evidence Format §6 for specialized checks, including actual GUI variants G01–G11, cancellation boundaries, native approval/apply/undo and target isolation/capacity when applicable.

## 3. Findings and correction history

| Finding ID / original snapshot | Criterion / mandatory basis | Severity / location | Observation, consequence and evidence | Required correction / recommendation | Current disposition and reference |
|---|---|---|---|---|---|
| [stable ID, original candidate] | [criterion/risk; mandatory or optional with reason] | [Critical / High / Medium / Low / Observation; file:line or artifact] | [concrete finding and safe evidence] | [action or permitted disposition] | [OPEN / FIXED / NOT APPLICABLE / DEFERRED / ACCEPTED RISK / UNVERIFIED; actual reference] |

If no findings are identified, state actual reviewed scope and limits; never infer comprehensive safety. Preserve original findings and link new corrections. FIXED requires fix reference, exact new candidate and affected recheck evidence. NOT APPLICABLE requires an evidence-backed scope reason. DEFERRED or ACCEPTED RISK requires explicit permitted authority, rationale and scope (destination for deferral); never satisfies an unmet mandatory criterion or waives a non-waivable gate. Severity alone does not determine mandatory status. No silent waiver of Critical/High findings. Escalate unresolved disagreements or scope/risk changes to the applicable authority. The implementer corrects confirmed in-scope findings; the independent reviewer verifies the correction.

## 4. Final review and separate acceptance

| Field | Actual record |
|---|---|
| Final reviewed identity / re-review | [exact final candidate, changed MR/dependency/profile inputs, affected rechecks and review references; prior reviews preserved] |
| Required criteria / remaining dependencies and gates | [actual coverage, known failures, missing mandatory evidence, permitted risk dispositions, gate references] |
| Independent human review verdict | [PENDING until completed; then PASS / FAIL / BLOCKED with reason and reviewer reference] |
| Limitations and next required action | [specific evidence/access gaps or remediation; no automatic next task] |
| Integration decision | [actual non-author approval and qualifying CI/MR references, or PENDING; authorized pre-CI transition only where applicable] |
| Card acceptance | [separate team/applicable authority decision, exact accepted candidate, date/reference if known, or PENDING] |
| Release / deployment | [separate applicable gate/authority references, or PENDING / NOT APPLICABLE with reason; no permission inferred] |

PASS requires all applicable mandatory review criteria supported on the identified candidate at required evidence tiers and findings properly dispositioned. FAIL means a mandatory criterion failed; BLOCKED means required evidence, approval or prerequisites are unavailable. Record known failures alongside blockers. UNVERIFIED is a check status, never a passing review. No conditional PASS. Changed MR heads or relevant consumed inputs require affected checks and renewed independent review of the final identity. Review PASS, merge, card acceptance and release are distinct decisions. Preserve the exact T25/G01–G11 obligations and T27 release gates; early GUI results, mock/local model runs and AI reviews cannot replace the required evidence.

## 5. Confidentiality and integrity

Use approved storage and access under D-13/D-24, safe metadata and synthetic fixtures. Never read/copy/hash protected secrets for inventory, include raw credentials or secret-file content in review evidence, or disclose confidential source, prompts, attachments, transcripts or logs to an unapproved service. If safe mandatory evidence cannot be obtained, record BLOCKED. Link dated records and actual non-secret artifact identities without exposing developer home paths. Hashes identify bytes only, not reviewer identity, authority, correctness or complete coverage. Preserve historical MS-00/C07 decisions and `docs/VERIFICATION.md`. Do not submit this proposed Markdown template to the legacy checker as though it used the old schema. No product test, review verdict or acceptance is established by the blank template.
