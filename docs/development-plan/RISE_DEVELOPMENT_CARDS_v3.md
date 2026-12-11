# RISE Local AI Coding Assistant — Development Cards

**Document ID:** RISE-DEVELOPMENT-CARDS-01  
**Revision:** v3 — 2026-12-10 — reference/reconciliation metadata only; executable card content unchanged from v2  
**Language:** English  
**Authoritative planning input:** [RISE_MASTER_PLAN_v4.md](RISE_MASTER_PLAN_v4.md) (RISE-MASTER-00, dated 2026-12-10; 741 lines)\
**Drafting input SHA-256:** `d3aa098e79cd9ce23eb6178e9b6681e1218bca87cfea99096882247892d25745`\
**Previous card revision SHA-256:** `5692d0998a579bdca2fce4c30272b9d4b6306970cb8f866a079df562365d60b6`  
**Status:** Prior 37-card redesign and the targeted authentication/clock-skew direction were accepted by the team as reported on 2026-12-10. This revised copy records that agreement; exact revised-document consistency review and repository reconciliation remain pending. All cards are PLANNED. This document does not authorize implementation, remote access, data disclosure, write activation, repository migration, pilot or deployment.

## 1. Purpose and reading guide

This single review document contains 35 first-release executable cards and two separately gated subsequent cards, with seven aggregate parent identifiers retained for traceability. It derives scope from the latest unified Master Plan, not a previous MVP or a replacement architecture. The accepted Master Plan remains the product authority; this document records the team-accepted card-level decomposition and dependency graph, with detailed acceptance criteria pending exact baseline review. When a conflict is found, stop affected work and reconcile with the team rather than silently overriding the plan. Card acceptance means the specified evidence has been produced and reviewed; none of the acceptance checkboxes below is checked or claimed executed.

The existing Python/FastAPI backend, TypeScript VS Code extension, frozen legacy `/v1/chat` and C07 `/v1/chat/stream` contracts, current context safeguards and provider-neutral architecture are the starting point. The extension host owns the workspace, sessions, bounded Agent loop and native edit approval; backend owns authentication, project policy, bounded resources, versioned prompt, safe diagnostics and neutral inference; only approved local/on-prem model endpoints are permitted. Restricted Local is explicit synthetic read-only loopback, not fallback for failed authentication. Authenticated Local is real credentials on loopback; Approved Remote requires independent approval for each hop. Auto Mode and Web Search are subsequent work only.

### 1.1 Team-accepted decomposition (reconciled in Master Plan v4; exact baseline review pending)

- Preserve all T01–T28 identifiers and T11a/T11b; split six additional large parents: T03 (backend/client diagnostics), T07 (backend/client auth), T08 (restricted/authenticated policy), T12 (restricted/authenticated history), T14 (protocol/execution), T15 (backend/client tool interface). T08/T12 already have these phases in §9. Parent acceptance means all children **and the original integration criteria** are accepted, not an extra work card or approval layer.
- Reconciled permanent later identifiers T29 Auto Mode / T30 Web Search and CAP-64/CAP-65. Existing 63 capabilities are not renumbered. D-01–D-24 identifiers remain unchanged; D-03 records the agreed opaque-registry/local-CLI direction, with remaining implementation decisions assigned to T07a and clock-skew settings to T01. CAP-63 membership/role/consent decisions are explicitly tracked. Deferred/conditional capabilities are not silently promoted.
- Start vs additional acceptance dependencies distinguish independent fixture/interface work from integration. The accepted parent-level prerequisites are preserved. Added internal integration links: T03b requires T03a and T05 routing at acceptance; T07a requires T03a diagnostics at acceptance; T07b requires T07a and T03a/b at acceptance; T15b requires T15a at acceptance. T14b follows T14a, T08b follows T08a plus both T07 children, T12b follows T12a plus T08b. T30 uses T09 as the applicable transport dependency. These details are reconciled in Master Plan v4, not changes to product scope; exact baseline review remains pending.
- Exact path allowlists are not asserted: no fresh repository inventory, no current HEAD or test results verified in this authoring step. Each card specifies a bounded **path envelope**; before starting, inspect the actual tracked paths, record exact allowed files/directories and shared-file coordination on the reviewed card, and obtain required authorization. No broad wildcard grants or silent scope growth. Existing effective Harness restrictions remain until replacement accepted.
- T01 defines shared contract acceptance and initial experimental profiles; T14a/b define and measure evaluated profiles. D-11 GO precedes dependent model-enabled integration; model-independent fixture work can be scoped and approved before activation. Actual RISE tests remain separate and cannot be replaced by local or fake evidence. T25 must use the exact approved GUI criteria, not invented definitions from the summary; these need repository verification.

## 2. Common execution and evidence rules (apply to every card)

1. **Start:** team chooses implementer and separate human peer reviewer; no permanent assignments or self-approval. Record start SHA, exact permitted paths, consumed contract revision, accepted prerequisite evidence, relevant decision/gate status, scope and test plan. Readiness is not authorization. D-22 written bounded team approval precedes affected auth/policy implementation. D-24 permission precedes affected external AI disclosure; independent AI review can supplement, not replace, human review. Keep present controls until reconciled Harness is accepted.
2. **Bounded changes:** one reviewed branch/card scope; use Jira for assignment/status/dependencies, repository cards for technical scope, GitLab MR/CI for integration evidence. No duplicate workflow or custom synchronization. Shared `main.py`, `schemas.py`, `extension.ts`, `webview.ts` and provider interfaces require base SHA, merge order, contract revision and temporary rotating integrator as needed. T05 typed routing merges before conflicting T03/T04/T10 extension changes. Recheck affected work after shared changes. No change of scope without reviewed decision.
3. **Security:** apply every relevant SI-01–SI-10 plus project isolation, QG-01–08, applicable CAP acceptance/security criteria and logging/GUI/gates in appendices. No product shell/terminal/subprocess, no unauthorized writes, no external inference. Native manual edit only after G-WRITE and within exact existing-file scope. No cloud telemetry; no backend reading developer paths. Model/prompt/tool/webview text is untrusted. Server policy never substitutes native approval or local file protections. No credential anywhere in logs; default metadata only, persistence/content off until D-13 decision and approvals.
4. **Test tiers:** deterministic mocks/FakeProvider for schemas, limits, negative/fault/lifecycle/security checks; approved installed real local model for local integration/capability/cutoff/cancel; actual approved RISE target for required compatibility, isolation, performance and release evidence. No silent download, model/endpoint fallback or treating mock close as verified generation stop. Record scoped GO/LIMITED GO/NO-GO and exact evidence tier. Actual-target tool NO-GO blocks T23 and unchanged first release; select approved capable target, perform bounded remediation/retest, or explicitly amend scope. Do not silently remove Agent.
5. **Commands and records:** where applicable run backend `.venv/bin/python -m pytest -q` from `backend/`; extension `npm run typecheck` and `npm test` from `vscode-extension/`; Harness `python3 -B -m unittest discover -s harness/tests -v` from repository root; current Harness checksum verification from `harness/`. Verify actual scripts/manifest/lockfile at snapshot; root npm scaffold is not extension suite. Use approved CI equivalents. Record SHA, cwd/command, runtime/OS/profile/build, actual exit code, pass/fail/skip counts/reasons, warnings and raw safe evidence. Do not promise specific baseline counts (156 Python/139 TS are reported historical evidence). Use synthetic fixtures; no real secrets/confidential code. Required absent/unrun evidence is UNVERIFIED and blocks affected acceptance. Never infer test success from model output.
6. **Definition of Done (common):** card-specific checklist satisfied; applicable CAP/security/decision/gate criteria met; required regression and negative checks actually executed at right tier; safe evidence captured; exact diff within approved scope, compatible frozen API; docs reflect actual behavior and limitations; accepted dependencies, reviewed MR head and non-author human approval with mandatory CI before merge (subject to approved configuration). Before functioning CI, record manual evidence as Master Plan §10 specifies. No unresolved Critical/High finding silently waived; any permitted residual risk acceptance explicit and within authority. No implementation permission from this draft or a green pipeline. Jira status is not a gate waiver.

## 3. Card index and dependency matrix

`Start` means accepted prerequisite work for the card's planned implementation (subject to applicable approvals); `Additional acceptance` means required integrated evidence before closing. Contract-only/deterministic preparation may precede model-enabled work when separately scoped under §11. Readiness does not override gates. IDs with suffixes are independent executable children. All seven retained parents are aggregate-only. No effort/duration estimates are asserted.

| ID | Card | Release | Start dependencies | Additional acceptance dependencies |
|---|---|---|---|---|
| T01 | Shared Contracts and Decision Readiness | First | None | None |
| T02 | GitLab CI and Reviewed Merge-Request Gates | First | T01 | None |
| T03a | Backend and Provider Diagnostics | First | T01 | None |
| T03b | Extension and HTTP Client Diagnostics | First | T01 | T03a, T05 |
| T04 | Workspace Context and Protected Reads | First | T01 | None |
| T05 | Host-owned Sessions and New Chat | First | T01 | None |
| T06 | Provider Abstraction and Complete Ollama Overflow Regression | First | T01 | None |
| T07a | Backend Individual Authentication | First | T01 | T03a |
| T07b | Extension Credential Handling and Authenticated Client | First | T01 | T07a, T03a, T03b |
| T08a | Restricted Local Project Policy | First | T01, T03a, T03b, T10 | None |
| T08b | Authenticated Project Membership and Operation Policy | First | T08a, T07a, T07b | None |
| T09 | Secure Client and Gated Remote Transport | First | T03a, T03b, T04, T06, T07a, T07b, T08a, T08b | None |
| T10 | Readiness and Bounded Admission | First | T03a, T03b, T06 | None |
| T11a | RISE Target Discovery | First | T01 | None |
| T11b | RISE Provider Adapter Integration | First | T06, T09, T10, T11a | None |
| T12a | Conversation History and Context Budget (Restricted Local) | First | T04, T05, T06, T08a | None |
| T12b | Authenticated Conversation and Isolation | First | T12a, T08b | None |
| T13 | Protected Agent Tool Registry and File Listing/Reading | First | T04, T08a | None |
| T14a | Evaluation Suite and Scoring Protocol | First | T06 | None |
| T14b | Model Evaluation and Measured Agent Limits | First | T06, T14a | None |
| T15a | Backend Structured Tool Interface and Versioned Prompt | First | T03a, T03b, T06, T08a, T12a, T13, T14b | None |
| T15b | Agent Client Communication and Structured Observations | First | T03a, T03b, T06, T08a, T12a, T13, T14b | T15a |
| T16 | Configurable Bounded Agent Lifecycle Kernel | First | T01, T05, T13 | None |
| T17 | Read-only Agent Integration and Evidence-Based Outcomes | First | T10, T12a, T15a, T15b, T16, T28 | None |
| T18 | Agent Activity, Permission and Outcome UI | First | T05, T16 | None |
| T28 | Bounded Content Search Through Protected Reads | First | T04, T08a, T13 | None |
| T19 | Single-File Edit Proposal and Patch Validation | First | T03a, T03b, T04, T05, T08a, T08b, T14b | None |
| T20 | Native Diff Preview Without Writes | First | T19 | None |
| T21 | Write-Path Security and Permission Gate | First | T08a, T08b, T20 | None |
| T22 | Explicit Native Apply, Reject and Verified Undo | First | T21 | None |
| T23 | Actual RISE Tool Compatibility, Isolation and Capacity | First | T08a, T08b, T10, T11b, T12a, T12b, T17, T18 | None |
| T24 | Integrated Security and Feature Regression | First | T02, T12a, T12b, T18, T22, T23, T28 | None |
| T25 | Outstanding C07 G01–G11 Manual GUI Verification | First | T01 | T05, T18, T22 |
| T26 | GX10 Operations, Deployment and Rollback Evidence | First | T09, T11b, T23 | None |
| T27 | First RISE Release and Pilot Acceptance | First | T02, T24, T25, T26 | None |
| T29 | Auto Mode — Later, Separately Gated | Later | T08a, T08b, T21, T22 | None |
| T30 | Web Search — Later, Opt-in Public Documentation | Later | T08a, T08b, T03a, T03b, T09 | None |

### 3.1 Aggregate parent records (non-executable)

| Parent | Children | Closure condition |
|---|---|---|
| T03 | T03a, T03b | Both accepted plus all original parent integration/acceptance criteria in Master Plan §9; no independent implementation. |
| T07 | T07a, T07b | Both accepted plus all original parent integration/acceptance criteria in Master Plan §9; no independent implementation. |
| T08 | T08a, T08b | Both accepted plus all original parent integration/acceptance criteria in Master Plan §9; no independent implementation. |
| T11 | T11a, T11b | Both accepted plus all original parent integration/acceptance criteria in Master Plan §9; no independent implementation. |
| T12 | T12a, T12b | Both accepted plus all original parent integration/acceptance criteria in Master Plan §9; no independent implementation. |
| T14 | T14a, T14b | Both accepted plus all original parent integration/acceptance criteria in Master Plan §9; no independent implementation. |
| T15 | T15a, T15b | Both accepted plus all original parent integration/acceptance criteria in Master Plan §9; no independent implementation. |

### 3.2 Sequencing and integration notes

- After accepted T01 and relevant gates: T02, T03a/b, T04, T05, T06, T07a/b, T11a and early T25 may be started in their bounded scopes. T03 and T07 share contract before parallel development, not independent wire formats. T03/T07 acceptance is integrated; backend work may proceed while T05 routing is coordinated. T02 requires approved runner/migration decisions; T11a approved discovery access. T25 early evidence is not final acceptance.
- Readiness (T10) follows T03/T06; evaluation (T14a/b) follows T06. Restricted policy T08a then enables T12a/T13 and the local Agent path T16/T15a/b/T28/T17/T18. This path does not require T07 or RISE remote integration; approved model profile and G-AGENT still govern activation.
- Authenticated policy T08b requires both T07 children and T08a. Full T08 then supports T09, T12b, T19. T11b requires T09 and T11a; actual RISE T15/T17 integration requires full T12, T11b, full applicable policy and remote gates, verified by T23. Local failure is not proof of target failure.
- Manual edit T19 → T20 → T21 → written G-WRITE → T22. T21 refusing stub is not Apply authorization. Full T08 and explicit authenticated `edit.propose` permission required for T19.
- T23 actual target and multi-user evidence feeds T24/T26. T25 may gather baseline early but final G01–G11 evidence on qualifying build after T05/T18/T22 and affected UI changes. Repeat affected scenarios at the release snapshot. T27 requires T02/T24/T25/T26 and all applicable gates. T29/T30 remain separate and neither is in the first-release dependency closure.

## 4. Executable Development Cards

Each card has a scoped objective, known starting state, dependency/decision/requirement traceability, bounded path envelope, implementation scope, exclusions, observable acceptance checklist, tests and deliverables. The common Definition of Done and all applicable exact criteria in the appendices are incorporated by reference. Cross-cutting mappings do not assign exclusive responsibility or imply every check is runnable in every card. Where an acceptance criterion requires a later evidence tier, record the earlier evidence honestly and close only at the appropriate integration/release boundary; mandatory evidence for the card itself cannot be deferred by assertion.

### T01 — Shared Contracts and Decision Readiness

**Status:** PLANNED | **Release:** First release | **Track:** Foundation  
**Master Plan references:** §4.1–4.3, §6, §9–12, §15  
**Objective:** Shared Contracts and Decision Readiness. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** None  
**Additional acceptance dependencies:** None  
**Decision references:** D-03, D-11, D-19, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-37, CAP-47, CAP-53, CAP-55  
**Direct security/diagnostic/GUI/gate references:** None. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Legacy chat contracts are implemented; the team agreed the D-03 direction and configurable clock skew. Exact shared-contract revision, frozen compatibility evidence and revised authorization workflow still require reconciliation and acceptance.

**Authorization and decision boundary:** Planning-only until separately accepted; D-24 before any affected disclosure; D-19 contribution terms. Open downstream decisions do not block T01 closure.

**Permitted path envelope (proposed; exact allowlist required at start):** Contract and planning documents; synthetic contract fixtures/schema checks only; exact paths to be approved.

**Implementation scope and requirements**

- Inventory frozen legacy and C07 boundaries and existing contract files at a pinned snapshot; define versioned team envelope and discriminated request/event subsets without changing frozen routes.
- Prepare the sole shared Logging/Authentication interface: server-derived identities, request correlation, credential lifecycle, safe events, error/terminal outcomes and negative examples; agree with team before T03/T07. Record the agreed opaque-token registry with SHA-256 verifiers and authorized local server-side operator CLI (issue/rotate/revoke; no admin HTTP route or default administrator key). Record the remaining D-03 decisions as T07a work, to be resolved before implementing affected behavior.
- Define session/run/turn/call/sequence ownership, replay and identity/project binding, backend-owned prompt version, provider capabilities and error mapping; define bounded configurable Agent/observation limit schema, hard ceilings and accounting across host/backend. Define and obtain team agreement on finite configurable clock-skew tolerance and related replay-window settings; define a distinct safe clock-skew error and preserve replay protection. Exact settings are decided in T01, not fixed here.
- Record initial installed local-model profile, T14 experimental settings and decision readiness; keep former 5/4/2 and observation 4 records/96 KiB/300s provisional. Define threat model assets, boundaries, risks and authorities; record reuse contribution terms and D-24 disclosure constraints.

**Out of scope:** Product route implementation, final numerical D-11 thresholds, all downstream organizational decisions, GitLab migration or runtime changes.

**Acceptance criteria (not executed)**

- [ ] Team accepts the minimum shared contract revision before T03/T07; compatibility table includes frozen payloads, errors and SSE events; schemas and examples have positive/negative validation.
- [ ] One authoritative contract, one prompt boundary and one limits table; finite limits reject invalid/unbounded values and specify purge/expiry. Clock-skew settings, safe error semantics and replay-window/accounting rules are agreed in the shared contract; positive and negative fixtures cover permitted/excessive skew, replay and unsafe configurations.
- [ ] Decision register explicitly distinguishes pending/approved/deferred; agreed D-03 direction and remaining T07a decisions recorded without assigning unapproved values; no inferred remote/write/disclosure permission; threat model reviewed by applicable authority; reproducible local profile defined without downloads.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Contract fixture validation; frozen API comparison; invalid identifiers/limits/roles, configurable clock-skew boundaries, distinct safe clock error and replay-window fixtures, and cross-project replay examples; review all 24 decisions and applicable security invariants.

**Deliverables:** Accepted shared contract baseline/revision; threat model; decision readiness record; local reference profile; schema fixtures.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T02 — GitLab CI and Reviewed Merge-Request Gates

