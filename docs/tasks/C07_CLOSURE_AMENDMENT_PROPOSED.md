# C07 criteria revision — owner-approved G01–G11 transfer

**Status: APPROVED by the owner as an ENGINEERING_POLICY.md §4.1 criteria revision.** Revision ID: `C07-REV-GUI-01`. Authority: the current “OWNER GO — Final Documentation Corrections and MS-01 Closure” instruction. The `_PROPOSED` filename is retained to avoid breaking references; it no longer describes the current approval status. The complete original proposal is preserved verbatim below.

**Current closure disposition:** C07/MS-01 is CLOSED — Owner-approved, 2026-11-27, following owner-reported final independent Claude PASS. See [verification §11](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27). The evidence/disposition column and pre-correction assessment below record the earlier approval-stage state; §11 supersedes them without changing R1–R7 or the approved G01–G11 transfer. The complete historical proposal remains unchanged.

## Approved operative decision

G01–G11 are transferred from the applicable MS-01 manual acceptance requirements to **mandatory MS-11/V1 release verification**, before V1 closure, any pilot or organizational deployment. They remain **UNVERIFIED until executed with recorded results**. V1 cannot close without those results. This is a criteria-timing revision, not a waiver of security, automated tests, final independent review or any other mandatory condition. No MS-02 work or new milestone is authorized.

Original frozen contract, historical acceptance criteria and past BLOCKED/UNVERIFIED results are not edited or relabelled PASS. The applicable successor criteria are R1–R7 below, together with all unchanged scope/security/DoD conditions. Owner acceptance of implementation on 2026-11-27 is separate from a determination of policy-compliant closure.

## Revised applicable MS-01 criteria and evidence

| ID | Applicable requirement after the approved revision | Existing support / remaining disposition |
|---|---|---|
| R1 | Frozen version-1 bounded event contract predates implementation and is committed; preserve legacy chat, input schema, context/window protections and architecture. | Contract `4db3982`, implementation `faa848b`, original contract SHA256 `81e81e3afba972aed0e0b0257b53f006ef0a871ccf217e88cb7a3b9331ab329e`; source/test and scoped review evidence retained. No historical criterion rewritten. |
| R2 | Streaming and cutoff semantics, exactly one terminal outcome, lifecycle/Stop/stale suppression and cleanup remain required at the automated/protocol/compiled-client boundaries. | Recorded synthetic and real compiled-client/provider results remain applicable within their stated boundaries. Only the outstanding manual GUI observations in G01–G11 move to MS-11. |
| R3 | All original mandatory automated regression, confidentiality and defined non-GUI fault cases remain required; no automated test gap is waived. | Historical final full-suite results: Python 156 passed (one existing warning), TypeScript 137 passed, typecheck exit 0. Claude's reported Low automated-test gap still needs its exact scenario/criterion/disposition to determine whether mandatory coverage remains incomplete. Passing suite counts alone do not establish absent-case coverage. |
| R4 | Actual upstream cancellation must be recorded with method/timing and YES/NO/UNVERIFIED under the original acceptance rule. | Recorded isolated B1 inference-task cancellation/release is YES in that Ollama 0.40.4 sample, with approximately ≤102 ms/≤207 ms log bounds. Exact GPU kernel-end timing, shared-instance behavior and universal cancellation guarantees remain UNVERIFIED, not inferred. |
| R5 | Complete final independent C07 code/security/architecture review remains mandatory, with findings handled under existing owner-authorized correction rules. | The owner reports Claude completed the review: no Critical/High/Medium code findings, one Low automated-test gap, original verdict BLOCKED before this revision. That historical verdict is preserved. No post-revision PASS or gap disposition is invented. |
| R6 | Record actual files, commands, test results, evidence provenance, limits, committed contract and owner decision under DoD-Common; preserve MS-00 and all safety gates. | Existing C07 evidence/snapshot, verification §§6–9 and this revision provide separate historical/current records. No application tests or GUI checks are executed by this documentation task. |
| R7 | G01–G11 are required at MS-11/V1, not applicable as outstanding MS-01 manual closure requirements after this revision. | All eleven remain UNVERIFIED. Their exact original descriptions and provenance below are retained; the current Master Plan V1 verification table and MS-11 acceptance explicitly require every ID. CAP-12 outstanding accessibility verification is MS-11/G10 only. |