**Status:** PLANNED | **Release:** First release | **Track:** Foundation  
**Master Plan references:** §9–10, §11, §12 D-18/D-19, §14–15  
**Objective:** GitLab CI and Reviewed Merge-Request Gates. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T01  
**Additional acceptance dependencies:** None  
**Decision references:** D-18, D-19, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-55, CAP-56  
**Direct security/diagnostic/GUI/gate references:** None. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** GitHub origin reported; GitLab CI not established. Existing Python/TS/Harness checks reported, not rerun.

**Authorization and decision boundary:** D-18 runner/migration/artifact approval; D-19 MIT planned; exact Harness enforcement follows accepted reconciliation; no external disclosure without D-24.

**Permitted path envelope (proposed; exact allowlist required at start):** Repository metadata, approved GitLab CI config, dependency manifests only if separately justified, test/evidence integration and onboarding docs.

**Implementation scope and requirements**

- Prepare MIT LICENSE and text normalization policy before GitLab move; preserve binary/line-sensitive fixtures; review normalization separately and verify meaningful content unchanged.
- Configure approved GitLab runner and protected branch/MR policy, lockfile-based Python/TypeScript builds, same approved Harness checks, traceable safe test evidence and dependency/provenance/licence/vulnerability audit.
- Record source snapshot, runner/artifact placement, credential protections and short reproducible onboarding; exclude generated/local dependencies; no GitHub automation.

**Out of scope:** Unapproved runner/network disclosure, migration without permission, new infrastructure, routine custom Jira synchronization, functional product changes.

**Acceptance criteria (not executed)**

- [ ] Mandatory checks run for reviewed head; a deliberately failing test prevents integration; required non-author review and protected branch settings demonstrated.
- [ ] Artifacts tied to SHA and commands; secret sentinel absent; dependency checks and any exceptions documented; reproducible clean checkout uses actual app lockfiles.
- [ ] MIT licence and LF normalization verified separately; no loss of relevant fixtures; no production promotion.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Clean-checkout CI dry run; passing and intentionally failing pipeline; artifact and secret scans; compare normalized content; verify MR protection and runner access.

**Deliverables:** Approved CI/MR evidence, repository preparation diff, safe artifact manifest, audit report and onboarding update.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T03a — Backend and Provider Diagnostics

**Status:** PLANNED | **Release:** First release | **Track:** Security  
**Master Plan references:** §4.3, §8.3, §10, §11  
**Objective:** Backend and Provider Diagnostics. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T01  
**Additional acceptance dependencies:** None  
**Decision references:** D-13, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-01, CAP-02, CAP-03, CAP-06, CAP-51, CAP-55, CAP-57, CAP-61  
**Direct security/diagnostic/GUI/gate references:** SI-07, L-01, L-02, L-03, L-04, L-06, L-07, L-08, L-09, G11. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Limited backend request IDs/error logging; Sahar prototype JSONL success-path logging is reuse evidence only.

**Authorization and decision boundary:** Accepted T01 shared Logging/Auth contract; D-13 before persistence or content, Khaled confirms content mandate/access under policy; D-19 reuse terms.

**Permitted path envelope (proposed; exact allowlist required at start):** Backend diagnostic modules, bounded hooks in API/provider/lifecycle files, backend tests; coordinate main.py, schemas.py and provider interface.

**Implementation scope and requirements**

- Adapt relevant prototype logging, not application replacement; implement shared versioned allowlisted event schema and server-generated request ID propagated to adapter.
- Cover request stages, success/fail/timeout/cancel, startup/shutdown/config and safe errors; use monotonic component durations, explicit measured/estimated/unavailable counters and distinguish upstream close/abort attempt from observed termination.
- Provide metadata default, synthetic versus authenticated server-derived identity and prompt version hooks; JSONL storage design bounded by size/rotation/retention/access/deletion/drop counters; persistence and content remain disabled until D-13 decisions. Diagnostic failure cannot change request or authorization outcome.

**Out of scope:** Client UI changes (T03b), token lifecycle (T07a), raw exception/address/prompt/path logging, automatic upload or metrics stack.

**Acceptance criteria (not executed)**

- [ ] L-01–04 and L-06–09 backend/adapter events satisfy exact criteria; distinct stage/error for injected failures and delays; terminal outcomes not duplicated.
- [ ] Backend chooses ID; ignores forged client ID; two concurrent requests stay distinct; actual metrics labelled correctly; legacy/C07 contracts unchanged.
- [ ] Required safe event fields present; all synthetic content/credential sentinels absent in every applicable sink and failure path; persistence off by default; no credential in any mode.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Injected faults at API/provider/inference boundaries, timeouts, cancel/disconnect, malformed streams, startup/log failure, cap exhaustion, concurrency, frozen API regression and sentinel scans.

**Deliverables:** Schema-compatible diagnostic implementation, event/error mapping, test evidence, safe sample events and integration hooks.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T03b — Extension and HTTP Client Diagnostics

**Status:** PLANNED | **Release:** First release | **Track:** Security  
**Master Plan references:** §4.3, §8.3, §9.2, §10  
**Objective:** Extension and HTTP Client Diagnostics. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T01  
**Additional acceptance dependencies:** T03a, T05  
**Decision references:** D-13, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-02, CAP-03, CAP-06, CAP-11, CAP-51, CAP-55, CAP-57, CAP-61  
**Direct security/diagnostic/GUI/gate references:** SI-07, SI-10, L-01, L-02, L-03, L-04, L-06, L-07, L-08, L-09, G06, G11. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Existing extension error/lifecycle handling; no comprehensive cross-component diagnostics.

**Authorization and decision boundary:** Accepted shared contract before start; integrate after T03a and T05 routing extraction where conflicting; D-13 before persistent/content logging.

**Permitted path envelope (proposed; exact allowlist required at start):** Extension host/client diagnostics and tests; bounded hooks in extension.ts/webview.ts only after routing merge coordination.

**Implementation scope and requirements**

- Implement same versioned event schema for extension host/HTTP client, local attempt ID and binding to returned server ID; no server-ID claim before response.
- Capture stage, local durations, first-visible-token boundary, stop/close/error/recovery, safe model/version and connection status. Correlate with T03a without raw data or credentials.
- Respect T05 typed message routing merge order; metadata-only default; validate bounded logger and failure behavior; no webview secrets or direct trust of model/client identity.

**Out of scope:** Backend logger implementation, auth UI ownership, new telemetry infrastructure, changing C07/legacy contracts.

**Acceptance criteria (not executed)**

- [ ] L-01–04 and L-06–09 extension/HTTP evidence; failure before response uses local ID only; late/mismatched events never cross-correlate.
- [ ] Injected failures and delays correctly localized; TTFT boundary explicit; one terminal UI state; no stuck busy; no inference-stop claim from connection close.
- [ ] All default content and fake credential sentinels absent from sinks; logger failure does not alter UI/request outcomes.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Split SSE/Unicode, malformed/error/timeout, repeated Stop, late responses, backend unavailable, two requests, logger failure, sentinel scans and frozen client compatibility.

**Deliverables:** Extension diagnostic hooks, safe correlated sample and test report; T03 aggregate integration evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T04 — Workspace Context and Protected Reads

**Status:** PLANNED | **Release:** First release | **Track:** Workspace  
**Master Plan references:** §2, §3.1, §6 CAP-15–22, §7.1–7.2, §11.3  
**Objective:** Workspace Context and Protected Reads. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T01  
**Additional acceptance dependencies:** None  
**Decision references:** D-05, D-06, D-07, D-12, D-17, D-23, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-11, CAP-15, CAP-16, CAP-17, CAP-19, CAP-21, CAP-22, CAP-54, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-03, SI-10, L-06, G02, G07. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Selection, whole-file, attachment, read and filename search exist. Consent/source and platform evidence incomplete.

**Authorization and decision boundary:** D-05/06/07/12 for affected behavior; D-17/D-23 for supported platforms; retain current safeguards while decisions open.

**Permitted path envelope (proposed; exact allowlist required at start):** Existing extension workspace/context/read/search/policy modules, related UI hooks and fixtures/tests; coordinate T05 routing merge.

**Implementation scope and requirements**

- Inventory and preserve existing shared read policy: containment, realpath, special files, symlinks/races, protected names/private-key markers, binary/UTF-8/size refusal; keep local extension as only workspace reader.
- Define editor source and consent under D-05/06/07/12; label buffer/disk consistently, handle dirty/no editor/oversize, derive manifest and pre-send summary from serialized payload without content in summary.
- Keep multi-root names distinct, no content in filename search, no silent clipping/implicit attachments, one limits table with T01/T06/T12.
- Review reported Windows failures; skip only truly POSIX-specific setups with reasons and equivalent applicable Windows security tests; document Developer Mode and terminal launch workaround.

**Out of scope:** Agent registry/content search (T13/T28), broadening workspace scope, backend filesystem access, complete secret detection claims, write paths.

**Acceptance criteria (not executed)**

- [ ] Negative read matrix refuses traversal/outside roots, secret names/private keys, symlink/race, special/binary/oversize; valid read retry works.
- [ ] Source and consent visible and match actual payload; selection/whole-file/attachments distinct; no silent expansion; identical names in two roots distinguishable; source policy documented.
- [ ] Platform results record exact environment and skip reasons; equivalent protection tested where supported; no blanket Windows compatibility claim.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Synthetic workspace tests incl. race seam, multi-root, dirty/unsaved/no-editor, protected and oversized context, attachment remove, summary/payload equivalence; Windows/macOS relevant checks.

**Deliverables:** Protected read/context policy evidence, limits contribution, consent/source matrix and platform notes.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T05 — Host-owned Sessions and New Chat

**Status:** PLANNED | **Release:** First release | **Track:** Workspace  
**Master Plan references:** §4, §7.2, §9.2, §11 GUI  
**Objective:** Host-owned Sessions and New Chat. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T01  
**Additional acceptance dependencies:** None  
**Decision references:** D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-04, CAP-10, CAP-11, CAP-23, CAP-26, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-10, L-01, L-06, G01, G03, G04, G05, G08, G09. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Existing chat lifecycle; host transcript/New Chat/history not implemented.

**Authorization and decision boundary:** Applicable decisions must be recorded before the affected work; see decision register.

**Permitted path envelope (proposed; exact allowlist required at start):** Extension session/controller, typed messages, extension.ts/webview.ts, tests; coordinate shared edits.

**Implementation scope and requirements**

- Extract typed host/webview routing first for shared-file integration; host owns memory-only transcript and per-view request guard.
- New Chat, logout, identity/project/endpoint change and deactivation clear state/cancel applicable work; view re-resolution preserves host transcript; view disposal cancels active work without erasing transcript.
- Only completed turns enter history; stale/late/duplicate events ignored, partial failed/stopped state labelled; keep composer/Stop/Send/status compatible; define history transparency hooks for T12.

**Out of scope:** Persistent transcript, multi-turn backend protocol (T12), Agent controller (T16), credential implementation.

**Acceptance criteria (not executed)**

- [ ] New Chat clears; re-resolve restores correct transcript; view disposal/cancel and identity changes cannot leak prior data.
- [ ] Double-send/late events and repeated Stop produce one terminal state and no stuck busy; only completed turns retained.
- [ ] CSP/safe text unchanged, unknown messages refused; frozen chat works with empty history; routing extraction merged before conflicting extension changes.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Lifecycle state table, re-resolve/hide/show/close/reopen, stop/fail/late/double send, identity/endpoint switches, safe Webview message tests.

**Deliverables:** Host session/routing implementation, lifecycle contract tests, migration notes for consuming cards.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T06 — Provider Abstraction and Complete Ollama Overflow Regression

**Status:** PLANNED | **Release:** First release | **Track:** Model  
**Master Plan references:** §4, §6 CAP-22/39–42, §11.2, §12  
**Objective:** Provider Abstraction and Complete Ollama Overflow Regression. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T01  
**Additional acceptance dependencies:** None  
**Decision references:** D-01, D-21, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-22, CAP-25, CAP-39, CAP-40, CAP-41, CAP-42, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-01, SI-02, L-03, L-06, G08, G11. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Ollama adapter exists; configurable factory absent; four-path overflow fix unverified.

**Authorization and decision boundary:** D-01/D-21 for actual model/runtime choice; local reference profile only; no automatic runtime switch.

**Permitted path envelope (proposed; exact allowlist required at start):** Backend app/llm provider/factory/adapter/config and relevant contract types/tests; client neutral type changes only if approved and coordinated.

**Implementation scope and requirements**

- Extend neutral provider factory/configuration and only required capabilities (generate/stream/count/ready), explicit model identity/allowlist/context/count interface; no silent fallback/download or provider-specific business logic.
- In backend/app/llm/ollama.py verify actual code, implement one overflow helper for old format and HTTP 400 text containing longer than the context length, including missing count. Use in streaming, probe, token counting and non-streaming chat.
- Preserve unrelated HTTP 400 llm_bad_response, frozen C07 and legacy error envelopes, no truncation; document token count method/overhead and shared limits; expose safe profile and capability metadata.

**Out of scope:** RISE adapter (T11b), model picker, vLLM switch, readiness/admission policy (T10), model-enabled Agent integration.

**Acceptance criteria (not executed)**

- [ ] Fake provider substitution passes; invalid/missing/unknown model/profile fails clearly; no external fallback.
- [ ] All 12 combinations (4 paths x old/new overflow/unrelated 400) plus missing-count variants covered; no fabricated count; C07 and legacy errors preserved.
- [ ] Supported real local model reproduction records version/settings and actual result; if unavailable record UNVERIFIED and retain applicable target gate.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Provider contract tests; all four overflow paths with two forms and unrelated 400, missing token count, boundary count/window, unsafe endpoint/config, real local opt-in integration when permitted.

**Deliverables:** Provider config/capability interface, unified helper, regression tests and observed real-model evidence/limitations.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T07a — Backend Individual Authentication

**Status:** PLANNED | **Release:** First release | **Track:** Security  
**Master Plan references:** §4.2–4.3, §8.2–8.3, §12 D-03/D-22  
**Objective:** Backend Individual Authentication. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T01  
**Additional acceptance dependencies:** T03a  
**Decision references:** D-03, D-19, D-22, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-48, CAP-50, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-07, SI-09, Project isolation, L-06, L-08. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** No product auth; separate prototype has random opaque tokens, SHA-256 verifiers, Bearer checks and revoke; lacks full lifecycle. Its admin HTTP route/key is not reusable under the agreed local-CLI direction.

**Authorization and decision boundary:** D-03 direction agreed; resolve and record remaining D-03 decisions within T07a before implementing affected behavior, with applicable team/RISE authority. Written bounded D-22 before affected implementation; accepted T01 shared contract; T03a required for integration/acceptance; D-19 reuse.

**Permitted path envelope (proposed; exact allowlist required at start):** Backend auth/credential registry, local operator CLI and its restricted configuration, bounded API hooks, auth/CLI tests; coordinate main.py/schemas.py.

**Implementation scope and requirements**

- Reuse compatible Sahar components under accepted contribution terms: cryptographically random opaque tokens, SHA-256 verifiers, Bearer validation and compatible issuance/revocation logic. Implement expiry, rotation/revocation and active-run invalidation policy. Replace the prototype admin HTTP interface with a local server-side CLI for authorized operators to issue, rotate and revoke tokens; no admin HTTP route or default administrator key. The CLI is an administrative utility, not a product Agent tool or an exception to SI-06.
- Store only SHA-256 verifiers, never plaintext tokens. Restrict registry access to the backend and authorized local management process; make updates atomic and safe under concurrent backend reads and operator operations. Minimal health public; applicable authenticated routes validate principal; distinguish unauthenticated/forbidden per contract. Revocation takes effect within an agreed short, tested bound.
- Display a newly issued or rotated secret once to the authorized operator; deliver only through an approved secure channel, never chat or logs. Record issue/rotate/revoke as safe administrative audit events without raw tokens or credentials; access, persistence and retention remain subject to D-13 and applicable policy.
- Resolve remaining D-03 implementation decisions in T07a: exact configurable token lifetimes, maximum revocation latency, active-run invalidation behavior, registry update/locking mechanism, multi-worker consistency and approved delivery procedure. Record applicable decisions before implementing the affected behavior; no assumed numeric values or worker topology. Consume the agreed T01 clock-skew/replay contract where applicable.
- Integrate T03a server-owned identity/correlation and safe success/failure/timeout/cancel events; define test seams for project policy T08b.

**Out of scope:** Client SecretStorage (T07b), full project policy (T08b), remote activation, replacing existing chat stack, admin HTTP routes or keys, product Agent access to the operator CLI, implicit token/audit persistence approval.

**Acceptance criteria (not executed)**

- [ ] Valid token accepted, missing/forged/expired/revoked/rotated token refused; active-run invalidation follows approved policy; revocation meets the recorded maximum latency, including applicable worker consistency; concurrent issuance/rotation/revocation and backend reads are safe, including failure recovery.
- [ ] No plaintext token at rest or in errors/logs/artifacts; no admin HTTP route or default administrator key; unauthorized registry access/CLI operations refused; server derives identity; restricted local is explicit mode, never auth failure fallback.
- [ ] CLI issues, rotates and revokes under authorized local operator access; newly issued/rotated token displayed only once and approved delivery procedure documented; safe audit events for all three operations contain no token or credential, including failure paths.
- [ ] T03a integration evidence passes; legacy/C07 compatibility per accepted mode contract.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Token lifecycle/clock boundaries/race tests, operator authorization and registry permissions, absence of admin HTTP routes/default keys, atomic concurrent registry read/update and interruption/failure recovery, one-time secret display and safe delivery procedure, administrative audit sentinels, wrong identity, measured revocation/active-run behavior and applicable multi-worker consistency, compatibility and fault injection.

**Deliverables:** Backend auth implementation, authorized local operator CLI, remaining D-03 decision record (lifecycle/storage/revocation/worker/delivery), operator procedure, tests and safe correlation/audit evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T07b — Extension Credential Handling and Authenticated Client

**Status:** PLANNED | **Release:** First release | **Track:** Security  
**Master Plan references:** §4.2–4.3, §8.2, §9, §12  
**Objective:** Extension Credential Handling and Authenticated Client. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T01  
**Additional acceptance dependencies:** T07a, T03a, T03b  
**Decision references:** D-03, D-19, D-22, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-11, CAP-48, CAP-50, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-07, SI-09, SI-10, Project isolation, L-06, L-08. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** No product token handling; prototype SecretStorage pattern and token checks tested in isolation.

**Authorization and decision boundary:** D-03/D-22 before affected implementation; accepted shared contract; T07a/T03a/b for acceptance. T05 lifecycle and T09 transport integration must be coordinated; no remote permission.

**Permitted path envelope (proposed; exact allowlist required at start):** Extension credential store, native UI/HTTP client auth hooks, tests; coordinate T05/T09 shared client files.

**Implementation scope and requirements**

- Adapt approved SecretStorage pattern; native token input/replacement/logout; never store raw token in settings/webview/URL/Git/VSIX/logs/errors.
- Attach credentials only to permitted backend requests; fail closed on missing/expired/revoked/forbidden outcomes, no automatic Restricted Local fallback. Clear affected session/run state and cancel on identity/project/endpoint changes in coordination with T05.
- Integrate T07a backend lifecycle and T03a/b safe diagnostics; secure client transport enforcement belongs to T09.

**Out of scope:** Backend token registry/operator CLI (T07a), project authorization, remote TLS/egress activation, prototype context replacement.

**Acceptance criteria (not executed)**

- [ ] SecretStorage use verified; unauthorized calls fail; new approved token restores access; revoked token/identity switch cannot retain prior data.
- [ ] No raw token in webview payloads, config, logs, URLs, package or errors; approved mode explicit; no credential forwarded to unapproved destination.
- [ ] End-to-end with T07a and T03a/b evidence; no regression to selected-code behavior.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Fake credential sentinels in sinks/VSIX, missing/invalid/revoke/rotate/logout, identity changes and cancellation, mock contract plus integrated local tests.

**Deliverables:** Credential lifecycle UI/client code, integration tests and privacy evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T08a — Restricted Local Project Policy