**Pre-correction closure assessment (historical; superseded by verification §11):** owner acceptance is recorded and the criteria revision is approved. Policy-compliant closure is not recorded while the Low automated-test gap's exact scope/disposition is unavailable and the unchanged R3/R5 requirements cannot be reconciled conclusively. The final independent read-only verification must assess the original review evidence against R1–R7; severity alone is not a waiver of a mandatory test. No new testing is requested by this record, and no original review verdict is retroactively changed.

## Historical proposal — retained verbatim, superseded only as to approval and check timing

# Proposed MS-01 closure amendment — outstanding manual GUI evidence

**Status: PROPOSED — NOT APPROVED. No change to the current closure requirements.**

Owner authority: “OWNER GO — Final Documentation Consolidation and MS-01 Closure Preparation” authorizes preparation only. The owner accepted MS-01 on 2026-11-27 and does not request repetition of completed testing or further manual GUI testing now. This proposal neither asserts policy-compliant closure nor authorizes another milestone, pilot, distribution, organizational deployment or publication.

## Original requirements and evidence

The [frozen C07 contract](C07_TASK_CONTRACT.md) (SHA256 `81e81e3afba972aed0e0b0257b53f006ef0a871ccf217e88cb7a3b9331ab329e`) is unchanged. Original [Master Plan MS-01 acceptance/DoD](../development-plan/00_MASTER_PLAN.md#ms-01--streaming-and-cancellation), CAP-10/CAP-12 and applicable quality/security gates remain the historical requirements. This document proposes a separately approved scheduling amendment, not a rewrite of them.

The [GUI-01…GUI-09 checklist and B3 observations](C07_EVIDENCE.md#b3--owner-reported-manual-gui-observations) supply the coverage boundary. OWNER_REPORTED observations, automated results, isolated B1/B2 results and provider → SSE → compiled-client cutoff results retain their original classifications. No whole GUI case is upgraded to PASS from those partial results. Existing applicable completed evidence should be reused; rerun only affected checks if relevant inputs changed, evidence cannot identify the tested runtime, or a concrete defect invalidates applicability.

## Exact proposed owner decision

> Only after I explicitly approve this amendment, transfer the outstanding manual GUI subchecks G01–G11 listed below from the MS-01 closure-evidence gate to the mandatory V1 release verification gate (MS-11). They must be completed with recorded evidence before V1 closure, any pilot, or organizational deployment, whichever would occur first. Retain them as UNVERIFIED until executed; inability to execute a required check is BLOCKED, never PASS. Preserve all original historical criteria and completed evidence. This amendment does not waive any security protection, other mandatory verification, or the complete final independent C07 code/security/architecture review. Approval of this amendment alone does not close MS-01 or authorize another milestone.

## Exhaustive pending manual GUI subchecks in the inspected records

| ID / original reference | Missing evidence proposed for transfer; preserve existing coverage |
|---|---|
| G01 / GUI-01, MS-01 manual streaming | In an identified current C07 Extension Development Host, verify the unreported final Completed/Send-enabled/Stop-hidden controls; record send-to-first-visible-text and total times. Visible incremental streaming is already OWNER_REPORTED and remains so. |
| G02 / GUI-02 | Establish separate coverage of selected-text and whole-file editor context and the incremental reply for each, plus incremental attachment behavior. Reported `sample.py` context/attachment correctness remains OWNER_REPORTED; the record does not identify selection versus whole-file coverage. Reuse qualifying existing evidence if that distinction can be established. |
| G03 / GUI-03 | Repeated Stop if available, harmless inactive Stop, no late text after cancellation, and numerical click-to-visible-Stopped timing. Existing reported Stopped text and control recovery remain OWNER_REPORTED; they do not prove GPU termination. |
| G04 / GUI-04 | Actual double Send via button/shortcut with one request/reply and no overlap or mixed output. The existing report verifies only the disabled/restored Send button state. |
| G05 / GUI-05 | After hide/show during generation, complete ordered/no-duplicate output and final status/control recovery. Existing retention and continued-generation observations remain OWNER_REPORTED. |
| G06 / GUI-06 and MS-01 fault matrix | Actual C07 GUI handling of midstream isolated Ollama interruption, midstream isolated backend interruption, in-band error, malformed/interrupted stream and inactivity timeout: exactly one Failed outcome, labelled partial text, Failed not replaced by Request not accepted, Send restored and a successful valid follow-up per case; record actual timeout elapsed. Existing connection-failure/recovery and isolated compiled-client B2 results do not establish this full GUI matrix. Do not disrupt shared services. |
| G07 / GUI-07 | Local context refusal with no valid active editor, stable Failed outcome, no stuck busy state and valid retry/recovery. No qualifying owner observation is recorded. |
| G08 / GUI-08 | Actual identified C07 GUI normal completion versus real provider `length` cutoff: correct text/marker distinction, Completed status, Send enabled and Stop hidden. Existing provider/SSE/compiled-client cutoff evidence is not GUI-display evidence. |
| G09 / GUI-09 | Missing close/replace/reopen variants, stale old-request suppression and idle/new-view Send state. Preserve the existing OWNER_REPORTED reload observation; its missing runtime/build identity and unreported variant coverage remain explicit. |
| G10 / CAP-12 MS-01 basics | The basic keyboard operation, visible focus, theme and narrow-view manual checks mapped to MS-01 basics by the original capability inventory lack executed GUI evidence. These basic checks join the already required broader MS-11 accessibility checks; no requirement is removed by treating an inventory entry as implemented. |
| G11 / MS-01 manual TTFT comparison | Supply the original requested first-visible-token comparison with/without precheck using separately authorized isolated synthetic diagnostics, identifying the measurement boundary and configuration. Existing provider-level samples are not GUI timings. Do not remove or bypass production context/window/overflow protections; if a safe comparable measurement cannot be produced, mark it BLOCKED for a subsequent explicit owner decision, not PASS. |

All future GUI evidence must identify observer/date, extension source or package/build, backend/model/version, request/case correlation, synthetic input, actual outcomes and requested numerical timings. Missing runtime identity in earlier observations stays UNVERIFIED unless existing artifacts establish it; do not fabricate attribution or repeat already completed tests merely because this proposal exists.

## Reason, residual risks and non-transferable obligations

Reason: avoid repeating bounded completed evidence or requiring another manual GUI session now, while retaining the missing checks as a blocking release/pilot gate. Until they execute, GUI wiring, duplicate/late-event handling, cutoff display, refusal/recovery, accessibility and visible timing may contain defects not demonstrated by parser/helper/fake-DOM tests.

This proposal does **not** transfer or waive automated regression/security tests, protocol limits, loopback/redirect/proxy rules, file-read restrictions, confidentiality, context preflight, explicit write approvals or any other security gate. B1's isolated inference-task cancellation and B2's compiled-client/helper interruption/recovery remain bounded evidence. Exact GPU kernel-end timing, shared-instance termination, cold latency and other non-GUI limits are not silently transferred, accepted as risks, or marked PASS here.

The **complete final independent Claude C07 code, security and architecture review remains mandatory before any policy-compliant MS-01 closure decision**, together with disposition of confirmed findings under the existing owner-authorized correction workflow. A reviewer must distinguish original requirements, this unapproved proposal, historical evidence and the owner acceptance decision. MS-01 closure remains unresolved until the owner explicitly decides this amendment, final review is recorded, and all other applicable mandatory conditions are addressed. MS-02 and later milestones still require separate owner authorization.