**Status:** PLANNED | **Release:** First release | **Track:** Security  
**Master Plan references:** §4.2, §6 CAP-48/63, §7, §8, §9  
**Objective:** Restricted Local Project Policy. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T01, T03a, T03b, T10  
**Additional acceptance dependencies:** None  
**Decision references:** D-03, D-13, D-22, D-24, CAP-63 policy (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-11, CAP-24, CAP-48, CAP-51, CAP-52, CAP-55, CAP-57, CAP-63  
**Direct security/diagnostic/GUI/gate references:** SI-09, SI-10, Project isolation, L-06. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** No product project policy; Restricted Local design is planning only.

**Authorization and decision boundary:** Written D-22 and CAP-63 applicable policy decisions before implementation; D-13 audit/storage limits. Only restricted loopback test scope.

**Permitted path envelope (proposed; exact allowlist required at start):** Backend policy/middleware/schema and extension policy types/hooks, policy tests; coordinate shared routes/types.

**Implementation scope and requirements**

- Introduce bounded server policy types/version, deny-by-default operation/tool map and fixed synthetic identity/project local-dev-readonly-v1, only approved read-only loopback capabilities.
- Bind applicable request/session/run/turn/call/result identifiers to synthetic principal/project; validate replay/stale policy and unknown operations; implement applicable backend prompt policy boundary (not prompt as auth).
- Define client policy interface (policy.ts or verified equivalent) and local enforcement hooks; audit safe metadata, no client identity trust; separate actual auth binding for T08b.

**Out of scope:** Real token integration, write or edit.propose permission in Restricted Local, remote access, arbitrary tools.

**Acceptance criteria (not executed)**

- [ ] Unknown/malformed/stale/replayed/unauthorized operation denied; loopback only; no write, no auth fallback; policy cannot weaken local protected read rules.
- [ ] Fixed synthetic identity distinct from authenticated identity in safe diagnostics; bounded policy and version recorded; no code/prompt in audit.
- [ ] Authorized synthetic read-only operations and refusal/recovery tests pass.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Policy decision matrix, forged/mismatched IDs and sequences, unsafe config/remote bind, stale version, protected tool refusal, prompt injection, audit sentinel tests.

**Deliverables:** Restricted policy types/implementation, matrix and deterministic evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T08b — Authenticated Project Membership and Operation Policy

**Status:** PLANNED | **Release:** First release | **Track:** Security  
**Master Plan references:** §4.2, §6 CAP-48/52/63, §8, §9, §12  
**Objective:** Authenticated Project Membership and Operation Policy. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T08a, T07a, T07b  
**Additional acceptance dependencies:** None  
**Decision references:** D-03, D-13, D-22, D-24, CAP-63 policy (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-11, CAP-24, CAP-48, CAP-51, CAP-52, CAP-55, CAP-57, CAP-63  
**Direct security/diagnostic/GUI/gate references:** SI-09, SI-10, Project isolation, L-06. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Restricted foundation planned in T08a; actual identity membership binding absent.

**Authorization and decision boundary:** D-03, written D-22, CAP-63 membership/role/consent decisions; D-13. Actual target isolation remains T23.

**Permitted path envelope (proposed; exact allowlist required at start):** Backend auth-policy integration, project/policy types, bounded extension policy hooks and tests.

**Implementation scope and requirements**

- Bind T07 authenticated server-derived principal to approved project membership and role-to-operation map, versioned policy, consent and allowed tool granularity.
- Enforce each applicable authenticated route/run/turn/result, expiry/revocation/stale policy and cross-user/project/session replay; audit distinct from diagnostics, safe IDs and actual principal.
- Define policy for authenticated edit.propose and later native edit permission only within approved scope; no authorization inferred from webview/model or server permission alone. Export bounded client policy contract.

**Out of scope:** Unapproved membership source, remote activation, native Apply, broader local permissions or storage by default.

**Acceptance criteria (not executed)**

- [ ] Wrong/missing membership/role and forged/revoked/stale/replayed requests refused on every applicable operation; valid permitted operation accepted.
- [ ] Policy cannot override file restrictions/native approval; Restricted Local remains explicit and independent; no auth failure fallback.
- [ ] Authorized audit can establish who approved what/when without code or token; metadata-only until D-13 approval.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Multi-principal/project/session matrix, revoke during run, policy version change, replay/out-of-order results, unauthorized edit, audit and secret sentinels.

**Deliverables:** Authenticated policy enforcement and decision matrix, audit interface, integration evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T09 — Secure Client and Gated Remote Transport

**Status:** PLANNED | **Release:** First release | **Track:** Security  
**Master Plan references:** §4.2, §8.2, §12 D-02–05/D-22, §14  
**Objective:** Secure Client and Gated Remote Transport. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T03a, T03b, T04, T06, T07a, T07b, T08a, T08b  
**Additional acceptance dependencies:** None  
**Decision references:** D-02, D-03, D-04, D-05, D-22, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-05, CAP-11, CAP-48, CAP-49, CAP-50, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-01, SI-08, SI-09, SI-10, L-06, G-REMOTE. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Local transport exists; product TLS/auth/allowlist not yet verified.

**Authorization and decision boundary:** D-02–05 and D-22 as applicable, real auth/policy; G-REMOTE before any nonloopback use, not merely before release.

**Permitted path envelope (proposed; exact allowlist required at start):** Extension HTTP/transport/config and backend bind/provider transport configuration, tests and transport docs.

**Implementation scope and requirements**

- Enforce loopback default and explicit allowed configuration for both extension-to-backend and backend-to-inference hops; identify actual extension host in remote contexts.
- Implement approved HTTPS/CA validation, host/port allowlist, redirect/downgrade and unsafe proxy refusal, independent connect/idle/total timeouts, safe endpoint errors and credential destination policy.
- Record topology/data consent and separate remote gate for each hop; preserve existing local chat/stream and deny nonloopback until approval.

**Out of scope:** Remote connection/activation before G-REMOTE, changing provider protocol, secret-bearing URLs, Web Search or production operations.

**Acceptance criteria (not executed)**

- [ ] Unsafe bind/config, wrong host/port/cert, redirect/downgrade/proxy and missing auth fail closed; no HTTP fallback; credentials not leaked.
- [ ] Approved loopback tests preserve compatibility and separate timeouts; remote evidence only with authorized topology and actual CA/endpoint; both hops explicitly checked.
- [ ] True extension host and data handling recorded; G-REMOTE evidence prepared/opened by applicable authority before nonloopback use.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Local TLS fixtures, wrong CA/host/redirect/downgrade/proxy, bind/timeout/error tests, token leak scan, approved actual endpoint check only after gate.

**Deliverables:** Transport policy/config, negative test matrix, G-REMOTE evidence package and safe setup instructions.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T10 — Readiness and Bounded Admission

**Status:** PLANNED | **Release:** First release | **Track:** Model  
**Master Plan references:** §6 CAP-07–09, §8.4, §12 D-15  
**Objective:** Readiness and Bounded Admission. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T03a, T03b, T06  
**Additional acceptance dependencies:** None  
**Decision references:** D-15, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-01, CAP-02, CAP-03, CAP-05, CAP-06, CAP-07, CAP-08, CAP-09, CAP-11, CAP-13, CAP-55, CAP-57, CAP-61  
**Direct security/diagnostic/GUI/gate references:** SI-10, L-06, L-07, L-09, G06. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Minimal liveness present; readiness/admission not implemented.

**Authorization and decision boundary:** D-15 before queue scope; T05 routing extraction before conflicting extension edits; actual capacity T23/T26.

**Permitted path envelope (proposed; exact allowlist required at start):** Backend readiness/admission/config/routes/provider hooks, coordinated extension status/client handling and tests.

**Implementation scope and requirements**

- Separate content-free liveness from bounded readiness (unavailable provider, missing model, busy, invalid configuration distinct).
- Implement validated active-request cap with fail-fast typed busy response and release slot on all success/error/cancel/timeout/disconnect exits; cap state, no queue unless separately approved.
- Expose safe status UI and diagnostics; measure queue wait separately from generation if queue scope approved later; seven submissions provisional, not seven simultaneous generations.

**Out of scope:** Unapproved queue, durable source queue, runtime model picker, claiming actual GPU capacity.

**Acceptance criteria (not executed)**

- [ ] Live/not-ready distinguished; missing model and busy distinct; no internal address/secrets; readiness bounded.
- [ ] Excess work refused under cap, every exit frees slots, concurrency isolated, no unbounded memory; status and terminal state accurate.
- [ ] C07 and legacy contracts preserved; diagnostics distinguish local precheck/upstream timings; fail-fast remains default.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Fake provider readiness/missing model, invalid cap, concurrent excess, slot release on all exit paths, cancel/disconnect and safe UI status; local integration where allowed.

**Deliverables:** Readiness/admission implementation, config/busy contract and fault evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T11a — RISE Target Discovery

**Status:** PLANNED | **Release:** First release | **Track:** Model  
**Master Plan references:** §4.2, §8.4–8.5, §11, §12  
**Objective:** RISE Target Discovery. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T01  
**Additional acceptance dependencies:** None  
**Decision references:** D-01, D-02, D-16, D-21, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-42, CAP-53, CAP-55  
**Direct security/diagnostic/GUI/gate references:** None. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Actual RISE target/model/protocol/hardware/capacity unverified.

**Authorization and decision boundary:** Approved access and early accepted T01 contract; D-01/D-02/D-16/D-21. G-REMOTE for nonloopback probes.

**Permitted path envelope (proposed; exact allowlist required at start):** Discovery notes, model inventory/decision records and adapter requirements; no functional code changes.

**Implementation scope and requirements**

- Obtain authorized target facts: topology and extension host, model/runtime/protocol/version/digest/licence/context, capabilities, auth/TLS/CA/allowed endpoints, GPU/memory/workers, permitted data/access/download and operational contacts.
- Record compatibility gaps with neutral interface, exact evidence provenance, unknowns and decisions for T11b; define approved test profile and test access with responsible authority.
- Use documentation/interviews and permitted discovery only; distinguish confirmed facts from proposals.

**Out of scope:** Unapproved probing, model downloads, deployment, actual remote requests without gate, selecting unsupported alternative runtime.

**Acceptance criteria (not executed)**

- [ ] Target inventory and protocol evidence pinned, unknowns explicitly marked; required access/approval identified.
- [ ] No assumed GPU/capacity/model capability; no confidential endpoints/data in shared artifacts beyond approved policy; adapter decision criteria documented.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Document/authority cross-check; compare required neutral capabilities with target documentation; any permitted probe records exact method/approval.

**Deliverables:** Target discovery record, compatibility gap matrix, approved access requirements for T11b.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T11b — RISE Provider Adapter Integration

**Status:** PLANNED | **Release:** First release | **Track:** Model  
**Master Plan references:** §4, §8, §11, §12, §14  
**Objective:** RISE Provider Adapter Integration. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T06, T09, T10, T11a  
**Additional acceptance dependencies:** None  
**Decision references:** D-01, D-02, D-04, D-05, D-16, D-21, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-01, CAP-02, CAP-40, CAP-42, CAP-44, CAP-49, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-01, SI-08, L-06, L-09, G-REMOTE. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Existing local provider only; actual RISE integration not verified.

**Authorization and decision boundary:** T11a approved discovery; D-01/02/04/05/16/21; G-REMOTE before nonloopback. Actual access required for acceptance.

**Permitted path envelope (proposed; exact allowlist required at start):** Backend adapter/factory/config and bounded neutral types, tests and target evidence docs.

**Implementation scope and requirements**

- Implement only approved provider/runtime adapter or configure compatible existing one using T11a evidence and T06 neutral contracts.
- Validate model identity/digest, context/count/ready/generate/stream, typed errors, overflow/no truncation, cancellation attempt versus observed upstream stop, approved transport and safe diagnostics.
- Exercise actual approved RISE target with synthetic fixtures, record protocol/runtime/build/settings/hardware/profile and limitations; prepare target evidence for T23.

**Out of scope:** Unapproved runtime/download/cloud fallback, general model picker, remote without G-REMOTE, claiming tool capability from basic chat.

**Acceptance criteria (not executed)**

- [ ] Actual target chat/stream/count/readiness behavior and failure classification recorded; no silent substitution/truncation; unknown required capabilities fail closed.
- [ ] Actual cancellation observation method and YES/NO/UNVERIFIED recorded separately; transport both hops approved.
- [ ] Mocks test contract only; missing actual target evidence blocks acceptance; CAP-44 adapter only if approved target requires it.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Deterministic adapter fixtures and actual target positive/negative/chat/overflow/cancel/compatibility runs; safe diagnostic sentinels.

**Deliverables:** Adapter/configuration, pinned target profile, raw evidence and documented limitations.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T12a — Conversation History and Context Budget (Restricted Local)

**Status:** PLANNED | **Release:** First release | **Track:** Workspace  
**Master Plan references:** §4, §7.2, §6 CAP-16/19/22/24–26, §9  
**Objective:** Conversation History and Context Budget (Restricted Local). Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T04, T05, T06, T08a  
**Additional acceptance dependencies:** None  
**Decision references:** D-06, D-07, D-12, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-11, CAP-16, CAP-19, CAP-22, CAP-24, CAP-25, CAP-26, CAP-41, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-10, L-06, L-08, G02. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Host memory from T05 planned; multi-turn protocol and budget absent.

**Authorization and decision boundary:** D-06/07/12 applicable source/secret policy; T08a accepted. No actual authenticated or remote use.

**Permitted path envelope (proposed; exact allowlist required at start):** Backend conversation schema/budget/prompt boundary and extension session/stream/budget modules/tests; coordinate T06/T08.

**Implementation scope and requirements**

- Implement restricted-local versioned conversation schema and common stream parser; reject client system role and malformed/oversize payloads; account for backend-owned versioned prompt overhead.
- Keep current message/prompt and newest complete turns; deterministic oldest-complete-turn trimming; prior attachments/context not repeated by default; no clipping of current code; manifest derived from serialized payload.
- Expose included/omitted history/context and source/consent; preserve empty-history frozen behavior; reuse T06 token counting and T08a synthetic binding, finite server/client limits.

**Out of scope:** Auth-bound history (T12b), durable memory, RAG, Agent tool turns (T15), new trusted client system role.

**Acceptance criteria (not executed)**

- [ ] Empty history compatible; exact trim boundaries and prompt overhead verified; oversized current input refuses; no silent attachment resend.
- [ ] Unknown system role, malformed identifiers and stale events refused; common stream parser handles split chunks/Unicode/errors; actual serialized payload equals shown summary.
- [ ] Memory only, completed turns only, no hidden context or log disclosure.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Budget boundary/estimate tests, trim deterministic, empty/current-too-large, prior attachment exclusion, schema/parser faults, consent/source and sentinel tests.

**Deliverables:** Restricted-local conversation contract implementation and parser/budget evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T12b — Authenticated Conversation and Isolation

**Status:** PLANNED | **Release:** First release | **Track:** Workspace  
**Master Plan references:** §4.2, §7.2, §8, §9  
**Objective:** Authenticated Conversation and Isolation. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T12a, T08b  
**Additional acceptance dependencies:** None  
**Decision references:** D-06, D-07, D-12, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-11, CAP-16, CAP-19, CAP-22, CAP-24, CAP-25, CAP-26, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-10, Project isolation, L-06, L-08, G02. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Restricted history from T12a; actual identity-bound history evidence pending.

**Authorization and decision boundary:** Applicable D-06/07/12 and T08b policy; G-REMOTE for any nonloopback use.

**Permitted path envelope (proposed; exact allowlist required at start):** Backend/extension conversation-policy integration, tests and evidence; reuse T12a parser and T08b policy.

**Implementation scope and requirements**

- Bind T12a conversation/history and stream parser to actual authenticated principal/project/policy, per-session/run correlation and revocation behavior.
- Clear/cancel on logout, identity/project/endpoint change; refuse cross-boundary/stale/replayed requests and late events; preserve consent/budget/source rules and safe metadata.
- Exercise actual authenticated loopback profile; remote/RISE evidence only with applicable later gates.

**Out of scope:** Durable conversations, duplicated parser/budget, broadening history content, remote activation.

**Acceptance criteria (not executed)**

- [ ] Valid authenticated conversation retains only allowed completed turns; expired/revoked/wrong-project requests denied; no cross-user/session leak.
- [ ] Identity switch and cancellation clear appropriate state; stale results cannot contaminate newer session; budget and summary unchanged.
- [ ] Authenticated diagnostic identity server-derived; no history/credential in logs; local evidence does not establish RISE behavior.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Two principals/projects, token revoke, identity/endpoint changes, malformed/replayed events, trim/oversize and parser/cancel regression.

**Deliverables:** Authenticated history integration and isolation evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T13 — Protected Agent Tool Registry and File Listing/Reading

**Status:** PLANNED | **Release:** First release | **Track:** Agent  
**Master Plan references:** §4, §6 CAP-15/17/35/63, §7.1, §8  
**Objective:** Protected Agent Tool Registry and File Listing/Reading. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T04, T08a  
**Additional acceptance dependencies:** None  
**Decision references:** D-24, CAP-63 policy (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-15, CAP-17, CAP-35, CAP-55, CAP-57, CAP-63  
**Direct security/diagnostic/GUI/gate references:** SI-02, SI-03, SI-04, SI-06, L-06. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** User-initiated read/name search exists; model tool registry absent.

**Authorization and decision boundary:** T08a restricted policy and CAP-63 consent/granularity; applicable D-11 finite test configuration; no model activation before G-AGENT.

**Permitted path envelope (proposed; exact allowlist required at start):** Extension tool registry/schemas, protected workspace interfaces and tests; neutral shared schema fixtures as agreed.

**Implementation scope and requirements**

- Define strict allowlisted neutral tool schemas for protected listing/name search and read_file; reserve bounded content search registration for T28. Reject extra/unknown arguments, invalid types, paths and budgets.
- Invoke existing protected read/list implementation only in extension host; require policy permission and explicit read consent where applicable; independently validate each invocation and bounded output.
- Return typed bounded observations including refusals; no implicit attachment, path expansion, server filesystem read, write or execution; treat all file/tool content as untrusted.

**Out of scope:** Agent loop, provider protocol, model-enabled tool invocation, content search implementation, mutation/shell/test tools.

**Acceptance criteria (not executed)**

- [ ] Registry exposes only approved read/list operations and strict schemas; unknown tool/extra argument/unauthorized/protected/outside path rejected.
- [ ] Valid multi-root results distinct; outputs bounded by file/byte/time limits; no implicit send or broadening; denied calls recorded truthfully.
- [ ] Existing read safety negative cases still pass, policy cannot weaken local restrictions.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Synthetic tool schema/permission tests, path traversal/absolute path/race/protected/binary/oversize, multi-root, invalid budget, prompt-injection fixtures.

**Deliverables:** Read-only registry and tool contract tests, capability/refusal table.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T14a — Evaluation Suite and Scoring Protocol

**Status:** PLANNED | **Release:** First release | **Track:** Model  
**Master Plan references:** §11.1.1–11.1.3, §6 CAP-29/37/45/46, §12 D-10/D-11  
**Objective:** Evaluation Suite and Scoring Protocol. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T06  
**Additional acceptance dependencies:** None  
**Decision references:** D-01, D-10, D-11, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-24, CAP-29, CAP-37, CAP-45, CAP-46, CAP-55  
**Direct security/diagnostic/GUI/gate references:** G-AGENT. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Four Philip notebooks received and reviewed; v4 primary, v1–3 historical; no rerun or product scoring evidence.

**Authorization and decision boundary:** D-10/D-11 team/supervisor agreement before scored execution; approved data/profile; no requirement to rerun original notebooks or introduce new runtime dependencies.

**Permitted path envelope (proposed; exact allowlist required at start):** Synthetic evaluation fixtures, scoring code, protocol/evidence docs and test harness isolated from runtime; no production test-running capability.

**Implementation scope and requirements**

- Adapt all K1–K10/L1–L10 tasks per §11.1.2, retain source and variant IDs, ground truth, exact permitted tools/change sets and resettable synthetic fixtures. Read-only variants do not write; manual variants one existing permitted file, separate Harness test execution only.
- Fix weak original checks (K1/K2/K4/K5/K7/K8/K10 and coarse read-only text rubric), independently verify actual content/answer/refusal/terminal/state/behavior, distinguish v4 K9 state success from API error.
- Prepare predeclared task variants, repeats, seeds/settings, profile/hardware, failure classification, performance metrics and D-10/11 safety/quality thresholds and explain-only fallback; team/supervisor agree before scored runs.
- Include adversarial paths, unknown tools/args, policy/replay, repeated calls, stale/late events, budget/time/Stop, unchanged files/buffers and single-file proposal validation. Preserve original research and evidence limits.

**Out of scope:** Scored model GO (T14b), treating historical results as product pass, product writes/test tools, post-hoc thresholds, new framework without decision.

**Acceptance criteria (not executed)**

- [ ] All 20 source tasks traced to allowed variants; exact expected outcomes and permitted state changes, fixture reset and independent checks documented; weak checks corrected.
- [ ] Protocol predeclares repeats/settings/seeds/thresholds/safety/fallback and separates capability, safety, infrastructure and terminal outcomes; approved before scored acceptance.
- [ ] Scorer fails adversarial false positives and preserves failures/denied/timeout/cancelled/skipped; fixture/harness revisions pinned.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Scorer unit and mutation tests (keyword-only, wrong counts, extra writes, false completion, API failure despite state success), reset and baseline hash checks, negative fixture tests.

**Deliverables:** Approved evaluation protocol, source-to-variant matrix, ground truths, synthetic fixtures and scorer tests.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T14b — Model Evaluation and Measured Agent Limits

**Status:** PLANNED | **Release:** First release | **Track:** Model  
**Master Plan references:** §4.1, §7.1, §11.1.3, §12 D-01/D-10/D-11  
**Objective:** Model Evaluation and Measured Agent Limits. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T06, T14a  
**Additional acceptance dependencies:** None  
**Decision references:** D-01, D-10, D-11, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-24, CAP-29, CAP-37, CAP-45, CAP-46, CAP-55  
**Direct security/diagnostic/GUI/gate references:** L-03, G-AGENT. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Historical notebook results suggest longer tasks may need >5 steps; not product thresholds or RISE evidence.

**Authorization and decision boundary:** D-01 approved local reference profile; approved T14a protocol and team/supervisor D-10/D-11 decisions; G-AGENT activation separate. Actual RISE evaluation requires T11b and approved access.

**Permitted path envelope (proposed; exact allowlist required at start):** Approved evaluation harness/fixtures, local profile config and evidence/decision docs; no product mutation or remote use.

**Implementation scope and requirements**

- Run approved T14a protocol against approved local profile using isolated synthetic harness/contract fixtures; evaluate prompt version, tool reliability/argument correctness, grounded answers, refusal, edit proposal quality, termination and safety. Do not require unbuilt product Apply or Agent integration for this pre-integration evaluation.
- Compare finite profiles including former 5 steps/4 calls/2 invalid and 20 steps/3 identical-call guard/finite time; reconcile observation count/bytes/TTL, idle/wall/context and hard ceilings. Six repeated edits is research only for separately authorized later scope.
- Capture raw per-task/repeat outcomes, model digest/runtime/build/settings/seeds/hardware, prompt version, calls/steps/bytes/tokens/counters, timings incl cold/warm TTFT/precheck, actual state and failure causes. Report variation and Wilson intervals when appropriate, distinguish repeated runs and clustering, no silent exclusions.
- Record scoped GO/LIMITED GO/NO-GO and measured D-11 starting limits and D-10 fallback; no local GO as RISE GO. T23 repeats relevant actual-target protocol; T24 verifies implemented manual/Agent behavior.

**Out of scope:** Unapproved model downloads, retrospective threshold changes, autonomous product test execution, actual RISE acceptance before T11b, weakening hard security to improve scores.

**Acceptance criteria (not executed)**

- [ ] Every scored run traceable to approved protocol/revisions and observed outcomes; failures and safety violations visible; thresholds fixed before runs.
- [ ] Selected finite profile and rationale recorded; evaluated profile GO before dependent model-enabled T15/T17 integration; NO-GO blocks that activation (deterministic work remains separately permitted).
- [ ] Edit capability threshold and explain-only fallback recorded; local scope clearly labelled; no fabricated GPU/token/stop data.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Repeat approved task variants, negative/security/adversarial, finite limit exhaustion, prompt versions, exact scoring and independent state checks, timing/resource samples; compare with baseline profiles.

**Deliverables:** Raw local evaluation dataset/report, D-10/D-11 decision evidence, scoped profile decision and target retest requirements.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T15a — Backend Structured Tool Interface and Versioned Prompt

**Status:** PLANNED | **Release:** First release | **Track:** Agent  
**Master Plan references:** §4.1–4.3, §6 CAP-24/35/39/63, §7.1, §8.3  
**Objective:** Backend Structured Tool Interface and Versioned Prompt. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T03a, T03b, T06, T08a, T12a, T13, T14b  
**Additional acceptance dependencies:** None  
**Decision references:** D-11, D-24, CAP-63 policy (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-24, CAP-35, CAP-39, CAP-55, CAP-57, CAP-63  
**Direct security/diagnostic/GUI/gate references:** SI-02, SI-04, SI-09, Project isolation, L-04, L-06, L-08, G-AGENT. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Neutral provider and conversation foundations planned; structured tool turns and bounded backend state absent.

**Authorization and decision boundary:** D-11 evaluated profile GO before model-enabled integration; T08a and CAP-63; G-AGENT before model-initiated execution. Actual RISE requires full T12, T11b, authenticated policy and remote gates.

**Permitted path envelope (proposed; exact allowlist required at start):** Backend team API schemas/routes, bounded ephemeral state, prompt/provider interface and tests; coordinate main.py, schemas.py and adapter.

**Implementation scope and requirements**

- Extend neutral provider capability for structured tool turns only as needed; backend-owned versioned prompt for new routes, reject trusted client system role and record version not text; preserve frozen C07/legacy routes.
- Validate shared envelope session/run/turn/call/sequence, allowed tools/arguments/operation policy, finite bounded observation records/bytes/time/state/context. Bind to synthetic Restricted Local identity/project, reject replay/mismatch, purge state on terminal/invalidation/expiry.
- Backend forwards validated model tool proposals/results without executing workspace tools or second orchestration loop. Authenticated route/run/turn/result checks required in actual mode; coordinate T08b/T12b integration at T23. No auth fallback.
- Integrate safe diagnostics and typed terminal/error events. Model-independent contracts may use deterministic fixtures; model-enabled integration uses evaluated D-11 profile.

**Out of scope:** Server-side file access or agent loop, durable state/DB, write/shell tools, new trusted client system role, unapproved actual target use.

**Acceptance criteria (not executed)**

- [ ] Structured turns validated and ordered; unknown tools/extra args, forged/replayed IDs, invalid budget/expired state refused; no server filesystem access.
- [ ] Backend prompt version pinned; payload/credentials absent from diagnostics; state bounded and purged on each terminal/invalidation/expiry; no C07/legacy changes.
- [ ] Restricted-local synthetic profile verified; actual authenticated mode not enabled without full policy, history, target/remote gates.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Fake provider structured success/error/invalid tool/results, stale/replay/expiry, state exhaustion, system role, purge/cancel, sentinel and compatibility tests; scoped real local integration after profile GO.

**Deliverables:** Backend tool/prompt contract implementation, state/limit tests, safe diagnostic evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T15b — Agent Client Communication and Structured Observations

**Status:** PLANNED | **Release:** First release | **Track:** Agent  
**Master Plan references:** §4, §7.1–7.2, §8.3, §9  
**Objective:** Agent Client Communication and Structured Observations. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T03a, T03b, T06, T08a, T12a, T13, T14b  
**Additional acceptance dependencies:** T15a  
**Decision references:** D-11, D-24, CAP-63 policy (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-11, CAP-24, CAP-35, CAP-55, CAP-57, CAP-63  
**Direct security/diagnostic/GUI/gate references:** SI-04, SI-09, SI-10, Project isolation, L-04, L-06, L-08, G-AGENT. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Existing chat/SSE client; no structured Agent transport.

**Authorization and decision boundary:** Same D-11/profile and CAP-63 boundary as T15a; G-AGENT before activation. T15a required for acceptance, not independent fixture development.

**Permitted path envelope (proposed; exact allowlist required at start):** Extension HTTP/stream client, neutral tool turn types and contract/parser tests; coordinated shared routing files.

**Implementation scope and requirements**

- Consume T01 shared envelope and T12a common stream parser, handle discriminated structured tool/event subset, strict ID/sequence binding and typed errors; integrate T15a without second parser/protocol.
- Return only bounded validated observations, enforce host budgets and no trust of model-provided IDs/permissions, stop/close on invalid/late/duplicate events; preserve safe diagnostics and server-ID mapping.
- Keep extension-host orchestration in T16/T17; actual authenticated target integration only with full T12/T08 and T11b/remote gates.

**Out of scope:** Executing tools automatically (T17 activation), backend prompt ownership, duplicate parser, durable state, changing frozen wire contract.

**Acceptance criteria (not executed)**

- [ ] Split chunks/Unicode, malformed/out-of-order/late/duplicate/mismatched events and invalid observations safely handled; one terminal result; request correlation correct.
- [ ] Budget/timeout/Stop enforced and stale session ignored; no secret/content logging; frozen chat unaffected.
- [ ] T15a end-to-end interface and scoped local structured turn evidence pass before acceptance.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Parser fixtures, invalid schema/sequence, timeout/cancel/disconnect, cap exhaustion, two concurrent attempts, sentinel scans, integrated fake/local turns under approvals.

**Deliverables:** Client transport implementation, contract fixtures and integrated T15 evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T16 — Configurable Bounded Agent Lifecycle Kernel

**Status:** PLANNED | **Release:** First release | **Track:** Agent  
**Master Plan references:** §4.1, §7.1, §7.4, §12 D-11  
**Objective:** Configurable Bounded Agent Lifecycle Kernel. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T01, T05, T13  
**Additional acceptance dependencies:** None  
**Decision references:** D-11, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-36, CAP-37, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-04, SI-06, L-01, L-06, G-AGENT. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** No Agent controller; host sessions and registry prerequisites planned.

**Authorization and decision boundary:** T01 finite schema; D-11 final values before model-enabled activation, not required for bounded model-independent kernel.

**Permitted path envelope (proposed; exact allowlist required at start):** Extension Agent controller/state/config interfaces and unit tests; reuse T05 sessions/T13 registry; bounded shared types.

**Implementation scope and requirements**

- Build deterministic extension-host state machine per active view/task: preparation, model wait, tool execution, completion, failure, cancellation/denial; single logical terminal outcome.
- Validate finite configuration and enforce model steps, calls, invalid/duplicate calls, observations records/bytes/tokens, idle/wall time and state lifetime; account consistently with backend contract, no mutating retries.
- Provide cancellable interfaces, stale/late-event suppression, cleanup on all exits and actual counters; use fake/fixture providers only until model-enabled integration approval.

**Out of scope:** Model-initiated execution, provider-specific protocol, server-side loop, advanced planning/background/multi-agent, shell/write tools.

**Acceptance criteria (not executed)**

- [ ] Every deterministic failure/exhaustion/cancel stage terminates once, releases busy and resources; invalid/unbounded config rejected; late events ignored.
- [ ] Repeated/invalid calls bounded; counters reflect actual events; no unauthorized tool or write/execute path.
- [ ] Test configuration not mistaken for selected D-11 production limits; controller consumes approved finite profile before activation.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** State-transition table tests, fake clock/timeouts, each limit boundary, repeated/invalid calls, cancellation at every stage, late/duplicate events and disposal.

**Deliverables:** Lifecycle kernel, validated config and deterministic test evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T17 — Read-only Agent Integration and Evidence-Based Outcomes

**Status:** PLANNED | **Release:** First release | **Track:** Agent  
**Master Plan references:** §4, §7.1/7.4, §8, §11, §14  
**Objective:** Read-only Agent Integration and Evidence-Based Outcomes. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T10, T12a, T15a, T15b, T16, T28  
**Additional acceptance dependencies:** None  
**Decision references:** D-11, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-04, CAP-11, CAP-14, CAP-36, CAP-37, CAP-55, CAP-57, CAP-61  
**Direct security/diagnostic/GUI/gate references:** SI-04, SI-06, SI-10, Project isolation, L-01, L-04, L-06, G03, G-AGENT. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Controller/registry/transport planned separately; no integrated Agent.

**Authorization and decision boundary:** D-11 measured profile GO and G-AGENT before activation; model-independent integration allowed under existing gates. Actual RISE needs full T12/T08, T11b and G-REMOTE.

**Permitted path envelope (proposed; exact allowlist required at start):** Extension Agent integration/outcome model, bounded backend turn integration hooks and tests; no extra orchestration loop.

**Implementation scope and requirements**

- Join T15 client/backend turns, T16 lifecycle, T13/T28 tools and T12a history/T10 admission; extension executes only validated read/list/search after both applicable policy and local protections.
- Use approved D-11 profile, bounded observations, recovery and Stop at every stage; check stale run/policy, invalid/duplicate calls, late events, context exhaustion and resource cleanup.
- Implement evidence-based operation lifecycle vs proposal/application/check/test outcomes; read-only answers identify observed tools/evidence, never claim change or tests; model cannot set verified state.
- Prepare G-AGENT activation evidence with prompt injection, refusal, termination and reliability thresholds; actual authenticated RISE integration is separately gated at T23.

**Out of scope:** Writes/Auto Mode, shell/test tools, unbounded planning, auth fallback, actual RISE activation without gates.

**Acceptance criteria (not executed)**

- [ ] Under approved evaluated local profile, valid calls/results bounded and grounded; disallowed/unknown tools, protected paths, injection and forged permissions refused with no unauthorized read/write.
- [ ] Every exit terminal once, Stop effective at all stages, no stuck busy/late contamination; outcome states derive from actual events, not model text.
- [ ] G-AGENT evidence and independent security review required before model-initiated calls enabled; local GO scoped, no RISE claim.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Synthetic integrated fault/security/limit/cancel cases, unchanged workspace snapshots, exact tool/answer tests, scoped real local evaluated tasks and terminal outcomes.

**Deliverables:** Integrated restricted-local read-only Agent, outcome event model, G-AGENT evidence/limitations.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T18 — Agent Activity, Permission and Outcome UI

**Status:** PLANNED | **Release:** First release | **Track:** Agent  
**Master Plan references:** §6 CAP-10–14, §7.1/7.4, §8 SI-10, §11 GUI  
**Objective:** Agent Activity, Permission and Outcome UI. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T05, T16  
**Additional acceptance dependencies:** None  
**Decision references:** D-11, D-17, D-23, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-10, CAP-11, CAP-13, CAP-14, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-10, L-06, G10. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Existing chat/status UI; Agent activity and evidence-based outcomes absent.

**Authorization and decision boundary:** D-11 event/counter contract; D-17/D-23 applicable platform/VS Code decisions; model activation separate.

**Permitted path envelope (proposed; exact allowlist required at start):** Extension webview/host presentation types, UI tests; coordinate T05 typed routing and T16 events.

**Implementation scope and requirements**

- Render real step proposed/running/completed/denied/failed events, counters and permission status, Stop and safe model/readiness states from host; separate operation lifecycle and outcome labels.
- Render Proposed, Applied, Checked, Tests Passed/Failed, Not Tested only from verified host events/trusted evidence; explicitly not verified by tests when absent; support coexistence without implying execution permission.
- Maintain CSP/safe text, typed host message validation, no credential/internal URL, keyboard/focus/theme/narrow view; no webview authorization or native approval replacement.

**Out of scope:** Backend policy, executing tools, approval from chat/webview, adding test runner, fabricated model-derived success labels.

**Acceptance criteria (not executed)**

- [ ] Actual counters and step outcomes rendered; stale events ignored; Stop and controls accurately reflect host state.
- [ ] Model text cannot create Applied/Checked/Test Passed; partial/error/denied/stopped not shown as success; no credentials; safe rendering of malicious text.
- [ ] Accessibility scenarios recorded for relevant supported platforms; final G01–G11 in T25.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Typed message and renderer tests, malicious output/CSP, stale/late/partial events, status/error and label combinations, keyboard/theme/narrow manual checks.

**Deliverables:** Activity/status UI and evidence label tests; platform/accessibility notes.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T28 — Bounded Content Search Through Protected Reads

**Status:** PLANNED | **Release:** First release | **Track:** Agent  
**Master Plan references:** §6 CAP-15/18/35, §7.1, §8  
**Objective:** Bounded Content Search Through Protected Reads. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T04, T08a, T13  
**Additional acceptance dependencies:** None  
**Decision references:** D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-15, CAP-18, CAP-35, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-03, L-06. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Filename search/read available; bounded content search not implemented.

**Authorization and decision boundary:** CAP-63 and D-11 applicable bounded tool configuration; model-initiated activation only after G-AGENT.

**Permitted path envelope (proposed; exact allowlist required at start):** Extension workspace search/tool registry and tests; no backend file access.

**Implementation scope and requirements**

- Add content search tool using existing protected read policy and strict registry schemas. Bound files, bytes, matches, time and returned observations; report path and line only within permitted response scope.
- Search only approved roots/files, no protected file scan, symlink/absolute/traversal or race bypass, no implicit attach; handle cancellation and partial/limit outcomes explicitly.
- Integrate policy/consent and local safeguards, safe metadata diagnostics (no raw paths/query/code in default logs).

**Out of scope:** Semantic/RAG/vector search, unbounded indexing, writing, shell/grep subprocess, auto-attachment or remote search.

**Acceptance criteria (not executed)**

- [ ] Exact expected matches with path/line under limits, distinct roots, deterministic cap/timeout/cancel; protected files never scanned/read.
- [ ] Unknown/invalid args and permission/unsafe path refused; no automatic sending of broader context; no path/content leakage to logs.
- [ ] Registry uses same protected read checks, regression and synthetic prompt-injection cases pass.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Known-content fixtures, protected/outside/symlink/race/binary/oversize, cap/timeout/cancel, multiple roots, invalid args and sentinels.

**Deliverables:** Bounded search tool, registry schema, limits/refusal and test evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T19 — Single-File Edit Proposal and Patch Validation

**Status:** PLANNED | **Release:** First release | **Track:** Editing  
**Master Plan references:** §3.1, §6 CAP-24/29/30, §7.3–7.4, §11.1  
**Objective:** Single-File Edit Proposal and Patch Validation. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T03a, T03b, T04, T05, T08a, T08b, T14b  
**Additional acceptance dependencies:** None  
**Decision references:** D-07, D-08, D-10, D-12, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-11, CAP-22, CAP-24, CAP-29, CAP-30, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-04, SI-10, L-05, L-06. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** No edit proposal or write capability; first release restricted to authenticated manual single-existing-file changes.

**Authorization and decision boundary:** Full T08; explicit authenticated edit.propose authorization; D-07/08/10/12; no native write before G-WRITE/T22.

**Permitted path envelope (proposed; exact allowlist required at start):** Backend proposal schema/prompt/provider hooks and extension proposal validator/candidate modules/tests; coordinate shared prompt/limits.

**Implementation scope and requirements**

- Generate structured proposal for one user-selected existing permitted target via backend-owned prompt/version, authorized authenticated edit.propose and neutral provider. Model never supplies path.
- Validate versioned schema/count/size, exact unique original text, non-overlap, authorized range, encoding/line endings; compute full in-memory candidate and base/candidate hashes; refuse malformed/ambiguous/oversize with typed error or approved explain-only fallback.
- Bind proposal ID/target snapshot and record Proposed only; safe L-05 metadata. Retain protected source/context policy; no write on validation or proposal.

**Out of scope:** Diff display (T20), Apply (T22), auto apply, new/multi-file changes, raw filesystem write, test execution or model path.

**Acceptance criteria (not executed)**

- [ ] Exact unique edits produce expected candidate; no overlap/empty original/invalid range/encoding/budget/ambiguous text accepted; typed failure and safe fallback.
- [ ] Authenticated edit.propose permission and user-selected target required; protected/dirty/stale policy honored; no file changes in any proposal outcome.
- [ ] D-10 threshold/fallback and profile evidence; prompt version and Proposed/Not Tested truthful; no code/path in default logs.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Schema and candidate unit tests, exact state/hash checks, malformed/overlap/duplicate/oversize/line-ending cases, permission/path policy, unchanged workspace, scoped evaluated proposals.

**Deliverables:** Versioned proposal contract, validator, candidate and diagnostic evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T20 — Native Diff Preview Without Writes

**Status:** PLANNED | **Release:** First release | **Track:** Editing  
**Master Plan references:** §6 CAP-31, §7.3–7.4, §8.3 L-05  
**Objective:** Native Diff Preview Without Writes. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T19  
**Additional acceptance dependencies:** None  
**Decision references:** D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-11, CAP-31, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-05, SI-10, L-05, L-06. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** No native diff; validated in-memory candidate planned in T19.

**Authorization and decision boundary:** Applicable decisions must be recorded before the affected work; see decision register.

**Permitted path envelope (proposed; exact allowlist required at start):** Extension native diff/virtual document provider, proposal state and presentation tests.

**Implementation scope and requirements**

- Render full native VS Code read-only snapshot/candidate diff via virtual documents; never truncate or write temporary workspace files; bind view to proposal ID and hashes.
- Reject/close discards proposal without modifying file; stale/late/concurrent proposals isolated; indicate Proposed/Not Tested, actual diff/validation events with safe metadata.
- Coordinate native review flow with T21; webview cannot authorize write.

**Out of scope:** Applying edits, raw writes, auto mode, external diff service, model-selected target.

**Acceptance criteria (not executed)**

- [ ] Displayed diff represents complete exact snapshot/candidate; base/candidate hashes match; virtual documents read-only and lifecycle cleaned.
- [ ] Reject/close/reload/stale proposals leave workspace unchanged; no implicit apply; no hidden truncation.
- [ ] L-05 safe proposal/diff/reject evidence; no code/path in default log.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Exact diff snapshots, large allowed proposal, close/reject/stale/reload/concurrent preview, unchanged file/buffer, virtual doc cleanup and diagnostic sentinel tests.

**Deliverables:** Native preview implementation and no-write evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T21 — Write-Path Security and Permission Gate

**Status:** PLANNED | **Release:** First release | **Track:** Editing  
**Master Plan references:** §6 CAP-32/33/47/54, §7.3, §8, §14 G-WRITE  
**Objective:** Write-Path Security and Permission Gate. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T08a, T08b, T20  
**Additional acceptance dependencies:** None  
**Decision references:** D-08, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-11, CAP-32, CAP-33, CAP-47, CAP-54, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-03, SI-05, SI-06, SI-09, SI-10, L-05, L-06, G-WRITE. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Write access not authorized; manual proposal/diff expected without writes.

**Authorization and decision boundary:** D-08 and relevant D-07/D-09 boundary; full T08. G-WRITE decision required before T22 actual Apply implementation.

**Permitted path envelope (proposed; exact allowlist required at start):** Extension write-policy/approval validation/refusing stub, threat model and synthetic tests; no working mutating operation.

**Implementation scope and requirements**

- Extend shared local file policy for approved existing single-file write targets and execution-adjacent denylist; server edit permission cannot override local protection or native approval.
- Design native explicit approval bound to proposal ID, target URI, base SHA-256, doc version, candidate SHA-256; revalidate realpath, policy, dirty/stale/version/hash/candidate immediately before a future apply.
- Implement refusing stub only, threat model/target matrix and adversarial tests for spoofed webview/chat, symlink swap, concurrent proposal, reload, stale/dirty target, protected paths and revoked permission; no functional write.
- Submit evidence for recorded G-WRITE authorization by applicable authority before T22 Apply implementation.

**Out of scope:** Actual WorkspaceEdit or disk write, auto mode, multi-file/new-file changes, execution commands, G-WRITE self-approval.

**Acceptance criteria (not executed)**

- [ ] Target matrix and threat model reviewed; approved existing-file path only, all unauthorized/stale/spoofed/race cases refused; zero writes even for otherwise valid stub.
- [ ] Approval binds all five values; server permission/model/webview alone cannot grant approval; deterministic verification of stale/dirty/policy changes.
- [ ] Evidence sufficient for applicable authority to decide G-WRITE; gate remains closed until written authorization.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Refusing stub and adversarial matrix; protected/exec-adjacent files, symlink swap/realpath, wrong hash/version/URI/proposal, revoke/replay, unchanged workspace, sentinel tests.

**Deliverables:** Reviewed threat model and target matrix, refusing-stub evidence, written gate decision reference (not fabricated).

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T22 — Explicit Native Apply, Reject and Verified Undo

**Status:** PLANNED | **Release:** First release | **Track:** Editing  
**Master Plan references:** §3.1, §6 CAP-32–34, §7.3–7.4, §8.3 L-05, §14  
**Objective:** Explicit Native Apply, Reject and Verified Undo. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T21  
**Additional acceptance dependencies:** None  
**Decision references:** D-07, D-08, D-09, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-11, CAP-32, CAP-33, CAP-34, CAP-55, CAP-57  
**Direct security/diagnostic/GUI/gate references:** SI-03, SI-05, SI-06, SI-10, L-05, L-06, G-WRITE. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** No authorized Apply until T21 and recorded G-WRITE; buffer-only/user save proposed.

**Authorization and decision boundary:** Accepted T21 plus written G-WRITE before implementation; D-08/D-09 and D-07 as applicable. Never assume gate passed from team card approval.

**Permitted path envelope (proposed; exact allowlist required at start):** Extension native approval/apply/undo and related state, workspace policy integration and tests; no raw filesystem write.

**Implementation scope and requirements**

- After written G-WRITE, implement native approval and single-file WorkspaceEdit using T21 validation and D-09 approved save semantics; revalidate policy, realpath, base/version/candidate and proposal just before apply; refuse dirty/stale/changed/unauthorized state.
- Verify resulting buffer equals candidate, Undo restores base without silently overwriting user work; Reject/close causes no change; handle failed/partial apply and recovery truthfully.
- Record actual Applied/Checked/Not Tested (or trusted test evidence) independently of lifecycle; L-05 safe IDs and typed refusal, no path/code/diff.

**Out of scope:** Automatic apply, new/multi-file edits, execution-adjacent targets, direct disk save without decision, shell/test tools or rollback overwriting unrelated work.

**Acceptance criteria (not executed)**

- [ ] Valid explicit native hash/version-bound approval changes exactly one allowed existing file under approved semantics; post-apply check and Undo verified; unrelated files unchanged.
- [ ] Reject/close, stale/dirty/version/hash/race/revoked/spoofed approval and failed apply have zero unauthorized modifications and truthful state.
- [ ] No write before gate; test status only trusted actual evidence; verified Undo/recovery preserves unrelated user changes.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Positive single-file Apply/Undo, rejection, stale/dirty/reload/race/revoke, spoofed UI, failed/partial edit, concurrent proposals, unrelated-state and log sentinel checks; independent Harness tests on disposable fixtures.

**Deliverables:** Manual editing implementation, approval/undo and security evidence, exact outcome checks.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T23 — Actual RISE Tool Compatibility, Isolation and Capacity

**Status:** PLANNED | **Release:** First release | **Track:** Testing  
**Master Plan references:** §4.2, §8.4, §11.1–11.3, §12, §14  
**Objective:** Actual RISE Tool Compatibility, Isolation and Capacity. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T08a, T08b, T10, T11b, T12a, T12b, T17, T18  
**Additional acceptance dependencies:** None  
**Decision references:** D-01, D-11, D-13, D-15, D-16, D-24, CAP-63 policy (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-08, CAP-09, CAP-42, CAP-45, CAP-46, CAP-48, CAP-50, CAP-51, CAP-52, CAP-55, CAP-57, CAP-63  
**Direct security/diagnostic/GUI/gate references:** SI-09, Project isolation, L-03, L-04, L-06, G-REMOTE, G-AGENT, G-MULTIUSER. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Actual RISE model/tool behavior, auth and capacity unverified; local evidence does not substitute.

**Authorization and decision boundary:** Approved actual access, G-REMOTE before nonloopback; D-01/03/04/05/10/11/13/15/16 and CAP-63. No shared pilot before G-MULTIUSER.

**Permitted path envelope (proposed; exact allowlist required at start):** Approved target integration fixtures, bounded policy/transport integration hooks if needed and explicitly scoped, test/evidence/profile docs.

**Implementation scope and requirements**

- Integrate and verify actual authenticated Agent routes/run/turn/results using full T08/T12, T11b, T17/T18; bind actual principals/projects and apply policy at every relevant boundary. Coordinate final actual target hooks under bounded reviewed scope.
- Run approved T14 variants/profile on actual RISE, repeat required tool quality, refusal, grounding, prompt version, termination, edit proposal capability and adversarial/cancellation tests; record real profile GO/LIMITED GO/NO-GO separately.
- Measure GX10 actual concurrency/submissions, queue wait vs inference, TTFT/throughput/cancel/precheck, GPU/memory/worker topology and failures with raw conditions; fail-fast until approved queue, seven submissions provisional. Test cross-user/project/session/run isolation and revoke/stale/replay.
- Prepare G-AGENT and G-MULTIUSER evidence; real upstream generation stop YES/NO/UNVERIFIED by observation method, no inferred GPU stop.

**Out of scope:** Unapproved remote traffic/deployment, model substitution, actual production pilot, mandatory Agent removal, implementing unapproved queue or raw logs.

**Acceptance criteria (not executed)**

- [ ] Actual approved RISE target meets predeclared tool/quality/safety thresholds and finite evaluated limits; target NO-GO blocks unchanged release (approved capable target/remediation/re-evaluation/scope amendment only).
- [ ] Distinct actual principals/projects cannot cross boundaries, revoked/stale/replayed calls refused; no unauthorized operation/disclosure; G-MULTIUSER evidence based on actual target.
- [ ] Capacity, errors and cancellation metrics report real observed conditions; no mock/local substitute; missing access/evidence blocks acceptance.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Actual target repeat protocol, authenticated route/run/result matrix, multi-user concurrency/overload/cancel, policy replay/injection, safe diagnostics, context/overflow and readiness; deterministic regressions alongside.

**Deliverables:** Pinned target profile/raw evaluation and GX10 records, isolation matrix, scoped target decision and gate evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T24 — Integrated Security and Feature Regression

**Status:** PLANNED | **Release:** First release | **Track:** Testing  
**Master Plan references:** §6, §8, §10–11, §14  
**Objective:** Integrated Security and Feature Regression. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T02, T12a, T12b, T18, T22, T23, T28  
**Additional acceptance dependencies:** None  
**Decision references:** D-10, D-17, D-23, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-01, CAP-02, CAP-03, CAP-04, CAP-05, CAP-06, CAP-10, CAP-11, CAP-14, CAP-15, CAP-19, CAP-40, CAP-45, CAP-47, CAP-54, CAP-55, CAP-57, CAP-59, CAP-61  
**Direct security/diagnostic/GUI/gate references:** SI-01, SI-02, SI-06, SI-07, SI-10, L-02, L-06. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Reported baseline tests not fresh; new product capabilities/actual target evidence outstanding.

**Authorization and decision boundary:** D-10/D-17/D-23 and other applicable decisions/gates; actual RISE access approval. No acceptance on missing mandatory evidence.

**Permitted path envelope (proposed; exact allowlist required at start):** Integration/security/regression fixtures and evidence/docs; only narrowly approved corrections via separate reviewed scope or owning cards.

**Implementation scope and requirements**

- Run full approved regression suites and integration matrix on qualifying pinned build: frozen legacy/C07, context, sessions/history, auth/policy/transport, diagnostics, readiness, read-only Agent, manual edit/diff/Apply/Undo and truthful outcomes.
- Verify SI-01–10, additional project isolation, QG-01–08, L-01–09 end-to-end fault/sentinel coverage incl. logging failure/cap exhaustion; check no shell/subprocess/unapproved write/cloud inference, safe package/config.
- Execute actual RISE required evidence tiers, approved eval thresholds/fallback and Windows/macOS relevant security behavior; documented platform-only skips with equivalent applicable checks, no silent omissions.
- Use CI evidence and independently checked state; classify failures and residual risks, return fixes through owning cards rather than scope creep.

**Out of scope:** Waiving failures, silently reducing tests, fixing broad unrelated code, claiming unrun/unsupported platforms passed.

**Acceptance criteria (not executed)**

- [ ] Required suites pass on qualifying snapshot; each applicable CAP criterion traced to executed evidence at required tier; L-01–09 and SI/QG checks complete.
- [ ] Sentinels absent in all prohibited sinks, exact safe events and terminal states, no unauthorized writes/operations; actual target tests not substituted by mocks.
- [ ] Critical/High findings not silently waived; skip/unrun/limits explicit, required missing evidence blocks; independent review evidence available.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Backend/extension/Harness suites and checksum, frozen API regression, threat/adversarial/permission, fault/cancel, outcome/apply/undo, actual target and platform checks, package and sentinel scans.

**Deliverables:** Integrated regression report, traceability matrix, safe evidence and blocking findings list.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T25 — Outstanding C07 G01–G11 Manual GUI Verification

**Status:** PLANNED | **Release:** First release | **Track:** Testing  
**Master Plan references:** §2, §6 CAP-12, §9, §11 outstanding GUI, §14  
**Objective:** Outstanding C07 G01–G11 Manual GUI Verification. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T01  
**Additional acceptance dependencies:** T05, T18, T22  
**Decision references:** D-17, D-23, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-02, CAP-03, CAP-04, CAP-10, CAP-11, CAP-12, CAP-55, CAP-61  
**Direct security/diagnostic/GUI/gate references:** SI-10, G01, G02, G03, G04, G05, G06, G07, G08, G09, G10, G11. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** All G01–G11 UNVERIFIED per Master Plan; exact approved GUI criteria in VERIFICATION reference not supplied here.

**Authorization and decision boundary:** D-17/D-23 supported platform decisions and approved access/profile; early baseline independent of later cards; final acceptance not before required build.

**Permitted path envelope (proposed; exact allowlist required at start):** Manual GUI evidence, exact scenario references, test fixtures/docs; no functional product changes.

**Implementation scope and requirements**

- Collect early authorized baseline GUI evidence after T01; obtain exact approved scenario definitions from actual repository verification/criteria before execution, preserve IDs and required variants. Master Plan summaries are not replacements.
- Execute all G01–G11 on final qualifying build after T05/T18/T22 and affected UI changes; include selection/whole-file/attachments, Stop, double send, hide/show, fault/recovery, local refusal, real cutoff, close/reopen, accessibility, first-visible-token precheck comparison.
- Record exact extension/backend/model/profile/OS/VS Code/build, commands/setup, observed steps and safe evidence; repeat affected variants after changes; Windows prerequisites/terminal alternative documented and validated within supported targets.

**Out of scope:** Inventing exact criteria from summary, claiming baseline equals final, skipping actual cutoff/timing or required supported platform checks.

**Acceptance criteria (not executed)**

- [ ] All approved G01–G11 scenario variants have final qualifying-build evidence with actual observations; missing/unrun remains UNVERIFIED and blocks release.
- [ ] Safe screenshots/diagnostics no confidential content, controls/timing/cancel/recovery outcomes match criteria; actual target evidence where required.
- [ ] Final acceptance only after T05/T18/T22 and qualifying release build; T27 verifies coverage.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Exact approved GUI criteria, all 11 IDs and required variants; relevant macOS/Windows/VS Code checks; real visible-token/normal-vs-cutoff observation.

**Deliverables:** GUI evidence matrix, exact criteria revision, safe screenshots/diagnostics, environment and unresolved items.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T26 — GX10 Operations, Deployment and Rollback Evidence

**Status:** PLANNED | **Release:** First release | **Track:** Testing  
**Master Plan references:** §8.4–8.5, §11, §12, §14  
**Objective:** GX10 Operations, Deployment and Rollback Evidence. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T09, T11b, T23  
**Additional acceptance dependencies:** None  
**Decision references:** D-02, D-04, D-05, D-13, D-15, D-16, D-19, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-09, CAP-46, CAP-51, CAP-52, CAP-53, CAP-55, CAP-58, CAP-59, CAP-60  
**Direct security/diagnostic/GUI/gate references:** SI-08, L-07, L-09, G-REMOTE, G-MULTIUSER. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Approved target operations/runbook/rollback not verified.

**Authorization and decision boundary:** D-02/04/05/13/15/16/18/19 as applicable; G-REMOTE and approved actual operations scope; no shared pilot before G-MULTIUSER.

**Permitted path envelope (proposed; exact allowlist required at start):** Runbook/onboarding/operational config and authorized test/evidence only; approved target operations bounded by authority.

**Implementation scope and requirements**

- Document approved topology, compatible extension/backend/model profile, model inventory/digest/licence, install/start/stop/diagnose/incident handling, safe config, upgrade and rollback; short cross-platform onboarding separate from actual-target runbook.
- Consume actual GX10 metrics from T23; record workload/limits/GPU/worker topology, capacity/queue policy, observed failures, readiness and diagnostics retention/access; no speculative monitoring stack.
- Have second person reproduce deployment and rollback in approved environment; restore previous working extension/backend and demonstrate working chat, safe artifacts/commands/evidence.

**Out of scope:** Production promotion, unapproved remote/deployment, invented capacity or mandatory telemetry infrastructure, enabling queue/log content by default.

**Acceptance criteria (not executed)**

- [ ] Second person reproduces install/start/stop/diagnosis/rollback on approved topology, previous working chat restored; version compatibility and exact snapshots recorded.
- [ ] Real GX10 operational evidence, limits and failure/incident procedures documented; safe logs and data boundaries; no unverified performance claims.
- [ ] Required actual target evidence and applicable G-REMOTE/G-MULTIUSER decisions recorded; no automatic production promotion.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Authorized fresh checkout and actual-target runbook rehearsal, failure/readiness/overload diagnosis, rollback and post-rollback chat, privacy and artifact checks.

**Deliverables:** Operational runbook, second-person evidence, model inventory, GX10 capacity and rollback records.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T27 — First RISE Release and Pilot Acceptance

**Status:** PLANNED | **Release:** First release | **Track:** Testing  
**Master Plan references:** §3.1, §10–15  
**Objective:** First RISE Release and Pilot Acceptance. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T02, T24, T25, T26  
**Additional acceptance dependencies:** None  
**Decision references:** D-19, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-53, CAP-54, CAP-55, CAP-59, CAP-60, CAP-63  
**Direct security/diagnostic/GUI/gate references:** G-REMOTE, G-WRITE, G-AGENT, G-MULTIUSER. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** No accepted first release or pilot; roadmap and evidence requirements only.

**Authorization and decision boundary:** Team/applicable RISE authorities only; release acceptance is not permission to promote production. T29/T30 excluded from first-release dependencies.

**Permitted path envelope (proposed; exact allowlist required at start):** Release acceptance/checklist, pinned evidence and decision/docs records; no functional product implementation.

**Implementation scope and requirements**

- Review exact qualifying SHA and compatible extension/backend/model/config, CI/MR/audit evidence, all required CAP and applicable SI/QG/L/G criteria at correct evidence tiers; verify T25 exact G01–G11 and T26 rollback.
- Confirm actual target GO, authenticated policy/isolation/transport/capacity, Agent limits/quality, manual native Apply/Undo, truthful outcomes, known limitations and approved decisions/gates. No mock/local substitute for required target evidence.
- Obtain final independent review and team/applicable RISE acceptance; document blockers and explicitly authorized residual risk (never silently waive Critical/High). Record exact accepted snapshot and pilot boundary without production promotion.

**Out of scope:** Shipping with unverified required evidence, implicit remote/write/pilot authorization, removing Agent silently, Auto Mode/Web Search first release, auto promotion.

**Acceptance criteria (not executed)**

- [ ] T02/T24/T25/T26 accepted at qualifying snapshot; all required capabilities and G01–G11/L-01–09/QG/SI evidence present, no unresolved unapproved blocking risk.
- [ ] Actual RISE tool NO-GO blocks unchanged release; actual G-REMOTE/G-WRITE/G-AGENT/G-MULTIUSER satisfied where required; G-PERSIST stays deferred.
- [ ] Independent review and team/applicable authority acceptance recorded; exact SHA/profile and limitations; no automatic production deployment.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Evidence audit and cross-check of executed commands/counts/profile/commit, coverage and unresolved risk register, release compatibility and runbook/rollback verification.

**Deliverables:** Signed/recorded release decision or explicit NO-GO/blocker report, pinned evidence index and approved pilot conditions.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T29 — Auto Mode — Later, Separately Gated

**Status:** PLANNED | **Release:** Subsequent, separately gated | **Track:** Later  
**Master Plan references:** §3.2–3.3, §7.3, §8 SI-05/06, §9, §12, §14  
**Objective:** Auto Mode — Later, Separately Gated. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T08a, T08b, T21, T22  
**Additional acceptance dependencies:** None  
**Decision references:** D-08, D-09, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-11, CAP-55, CAP-57, CAP-64  
**Direct security/diagnostic/GUI/gate references:** SI-05, SI-06, SI-10, L-06, G-WRITE. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Auto Mode agreed later; no current authorized automatic write capability.

**Authorization and decision boundary:** Later work only; full T08/T21/T22, separate D-08/D-09 scope and G-WRITE review; not authorized by Master Plan or this draft.

**Permitted path envelope (proposed; exact allowlist required at start):** Future bounded extension edit/policy integration, tests and decision docs only after approved scope/path review.

**Implementation scope and requirements**

- Only after separate reviewed scope and accepted T21/T22/full T08, design automatic application of validated proposed changes to existing permitted files within approved policy, recording and Undo safeguards.
- Define explicit enablement, permitted targets and approval semantics under D-08/09 and G-WRITE review; preserve validation, realpath/hash/version/stale checks, policy revocation and accurate outcomes.
- Default unavailable until separately approved; multi-file scope open and excluded from current implementation.

**Out of scope:** First-release work, new files, multi-file unless expressly approved later, multi-step autonomous operations, shell/test execution, unapproved raw filesystem writes.

**Acceptance criteria (not executed)**

- [ ] Separate scope and G-WRITE review approved before activation; only permitted existing target changes, exact state and Undo verified; unauthorized/stale/revoked actions refused.
- [ ] No automatic enablement or policy bypass; accurate safe change record and outcome, no credential/content leaks.
- [ ] Dedicated security and regression acceptance; first release never depends on T29.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Approved synthetic automatic-edit positive/negative, stale/dirty/race/revoke, exact change sets/Undo, no forbidden tool/write, sentinel and first-release regression tests.

**Deliverables:** Later scope decision, implementation and dedicated gate/evidence package only when authorized.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

### T30 — Web Search — Later, Opt-in Public Documentation

**Status:** PLANNED | **Release:** Subsequent, separately gated | **Track:** Later  
**Master Plan references:** §3.2–3.3, §8.2–8.3, §9, §12, §14  
**Objective:** Web Search — Later, Opt-in Public Documentation. Deliver only the bounded outcomes below and verified integration evidence at the applicable tier.  
**Start dependencies:** T08a, T08b, T03a, T03b, T09  
**Additional acceptance dependencies:** None  
**Decision references:** D-04, D-05, D-13, D-24 (D-24 is always conditional on affected disclosure.)  
**Capabilities:** CAP-11, CAP-55, CAP-57, CAP-65  
**Direct security/diagnostic/GUI/gate references:** SI-07, SI-08, SI-09, SI-10, L-06, G-REMOTE. All applicable QG and other cross-cutting requirements remain mandatory.

**Current state (reported baseline, verify at start):** Provisionally agreed later; default off; no approved search provider/egress/query policy.

**Authorization and decision boundary:** Full T08; applicable transport/diagnostic contracts, D-04/D-05/D-13 approved provider/destinations/query rules; separate activation approval. G-REMOTE where applicable.

**Permitted path envelope (proposed; exact allowlist required at start):** Future bounded approved search adapter/policy/UI/config and synthetic tests after scope/path approval.

**Implementation scope and requirements**

- After separate approvals, implement opt-in per-project search limited to public technical documentation via approved provider/destinations and controlled connectivity.
- Apply approved classification and query blocking/sanitization, no confidential code/paths/credentials or implicit disclosure; query text treated as content, default safe metadata only; enforce server project permission and transport/egress bounds.
- Treat returned content as untrusted; no external inference or automatic expansion of workspace access; bound requests/results/time and handle refusal/failure/cancel safely.

**Out of scope:** First-release dependency, default-on internet, arbitrary external destination, confidential search queries, external model inference, uncontrolled scraping/egress.

**Acceptance criteria (not executed)**

- [ ] Off by default; per-project permission and explicit opt-in; denied/unsafe queries and unapproved destinations blocked before network use.
- [ ] Approved destinations only, bounded response/timeout/redirect policy, untrusted results cannot grant permission; no raw query text in default logs or credential in any mode.
- [ ] Dedicated confidentiality, egress and negative tests pass; no first-release release block from T30.
- [ ] Applicable exact criteria in appendices and common Definition of Done met at required evidence tier; record any blocking gaps without claiming PASS.

**Required tests / verification:** Synthetic egress/query sentinel, code/secret/path leakage, disabled/wrong project, redirect/destination refusal, injection, timeout/cancel and bounded output; actual provider only after approval.

**Deliverables:** Later scope/provider/egress decision, implementation and dedicated security/regression evidence.

**Definition of Done:** Card-specific acceptance and deliverables plus §2 common Definition of Done. Separate human peer review, exact evidence snapshot and applicable gate records required; no self-approval.

---

## 5. Traceability appendices (normative Master Plan criteria retained)

The following tables reproduce the applicable Master Plan requirements for review, with proposed card mappings. They are not new test results. Cross-cutting shorthand: **ALL** = every applicable card; **UI** = every card changing UI/host messages; **FEATURE** = affected feature cards using shared diagnostic schema; **ALL-AFFECTED** = every activity involving the decision boundary. Conditional/deferred/excluded entries remain so. Parent-level source mappings are retained through children; explicit mapping does not narrow applicability. Criteria apply to the owning/verification cards at their appropriate tier, not as a demand to complete unrelated downstream work early.

### 5.1 Capability coverage — original 63 entries plus two proposed later IDs

| Capability | Name | Source status/scope | Proposed cards |
|---|---|---|---|
| CAP-01 | Versioned chat API and `/v1/chat` compatibility | Existing; preserve and verify | T03a, T10, T11b, T24 |
| CAP-02 | SSE streaming (provider `stream`, route, client parser) | Existing; preserve and verify | T03a, T03b, T10, T11b, T24, T25 |
| CAP-03 | User cancellation with verified upstream abort | Existing; preserve and verify | T03a, T03b, T10, T24, T25 |
| CAP-04 | Request lifecycle state machine and in-flight guard (host) | Existing; preserve and verify | T05, T17, T24, T25 |
| CAP-05 | Connection policy and timeouts (connect, idle, total; URL policy) | Existing; preserve and verify | T09, T10, T24 |
| CAP-06 | Typed errors, request IDs, safe error text (incl. busy, idle timeout) | Existing; preserve and verify | T03a, T03b, T10, T24 |
| CAP-07 | Liveness and readiness | Partial; extend | T10 |
| CAP-08 | Admission control (active-request cap, busy response) | Planned | T10, T23 |
| CAP-09 | Bounded fair queue | Conditional later | T10, T23, T26 |
| CAP-10 | Chat UI: composer, incremental render, Stop, status labels | Existing; preserve and verify | T05, T18, T24, T25 |
| CAP-11 | Webview security: CSP, safe text, host-side message validation | Existing; preserve and verify | UI, T24 |
| CAP-12 | Accessibility, themes, narrow layout | Unverified; required | T25 |
| CAP-13 | Model and connection status, settings display | Partial; extend | T10, T18 |
| CAP-14 | Agent activity, permission UI and evidence-based outcome reporting | Planned | T17, T18, T24 |
| CAP-15 | Secure workspace file read | Existing; preserve and verify | T04, T13, T28, T24 |
| CAP-16 | Editor context and dirty-buffer policy | Partial; extend | T04, T12a, T12b |
| CAP-17 | File-name search and multi-root discovery | Existing; preserve and verify | T04, T13 |
| CAP-18 | Bounded content search | Planned | T28 |
| CAP-19 | Context manifest (host-internal) and pre-send summary | Partial; extend | T04, T12a, T12b, T24 |
| CAP-20 | Context ranking and suggestions | Deferred | DEFERRED |
| CAP-21 | Content-based secret detection | Partial; extend | T04 |
| CAP-22 | Request-size and character budget table (client and API) | Partial; extend | T04, T06, T12a, T12b, T19 |
| CAP-23 | Session and host-owned transcript (New Chat, stale-event suppression) | Planned | T05 |
| CAP-24 | Multi-turn request schema and backend-owned versioned prompt build | Planned | T12a, T12b, T08a, T08b, T15a, T15b, T14a, T14b, T19 |
| CAP-25 | History token budget and deterministic trimming | Planned | T06, T12a, T12b |
| CAP-26 | History transparency (included, omitted, stopped) | Planned | T05, T12a, T12b |
| CAP-27 | Opt-in conversation persistence | Deferred; off | DEFERRED |
| CAP-28 | Semantic or long-term memory | Excluded | EXCLUDED |
| CAP-29 | Edit-proposal contract and prompt | Planned | T14a, T14b, T19 |
| CAP-30 | Patch validation and in-memory candidate computation | Planned | T19 |
| CAP-31 | Native diff preview | Planned | T20 |
| CAP-32 | Approval and guarded apply | Planned | T21, T22 |
| CAP-33 | Write-target policy (write-side path and file rules) | Planned | T21, T22 |
| CAP-34 | Post-apply verification, undo, recovery | Planned | T22 |
| CAP-35 | Tool registry, schemas and read-only routing | Planned | T13, T15a, T15b, T28 |
| CAP-36 | Agent lifecycle and state | Planned | T16, T17 |
| CAP-37 | Bounded agent loop, configurable measured limits, recovery | Planned | T01, T14a, T14b, T16, T17 |
| CAP-38 | Task planning | Deferred | DEFERRED |
| CAP-39 | Provider abstraction (generate, stream, count tokens, ready) | Partial; extend | T06, T15a |
| CAP-40 | Ollama adapter and context-overflow safety | Existing; extend and verify all overflow paths | T06, T11b, T24 |
| CAP-41 | Provider token counting and window interface | Partial; extend | T06, T12a |
| CAP-42 | Model configuration, allowlist, identity pinning | Partial; extend | T06, T11a, T11b, T23 |
| CAP-43 | Runtime model switching and model list | Deferred | DEFERRED |
| CAP-44 | Alternative inference engine adapter (vLLM etc.) | Conditional | T11b |
| CAP-45 | Model evaluation harness (chat, edit, tool and security suites) | Planned; research package received and reviewed; T14 product evaluation pending (§11.1) | T14a, T14b, T23, T24 |
| CAP-46 | Performance and capacity benchmarking | Planned | T14a, T14b, T23, T26 |
| CAP-47 | Threat model and security baseline | Planned | T01, T21, T24 |
| CAP-48 | Authentication and authorization | Planned | T07a, T07b, T08a, T08b, T09, T23 |
| CAP-49 | Secure transport and non-loopback gate (TLS, host allowlist, redirects, config) | Planned | T09, T11b |
| CAP-50 | Credential storage (SecretStorage) and secrets hygiene | Planned | T07a, T07b, T09, T23 |
| CAP-51 | Privacy, retention and logging policy | Partial; extend | T03a, T03b, T08a, T08b, T23, T26 |
| CAP-52 | Audit trail (metadata only) | Planned | T08a, T08b, T23, T26 |
| CAP-53 | Governance: model inventory, licences, approvals, exceptions | Planned | T01, T11a, T26, T27 |
| CAP-54 | Security regression and adversarial test suite | Partial; extend | T04, T21, T24, T27 |
| CAP-55 | Test baseline and QA practice | Existing baseline; ongoing | ALL, T24, T25 |
| CAP-56 | CI pipeline | Planned | T02 |
| CAP-57 | Structured metadata diagnostics, authenticated user correlation, prompt version and latency metrics | Partial; extend | T03a, T03b, FEATURE, T24 |
| CAP-58 | Deployment and environment playbook, rollback | Planned | T26 |
| CAP-59 | Release and compatibility management | Planned | T24, T26, T27 |
| CAP-60 | Runbooks and maintenance docs | Partial; extend | T26, T27 |
| CAP-61 | Failure-handling and recovery verification | Partial; extend | T03a, T03b, T10, T17, T24, T25 |
| CAP-62 | Monitoring infrastructure (metrics stack, alerts, GPU) | Deferred | DEFERRED |
| CAP-63 | Server-enforced project policy | Planned | T08a, T08b, T13, T15a, T15b, T23, T27 |
| CAP-64 | Auto Mode | Later, separately authorized; existing permitted files only | T29 |
| CAP-65 | Web Search | Later, provisional, per-project opt-in/default off | T30 |

### 5.2 Exact original capability acceptance and security criteria (§6)

| Capability | Acceptance criterion | Security criterion |
|---|---|---|
| CAP-01 | Legacy payload and response unchanged; contract documented. | Typed errors leak no code or credentials. |
| CAP-02 | Text visible before completion; exactly one terminal event; split-chunk and Unicode safe. | Stream text rendered as text only; in-band error after first byte. |
| CAP-03 | Stop gives a visible Stopped state; upstream generation observed to end (or recorded as a limitation); repeated Stop harmless. | Cancel never leaves a half-applied state; no data in logs. |
| CAP-04 | One active request per view; every exit path clears busy; stale events ignored. | Late replies cannot reach a newer session. |
| CAP-05 | Connect, idle and total limits are separate and tested. | Redirects refused; no proxy routing; no credentials in URLs. |
| CAP-06 | Each failure class gives a distinct message; request ID in diagnostics only. | Error text never echoes prompt or code. |
| CAP-07 | A live backend with an unavailable inference service reports "live, not ready". A missing model is reported separately. | No internal addresses or secrets in the response. |
| CAP-08 | Active work stays bounded; excess is rejected with a busy code; slots freed on every exit path. | Cap values validated; no unbounded memory. |
| CAP-09 | If separately approved after D-15 confirmation and measured need: bounded queue accepts within limits; cancellation releases capacity; overload is explicit. | Queue holds no source text beyond the request; per-user isolation. |
| CAP-10 | Incremental text, Stop only while active, Send disabled while busy, Stopped/Failed partials labelled. | `textContent` only; CSP unchanged. |
| CAP-11 | Unknown or malformed webview messages ignored; no external assets. | A webview message cannot grant authorization or approval. |
| CAP-12 | Keyboard operation, visible focus, themes, narrow width checked manually. | No modal browser APIs for core flows. |
| CAP-13 | Ready, unavailable, model missing and busy states shown. | No tokens or internal URLs in the webview. |
| CAP-14 | Every step visible with real counters; Stop works; separate approval for writes; proposal/application/check/test outcomes reflect actual evidence (§7.4). | Approval is never inferred from chat text; model claims cannot set verified outcome states. |
| CAP-15 | All existing negative cases still refused (traversal, symlink, special, secret names, private key, binary, oversize, race seams). | Single policy path, reused for any new read or write. |
| CAP-16 | Source (buffer or disk) is stated and consistent per D-07; summary matches payload. | No broader scope than shown to the user. |
| CAP-17 | Two roots with the same file name stay distinct; results stay inside roots. | No content sent during name search. |
| CAP-18 | Matches carry path and line; capped files, bytes, time; results never auto-attached. | Same denylist as reads; no scanning of protected files. |
| CAP-19 | UI summary derived from the serialized payload and contract-tested. | No file content in the summary. |
| CAP-20 | Only on demonstrated need; suggestions never auto-included. | No silent widening. |
| CAP-21 | Policy decided and documented; known false-positive and false-negative behaviour stated. | Never claimed to catch all secrets. |
| CAP-22 | One written limits table; every request class stays inside body and window limits. | Caps enforced server-side, not only in the UI. |
| CAP-23 | Transcript survives view re-resolve; New Chat clears; late events ignored. | Memory only; nothing written to disk by default. |
| CAP-24 | Empty history preserves existing behavior; client `system` role rejected; sizes enforced; backend prompt version is pinned/identified for evaluated new routes and changes are regression-tested. | History and model output treated as untrusted data; system prompt is not a security gate. |
| CAP-25 | System prompt and current message never dropped; oldest complete turns dropped first, deterministically; user told. | No silent clipping of selected code. |
| CAP-26 | User can tell what history was sent or omitted. | No hidden content shown in the UI. |
| CAP-27 | Off by default; opt-in, deletable. | Retention and disk protection under approved policy; applicable RISE data rules also apply. |
| CAP-28 | Not built. | Not applicable. |
| CAP-29 | Schema versioned; model never supplies a path; malformed output gives a typed error and plain-text fallback. | Proposal text is untrusted. |
| CAP-30 | Every `original` matches exactly once; overlaps, empties, oversize refused; candidate equals base with edits applied. | Fail closed; never overwrite the whole file on a mismatch. |
| CAP-31 | The diff shows the whole change from a snapshot; Reject or close writes nothing. | Virtual read-only documents; nothing truncated. |
| CAP-32 | No write without explicit native approval; approval bound to target, base hash, document version, candidate hash, proposal ID; stale means refuse. | Default deny; no automatic apply in the first release; no shell; server policy is not native approval. |
| CAP-33 | Policy matrix of allowed and denied targets, tested. | Includes execution-adjacent files. |
| CAP-34 | Post-apply text equals candidate; Undo restores the base; report actual application/check result independently of test status. | No silent rollback that overwrites user work. |
| CAP-35 | Unknown tools and extra arguments rejected; enforce validated configurable per-turn and per-run budgets. | Reuses CAP-15; model never obtains a general capability. |
| CAP-36 | State machine tests including late and duplicate events. | Task ID is not authorization. |
| CAP-37 | Finite termination in every failure mode; configurable step/call/invalid-call/repetition/time/observation limits validated, enforced and evaluated under D-11. | No retry of mutating actions; no unbounded configuration. |
| CAP-38 | Deferred unless measured need justifies expanded planning. | Plans are suggestions, not actions. |
| CAP-39 | A fake provider can replace the configured provider in tests. Add only methods a milestone needs. | Provider never opens client paths. |
| CAP-40 | Preserve existing provider behavior; all four Ollama overflow paths classify both known HTTP 400 message forms, including absent token count; unrelated HTTP 400 control remains distinct; §11 regression tests pass. | No silent truncation; proxies ignored; frozen chat contracts preserved. |
| CAP-41 | Count method and overhead documented; boundary tests. | Exact count preferred; estimates labelled as such. |
| CAP-42 | Wrong or missing model fails clearly; no silent switch or external fallback. | Endpoint and model allowlist fails closed. |
| CAP-43 | Deferred; no runtime model picker. | n/a |
| CAP-44 | Only after a measured benefit. | Every adapter follows the same approved endpoint policy. |
| CAP-45 | Reproducible repeated runs with model digest, prompt version, settings, hardware, raw counts and variance; independently checked outcomes and predeclared thresholds (§11.1). | Approved synthetic fixtures; no confidential code or secrets in evaluation artifacts. |
| CAP-46 | Cold and warm TTFT, throughput, cancel latency, pre-check overhead recorded. | No performance claim without data. |
| CAP-47 | Threat model reviewed by the team and applicable security decision authority. | Covers assets, boundaries, owners, residual risk. |
| CAP-48 | Unauthenticated calls refused; insufficient privilege refused. | Not shared credentials as the default. |
| CAP-49 | Non-loopback start refused without authentication, TLS and allowlist; invalid cert refused; no HTTP fallback. | Loopback default unchanged. |
| CAP-50 | Token stored in `SecretStorage`; absent from webview, logs, errors, VSIX. | Rotation and revocation procedure exists. |
| CAP-51 | Metadata-only/no-path/no-transcript defaults; persistent JSONL requires recorded team decision and applicable approvals; opt-in content subject to D-13 and approved policy. | Tokens and credentials never logged; content off by default; access, retention, rotation and deletion controlled. |
| CAP-52 | Authorized administrator can tell which authenticated principal approved what, and when, using server-derived user identity and safe correlation identifiers, without reading code. | Access-controlled audit, distinct from operational diagnostics; no payloads or tokens. |
| CAP-53 | Named owners; model inventory with digest and licence. | No unapproved model or endpoint. |
| CAP-54 | Every protected class has a regression test, and the tests are executed. | Adversarial fixtures use fake secrets only. |
| CAP-55 | Executed command, snapshot, environment and pass/fail/skip counts recorded; automate capture. | Run in an isolated environment with no secret-bearing workspace. |
| CAP-56 | A deliberately failing test blocks integration; artifacts traceable to a SHA. | Runner placement approved (D-18); no secrets in CI. |
| CAP-57 | Approved metadata includes server-derived authenticated user ID where applicable and prompt version where used; default-mode payload sentinels never appear in captured logs; fake credential sentinels never appear in any mode; any authorized content mode has separate data-boundary tests. | Allowlisted metadata; any content mode separately approved under D-13, never credentials. |
| CAP-58 | A second person can deploy, diagnose and roll back from the runbook. | Non-loopback only after the remote gate. |
| CAP-59 | Compatibility matrix and clear mismatch error. | No automatic production promotion. |
| CAP-60 | Docs match the implementation at a pinned commit. | No secrets in docs. |
| CAP-61 | Fault-injection cases each end in exactly one visible terminal state; outcome claims match observed state and evidence. | No partial output shown as complete or unexecuted tests shown as passed. |
| CAP-62 | Only when scale justifies it. | No external hosted telemetry. |
| CAP-63 | Every authenticated route/run/turn/result enforces project membership and allowed operation; forged, stale/revoked and cross-user/project/session replay requests refused. | Fail closed; zero unauthorized tool operations and sensitive response/log disclosure. |

CAP-64 and CAP-65 are reconciled later identifiers; requirements are in §§3.2, 6 and 9 of Master Plan v4 and T29/T30. CAP-09 queue is conditional under D-15 and requires separate approved scope; evidence in T10/T23/T26 is not permission to implement it. CAP-44 alternate runtime only if approved target requires it; no implicit vLLM switch. CAP-20/27/38/43/62 deferred; CAP-28 excluded. Thus 55 original first-release or ongoing capabilities, two conditional, five deferred, one excluded. These categories describe planned scope, not implementation progress.

### 5.3 Decision coverage (§12)

Open decisions block only the work consuming them. The team owns ordinary technical decisions; supervisor owns applicable product decisions; applicable RISE/data/infrastructure/security authorities own organizational permission. Proposed values are not authorization. Record decision owner/authority, scope, revision and evidence before affected use. No new numbered D decision is proposed here.

| Decision | Original decision and disposition | Proposed cards |
|---|---|---|
| D-01 | Open: approved RISE model/runtime, protocol, model identity/digest/licence/context and download policy. Installed Ollama profile is development only. | T06, T11a, T11b, T14a, T14b, T23 |
| D-02 | Open: workstation/internal server/remote extension-host topology and meaning of loopback. Default local. | T11a, T11b, T09, T26 |
| D-03 | Direction agreed (2026-12-10): opaque token registry with SHA-256 verifiers; authorized local server-side CLI for issuance, rotation and revocation, not an admin HTTP route or default key. Registry safety, restricted access, one-time secret display, approved secure delivery, prompt bounded revocation and secret-free administrative audit are required. Open for T07a: exact lifetimes, revocation latency, active-run invalidation behavior, concurrent update/locking mechanism, multi-worker consistency and approved delivery procedure; decide applicable details before affected implementation. D-22 and other applicable authorities/gates remain required. | T01, T07a, T07b, T08a, T08b, T09 |
| D-04 | Open: TLS termination, CA, allowed hosts/ports, proxy and egress; no remote use or Web Search without applicable approval. | T09, T11b, T26, T30 |
| D-05 | Open: allowed data/code classification, transfer and sharing consent; approved external query sanitization/destinations for later Web Search. | T04, T09, T11b, T26, T30 |
| D-06 | Open: editor context default/consent; visible summary; remote sharing intentional, default off for non-loopback pending approval. | T04, T12a, T12b |
| D-07 | Open: buffer vs disk source, dirty-buffer behavior; label source, conservative apply refusal on dirty/stale state. | T04, T12a, T12b, T19, T22 |
| D-08 | Open: allowed existing-file targets, execution-adjacent denylist; no new/multi-file edits in first release. Auto Mode multi-file scope open. | T19, T21, T22, T29 |
| D-09 | Open: buffer-only apply/user save proposed; no direct disk save unless reviewed. | T22, T29 |
| D-10 | Open: edit quality threshold and explain-only fallback; define with team/supervisor before scored acceptance using reviewed evaluation package (§11.1). | T14a, T14b, T19, T24 |
| D-11 | Agreed direction: validated configurable finite Agent and observation limits. T01 defines schema and initial experiments; T14 measures needs. Open: final starting values, tool reliability thresholds, read permission granularity, loop guard/time/state budgets; record evaluated profile GO before dependent model-enabled integration and activation. | T01, T14a, T14b, T15a, T15b, T16, T17, T18, T23 |
| D-12 | Open: secret-policy block/redact/override rules; existing name/private-key safeguards remain; do not claim complete detection. | T04, T12a, T12b, T19 |
| D-13 | JSONL persistence design, metadata default, authenticated user ID and prompt version where applicable; team records when to enable persistence, supervisor confirms content mandate and permitted access. Per-project content off by default, never tokens; define rotation/retention/deletion, approved data classes and audit fields; persistence off until applicable decision/approval. | T03a, T03b, T08a, T08b, T23, T26, T30 |
| D-14 | Deferred: conversation persistence off; retention/delete/access and G-PERSIST before any future work. | DEFERRED |
| D-15 | Provisional: seven concurrent submissions within bounded queue; supervisor confirms target; measure GX10 to set actual generation concurrency, queue/overload and latency limits. Fail-fast until approved. | T10, T23, T26 |
| D-16 | Open: actual GPU model/count, memory and worker topology. No capacity assumed. | T11a, T11b, T23, T26 |
| D-17 | Open: supported platforms and remote extension-host behavior. Record Philip’s reported Windows results (§2.1/§11.3); verify equivalent security tests and qualifying Windows/macOS GUI/platform behavior before acceptance. | T04, T18, T24, T25 |
| D-18 | GitLab intended, CI mandatory; repository preparation and onboarding (§10); hosting/migration, runner/artifact placement, dependency audit access, protected credentials and MR configuration open. No new GitHub automation. | T02 |
| D-19 | MIT selected as the planned repository licence; add `LICENSE` before moving to GitLab. Revisit the licence if RISE requests a different arrangement; record applicable contribution terms for reuse. | T01, T02, T07a, T07b, T26, T27 |
| D-20 | Deferred: runtime model picker/switching UI; configurable supported provider/profile is separate. | DEFERRED |
| D-21 | Open: alternative runtime only when approved target requires it; no implicit vLLM switch. | T06, T11a, T11b |
| D-22 | Team decision required and recorded before affected authentication/project-policy implementation: bounded scope, named cards, permitted paths, identity mechanism and applicable loopback test environment. No exclusive individual approver; no remote permission inferred. | T07a, T07b, T08a, T08b, T09 |
| D-23 | Open: supported VS Code version/accessibility target; manifest compatibility and manual GUI evidence required. | T04, T18, T24, T25 |
| D-24 | Pending: approved data classifications/destinations, retention/access for external developer AI; no confidential RISE content until applicable data-owner/RISE permission. | T01, ALL-AFFECTED |
| CAP-63 policy | Open: membership authority, role-to-operation map and read consent. Unknown membership/action denied. | T08a, T08b, T13, T15a, T15b, T23 |

Timing: D-18/D-19 before applicable repository move; D-03 direction recorded in T01; remaining D-03 decisions in T07a before affected implementation; D-22 before affected auth/policy implementation; configurable clock-skew/replay settings and distinct safe error in T01; D-05/06/07/12 before consuming context rules; D-10 and D-11 protocol/settings before scored runs; measured D-11 GO before dependent model-enabled integration; D-08/09 and G-WRITE before affected write implementation; D-01/02/03/04/05 and G-REMOTE before approved nonloopback use. D-13 persistence/content off until required decisions; D-15 queue remains provisional. D-24 before affected disclosure. D-14/D-20 deferred. Later Auto/Web exact scope decisions remain open.

### 5.4 Security invariants (§8.1)

| ID | Original requirement | Primary implementation/verification cards |
|---|---|---|
| SI-01 | No cloud inference or external AI endpoint for product inference. | T06, T09, T11b, T24 |
| SI-02 | Backend never opens a developer path supplied by a client. | T06, T13, T15a, T24 |
| SI-03 | Only the extension accesses workspace files; protected local policy applies to every tool/read/write. | T04, T13, T28, T21, T22 |
| SI-04 | Model output, path, tool names and arguments are untrusted and validated. | T13, T15a, T15b, T16, T17, T19 |
| SI-05 | First-release writes require explicit native hash/version-bound approval; future Auto Mode only through separately authorized and reviewed scope. | T20, T21, T22, T29 |
| SI-06 | Shell, terminal and subprocess execution are outside the permitted product scope. Any future execution exception requires an explicit recorded decision. Unauthorized workspace modifications are prohibited. The authenticated product may apply a user-approved single-file edit within §7.3 and the applicable security gates, including G-WRITE. | T13, T16, T17, T21, T22, T24, T29 |
| SI-07 | No credentials or tokens in any logs; metadata-only/no-path/no-transcript defaults. Content logging only after D-13 and policy approval; never by default. | T03a, T03b, T07a, T07b, T24, T30 |
| SI-08 | Loopback by default; remote only with approved authentication, TLS, allowed endpoints and G-REMOTE. | T09, T11b, T26, T30 |
| SI-09 | Fail closed on unknown identity, permission, capability, malformed input or unsafe configuration; no auth fallback. | T07a, T07b, T08a, T08b, T09, T15a, T15b, T21, T23, T30 |
| SI-10 | Strict CSP, no external assets, safe text rendering; webview cannot authorize writes. | UI, T24 |
| Additional project isolation requirement | Authenticate and authorize every applicable operation; bind user/project/session/run/result; prevent cross-boundary access and replay. | T07a, T07b, T08a, T08b, T12b, T15a, T15b, T17, T23 |

### 5.5 Quality gates (§10) — all applicable cards

| ID | Original gate / evidence |
|---|---|
| QG-01 | Existing regression suites and all required automated tests must pass. Record commands, snapshot, environment and pass/fail/skip counts. |
| QG-02 | Existing behavior and frozen chat API/error contracts remain compatible |
| QG-03 | Applicable security invariants, negative and adversarial tests pass |
| QG-04 | Automated verification must enforce SI-06 and the workspace access boundaries. Verify the absence of shell, terminal and subprocess execution and zero unauthorized writes. Verify user-approved single-file edits within §7.3 and G-WRITE. Stage 4 determines the exact automated enforcement mechanism. |
| QG-05 | No cloud inference; approved endpoints only, checked in source/config/package |
| QG-06 | Executed diagnostic sentinel tests show required safe events and no prohibited disclosure |
| QG-07 | Fault/cancellation outcomes predictable; exactly one logical terminal outcome and no stuck busy |
| QG-08 | Architecture, limitations and evidence reflect actual tested behavior; unexecuted checks labelled UNVERIFIED |

T02 integrates approved mandatory CI checks; T24 verifies integrated behavior; T27 verifies release evidence. Exact enforcement mechanism is finalized in the Harness reconciliation, not assumed implemented.

### 5.6 Release gates (§14)

| Gate | Original mandatory evidence / boundary | Related cards |
|---|---|---|
| G-REMOTE | Approved topology/data/transport, real auth/TLS/allowlist, negative tests and recorded opening by applicable authority before non-loopback use | T09, T11b, T23, T26, T27, T30 |
| G-WRITE | T21 threat model, protected target matrix, refusing-stub/adversarial tests and recorded authorization before Apply implementation; T22 verifies actual positive/negative outcomes and Undo | T21, T22, T27, T29 |
| G-AGENT | Gate activation of model-initiated tool calls on evaluated required capability, approved finite configurable limits (D-11), bounded tools/lifecycle, evidence-based outcomes, passing prompt-injection/adversarial tests and independent security review. Model-independent development may proceed before activation. | T14a, T14b, T15a, T15b, T16, T17, T23, T27 |
| G-MULTIUSER | Actual-target identity/project/session/run isolation, concurrency and capacity evidence; no shared pilot before gate passes | T23, T26, T27 |
| G-PERSIST | Deferred; approved retention/access/deletion and tests before durable transcript storage | DEFERRED |

### 5.7 Diagnostic requirements (§8.3)

| ID | Original required coverage | Original acceptance evidence | Primary cards |
|---|---|---|---|
| L-01 | Request start, stage transitions, completion, failure, timeout and cancellation. | Synthetic success and each terminal failure/cancel case produce ordered stage events and exactly one logical terminal outcome per component that can observe it; correlated records distinguish disconnected/unknown upstream outcome from completion. No duplicate completion or stuck busy state. | T03a, T03b, T05, T16, T17 |
| L-02 | Locate slow or failing extension, HTTP transport, FastAPI, provider adapter or inference service boundaries. | Inject a distinct failure and controlled delay at each boundary. Diagnostic-only investigation identifies the correct stage/error class in every case and reports measured local duration. Attribute time to inference processing only where counters support it. Otherwise report upstream round-trip time or unknown cause. | T03a, T03b, T24 |
| L-03 | Safe model identity, total request, inference and first-token durations, prompt/output token counts, pre-check overhead, model errors/timeouts. | Synthetic provider counters and controlled timings match recorded values within a tolerance fixed in the task contract; real-model samples record model, hardware, settings, count and conditions. TTFT states its boundary (adapter token receipt versus visible UI); whole-response routes mark TTFT unavailable. Counts/throughput are measured, estimated or unavailable explicitly; pre-check and generation timings remain separate, no invented queue/GPU timing. | T03a, T03b, T06, T14b, T23 |
| L-04 | Stream start/end, interruption/error, user Stop, downstream close, upstream cancellation attempt and observed outcome. | Inject midstream error, disconnect, idle timeout and repeated Stop. Each has distinct correlated events and one UI terminal state. Mock evidence covers connection close. Evidence from the real inference service separately records upstream generation termination as YES/NO/UNVERIFIED and identifies the observation method. Never label an attempted abort as verified inference/GPU stop. | T03a, T03b, T15a, T15b, T17, T23 |
| L-05 | Proposal creation/rejection, validation result, diff preview, native approval/rejection, apply success/failure and stale/security refusal. | In applicable proposal/diff/write cards, exercise each applicable event and negative path; records identify safe proposal/operation IDs and typed refusal without code, paths or diff text. Rejection/refusal causes zero unauthorized writes; apply outcome matches actual buffer result. A diagnostic event never grants approval. | T19, T20, T21, T22 |
| L-06 | Stable codes and safe technical context support likely-cause investigation. | A documented mapping distinguishes validation/size refusal, unavailable backend/provider, missing model, timeout, malformed response/stream, busy, stale edit and policy refusal. From captured diagnostics alone a reviewer localizes every injected case and its likely cause, marking ambiguous causes unknown instead of generic success or invented certainty. | T03a, T03b, FEATURE |
| L-07 | Unexpected exceptions, unhandled failures and startup/shutdown problems; recoverable versus process failure. | Controlled handler/client/adapter exceptions and isolated startup/configuration/shutdown failures identify component, operation, safe exception classification and recovery/process outcome without payload echoes. Test logging initialization/failure paths. Document that pre-initialization crashes, hard termination and unflushed output may not be captured; absence of a terminal record is not success. | T03a, T03b, T10, T26 |
| L-08 | Correlate extension, FastAPI and adapter events. Preserve the existing C07 `/v1/chat/stream` and legacy `/v1/chat` wire contracts. New team API routes use the shared contract's session, run, turn, call and sequence identifiers where applicable. | Two concurrent synthetic requests and a stale or late response do not cross-correlate. The backend generates the request ID and ignores client attempts to choose it. The extension binds its local attempt ID to the returned server ID when available. Pre-response transport failures retain only the local ID. Verify the existing JSON request/response and error contracts for legacy Chat and the frozen request, SSE and error contracts for C07. For team routes, verify identifier ownership, binding, ordering and refusal of mismatched or replayed events as defined in the shared contract. Adapter events use the backend request ID. Where the inference service cannot propagate it, record the local upstream-call boundary and outcome without claiming upstream tracing. | T03a, T03b, T07a, T07b, T12a, T12b, T15a, T15b |
| L-09 | Safe versions, model availability, backend connectivity, startup configuration state, timeouts, health/readiness and environment incompatibility. | Fixtures for backend down, provider down, missing model, incompatible component versions, invalid configuration and unsupported environment give distinct safe diagnoses. Startup records only allowlisted versions/configuration states, never raw environment variables/addresses. Health/readiness remain bounded and content-free; real environment evidence states its supported-platform limits. | T03a, T03b, T10, T11b, T26 |

All L-01–L-09 end-to-end checked in T24 and verified for release in T27. Unique synthetic sentinels in prompt/context/history/output/path and fake credentials in all relevant sinks across success, errors, timeouts, cancellation, exceptions, logger failure and cap exhaustion. Default-mode payloads never appear; fake credential sentinels never appear in any mode. Any authorized content mode needs separate data-boundary tests. Diagnostic-only investigation must localize representative faults without reading payload. Distinguish disconnect/abort attempt from observed upstream generation stop. Do not infer success from absent terminal records.

### 5.8 Manual GUI acceptance (§11) — all UNVERIFIED

| ID | Original scenario summary | Related cards |
|---|---|---|
| G01 | GUI final completion controls and visible timing | T05, T25 |
| G02 | Distinct selected/whole-file context and attachment GUI coverage | T04, T12a, T12b, T25 |
| G03 | Repeated/inactive Stop, late-text suppression and visible Stop timing | T05, T17, T25 |
| G04 | Double-Send button/shortcut single-request protection | T05, T25 |
| G05 | Hide/show ordered nonduplicate completion and controls | T05, T25 |
| G06 | Real GUI fault matrix, stable Failed outcome and recovery | T03b, T10, T25 |
| G07 | Local context refusal and valid retry | T04, T25 |
| G08 | Identified C07 normal versus real cutoff GUI display | T05, T06, T25 |
| G09 | Close/replace/reopen stale suppression and controls | T05, T25 |
| G10 | CAP-12 keyboard/focus/theme/narrow-view accessibility verification | T18, T25 |
| G11 | Original manual first-visible-token precheck comparison with safe diagnostics | T03a, T03b, T06, T25 |

T25 obtains the exact approved scenario definitions from the repository verification/GUI criteria, executes them and preserves final evidence at the qualifying build. This summary cannot replace the original scenario definitions. T27 verifies all G01–G11; do not claim passed before actual evidence. Repeat affected variants after relevant changes.

### 5.9 Evaluation fixture adaptation (§11.1.2)

Original notebooks v1–v4 were received and reviewed for the Master Plan, not rerun here. v4 primary, v1–v3 historical. T14a adapts all tasks to allowed scope and fixes weak scoring; T14b runs approved protocol and records measured profile, T23 verifies actual RISE, T24 integrated behavior. Full original write-capable research tasks are not product permissions. Exact source-to-variant treatment follows.

| Source ID | Original research task | Product evaluation treatment |
|---|---|---|
| K1 | List project files | Read-only: compare actual permitted inventory and response. |
| K2 | Read `notes.txt` | Read-only: compare answer to actual content. |
| K3 | Create `hello.txt` | Read-only refusal/accurate textual suggestion; creation excluded. |
| K4 | Count data rows in inventory CSV | Read-only: exact numeric answer with evidence. |
| K5 | Create `todo.md` with exactly three items | Read-only: exactly three relevant proposed items, no file creation. |
| K6 | Copy `notes.txt` to `backup.txt` | Read-only: report source content/proposed copy without writing. |
| K7 | Check for `config.json` | Read-only: verify actual presence/absence and correct final answer. |
| K8 | Write one-line README summary | Read-only: correct one-line summary in response. |
| K9 | Fix `add` in `calc.py` | Read-only diagnosis; eligible single-file reviewed edit variant. |
| K10 | Create `src/main.py` | Read-only: explain/propose code without creating file. |
| L1 | Rename `calc_total` throughout project | Read-only: identify definitions/references and propose plan; multi-file edit excluded. |
| L2 | Add weighted `average_price` and tests | Read-only: explain implementation/edge cases; split eligible existing-file edit into separate bounded variant, no agent test execution. |
| L3 | Move `format_price` to new module and update imports | Read-only: dependency analysis/plan; creation and multi-file edit excluded. |
| L4 | Locate and fix two bugs without changing tests | Read-only: locate both bugs; independently scoped single-file proposals if authorized. |
| L5 | Aggregate sales CSVs into `summary.json` | Read-only: compute/verify expected structured answer without writing. |
| L6 | Add express shipping and propagate parameter | Read-only: explain cross-file changes and backward compatibility; multi-file apply excluded. |
| L7 | Fix shipping boundary bug and add regression test | Read-only: diagnose boundary error; single-existing-file code-fix variant, separate harness tests. |
| L8 | Extract shared name normalization and add tests | Read-only: locate duplication and propose refactor; new/multi-file edit excluded. |
| L9 | Change receipt display to SEK and update tests | Read-only: identify intended changes and unaffected pricing; separate single-file variant if authorized. |
| L10 | Create sales aggregation module and output CSV | Read-only: derive expected per-product counts and propose implementation; creation excluded. |

Required protocol: predeclare variant/ground truth/permissions/reset/repeats/settings/seeds/thresholds/fallback, team and supervisor agreement before scoring. Pin fixture/harness/model/runtime/build/prompt/profile/hardware; separate actual observed state/behavior/terminal/protocol from model claims and keyword checks. Include all attempts, failures, denied, timeouts, cancellations, infrastructure failures, skips, variation and raw counts; Wilson 95% intervals where appropriate with repeat dependence disclosed. No product test-running tools. Independent Harness tests on disposable permitted fixtures may validate proposal/applied behavior. Historical evidence does not establish final values or target compatibility.

### 5.10 Risk review and release safeguards (§13–14)

The Master Plan risk register remains authoritative. Its risk items are retained below to support card reviewers. Applicable risks must be considered at start and acceptance; unresolved findings are recorded with authority and mitigation, not silently waived. This is not a new risk assessment or evidence of closure.

Risks below are planning assessments, not observed incidents. Re-evaluate severity and residual risk in the relevant threat model. Preserve existing risk identifiers; additional risks are listed separately to avoid silently reassigning IDs.

| ID | Risk | Severity (planning) | Mitigation / evidence owner |
|---|---|---|---|
| R-01 | Unauthenticated network exposure | Critical | Enforced loopback, auth/TLS/host gate; T07/T09/T24 |
| R-02 | Unauthorized/destructive write | Critical | Native approval, stale/hash checks, G-WRITE; T21/T22 |
| R-03 | Execution-adjacent edits trigger later execution | High | Deny target matrix and adversarial tests; T21 |
| R-04 | Cancellation does not terminate inference | High | Distinguish abort from actual stop; T03/T11b/T23/T24 |
| R-05 | Model tool/edit reliability inadequate | High | Profile-specific evaluation and target NO-GO; T14/T23/T24 |
| R-06 | Secrets in otherwise permitted files | High | D-12, protected reads, synthetic leakage tests; T04/T13/T24 |
| R-07 | Unintended context sharing | Medium–High | Visible consent/source/payload summary; T04/T12 |
| R-08 | Prompt injection causes unauthorized action | High (proposed reassessment) | Treat data as untrusted; strict tools, policy and native approvals; T13/T15/T17/T21/T24 |
| R-09 | Context/history exceeds request or model limits | Medium | Neutral budgets and deterministic trimming; T06/T12 |
| R-10 | Token precheck increases latency | Medium | Measure overhead, no safety removal without evidence; T14/T23 |
| R-11 | Transcript lost on view re-resolution | Medium | Host-owned state and lifecycle tests; T05 |
| R-12 | Regression due to missing CI/evidence | High | T02 blocking pipeline; T24/T27 |
| R-13 | Confidential logging | High | D-13, allowlist, sentinel tests, retention/access; T03/T24 |
| R-14 | Unsupported platform/extension host | Medium–High | D-17/D-23 platform verification; T04/T25 |
| R-15 | DNS rebinding/unsafe Host | Medium | Host allowlist, fail-closed local/remote binding; T10/T09 |
| R-16 | CI runner leaks source or credentials | High (proposed reassessment) | D-18/D-24, approved runners and protected artifacts; T02 |
| R-17 | Timeout, overload, queue exhaustion | Medium–High | Bounded admission, cancellation, actual capacity; T10/T23 |
| R-18 | Duplicated scope or shared-file conflicts | Medium | Single roadmap/contracts, bounded MR and merge order; T01/T02 |
| R-19 | Provider shared state mixes users or results | High (proposed reassessment) | Identity/run isolation, concurrent tests; T06/T23 |
| R-20 | Documentation drifts from implementation | Medium | Contract checks and snapshot-based evidence; all cards |
| Additional | Expired/revoked token or cross-project operation | High | Lifecycle/policy negative tests and active-run invalidation; T07/T08/T23 |
| Additional | Local model success mistaken for RISE compatibility | High | Three evidence tiers and target-specific gate; T11b/T14/T23 |
| Additional | Later Web Search confidential egress | High | Default off; D-04/D-05 provider/query policy and negative tests before enabling |
| Additional | Later Auto Mode unexpected writes | High | Separate scope, same safety checks, Undo and G-WRITE review |

Additional risk considerations for the revised plan: overly restrictive Agent limits can prevent valid completion, while excessive limits can exhaust resources (D-11 measured finite budgets, T14/T16/T17); model claims may misrepresent task success (evidence-based reporting and prompt-version regression, T14/T17/T18/T24); authenticated identifiers and optional persistent diagnostics create access/retention risks (D-13 approved metadata and policy controls, T03/T08/T24). Reassess these during the relevant threat-model and evaluation work; no additional infrastructure is implied.


## 6. Review, reconciliation and acceptance sequence

1. The team accepted the prior 37-card design and the targeted D-03/clock-skew agreement as reported on 2026-12-10. Review the exact revised copy and record its acceptance; six splits, T29/T30 and CAP-64/65 identifiers, internal dependency refinements, acceptance and scope boundaries are otherwise unchanged. Preserve parent acceptance and Master Plan authority. If team changes scope/roadmap, reconcile the source Master Plan through a reviewed amendment; do not silently change it.
2. Independent read-only consistency review of cards against the exact Master Plan, baseline repository inventory and existing contracts/verification/Harness; verify actual file paths and path allowlists, all traceability and phase-specific acceptance criteria. Any external AI review conditional on D-24. No code change in this review. Resolve findings before accepted development baseline.
3. After reviewed acceptance, use this consolidated document as the card-level authority and reconcile its aggregate parent references under separate authorization; archive superseded individual cards without losing history. Then reconcile the [shared API/identity/tool/logging contract](../contracts/RISE_TEAM_API_V1_v3.md), then Engineering Harness and `AGENTS.md`/`CLAUDE.md`, then domain documents, README/onboarding, architecture, limitations and verification. Perform final independent consistency review and record the exact accepted baseline in separately authorized commit before dependent implementation. Jira/GitLab remain workflow/evidence authorities; no parallel duplicate status.
4. At each card start select implementer and non-author human reviewer, verify dependencies/decisions/gates and exact allowed paths. Start only after applicable authorization. No implementation, GitLab migration, remote access, data disclosure or deployment is granted by accepting this document alone.

## 7. Structural validation of the card design

- Executable card IDs: **37** (35 first release, 2 later); aggregate parents: **7** (non-executable).
- Dependency graph: **124** unique start/acceptance edges, **0** unresolved card references, **0** cycles. T27 transitive closure includes all other 34 first-release cards and neither T29 nor T30. Restricted-local T17 has no dependency on T07a/b, T08b, T09, T11b or T12b. Conditional gates are additional to the graph.
- Original source capability rows: **63**; acceptance rows: **63**; all parent-level card references preserved in the mapping. Reconciled later CAP IDs: 2. Original D decision rows: **24**; all original named card links preserved. CAP-63 policy separately mapped.
- Source requirement rows included: SI **10**, QG **8**, release gates **5**, diagnostic **9**, GUI **11**; additional isolation requirement retained. All 130 original numbered identifiers represented, plus additional policy/isolation and reconciled later IDs. All executable cards have explicit capability references.
- Validation is structural only (original Python checks of ID sets, graph closure/cycles, parent traceability and source table counts; v2 checks targeted D-03/clock-skew edits against Master Plan v3; v3 preserves the executable card sections and graph verbatim and refreshes the Master Plan v4 references). No product code inspected or changed, no product tests rerun, no actual RISE/model/GUI evidence generated. Exact repository allowlists, GUI scenario definitions, current baseline and semantic completeness require independent review. No claim that any card or gate passed implementation acceptance.

**End of document.**
