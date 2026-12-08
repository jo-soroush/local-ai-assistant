# RISE team plan integration — documentation change report

**Current status — 2026-12-08.** The owner reports completed independent Claude technical reviews returning PASS for the team baseline/FA-01–FA-17 corrections, README alignment and nine-plan alignment, followed by a final integrated 65-file review identifying NB-1/NB-2. This NB-1/NB-2 correction delta awaits independent Claude re-review; prior PASS results do not automatically cover later edits. Master Plan §18 and the proposed team-development baseline remain **DRAFT / NOT OWNER-ACCEPTED**, team governance is inactive, and all 30 team cards remain **PLANNED / NOT AUTHORIZED**. Technical review does not grant owner acceptance, organizational approval, infrastructure access or implementation permission.

**Current FA-13 configuration disposition — supersedes historical residuals below.** The separately owner-authorized FA-13 configuration correction removed obsolete `.gitignore` rules for the tracked `AGENTS.md`, `CLAUDE.md` and `RISE_LOCAL_AI_ASSISTANT_6_CARDS.md`, preserving tracking and adding private/generated/local exclusions with environment-template exceptions. It also removed the redundant root `@types/vscode: ^1.144.0` development dependency and its corresponding root lockfile declaration/package entry. The root manifest was retained; scripts, runtime dependencies and remaining dependency versions were unchanged. The extension manifest and adjacent lockfile remain authoritative and unchanged. Consequently `.gitignore`, `package.json` and `package-lock.json` are modified in the integrated working tree; the earlier claims below that they remained unchanged, and the FA-13 PARTIALLY RESOLVED disposition, describe their earlier pass only. This records the actual configuration correction, not new test execution or owner acceptance.

**Historical correction-pass records follow.** Earlier PASS WITH CONDITIONS, pending-review statements, missing-report limitations and pass-specific unchanged-file claims are retained as historical evidence; the current clarification above supersedes them as descriptions of the present review/configuration status. Their original results are not retroactively changed.

**Status: DRAFT / READY FOR INDEPENDENT CLAUDE RE-REVIEW — NOT OWNER-ACCEPTED.** Owner request: “Codex — RISE Team Development Plan Integration”. Only documentation/card preparation is authorized. No new card, implementation, application test, inference contact, executable CI, runtime configuration, branch, staging, commit, push, merge or deployment is authorized/performed. The owner reports the preceding independent review as PASS WITH CONDITIONS; no re-review or owner acceptance of these corrections is claimed.

## Baseline and preservation

HEAD at task entry remains `7a6c0aa6c280f279dfeb192b247992f3c1761e02`. Initially no tracked modifications; untracked `RISE_V1_DEVELOPMENT_CARDS_DRAFT.md`, root/docs/harness `.DS_Store` preserved. Inventory captured 36 tracked Markdown files before edits plus non-secret source/test/dependency and protected-file hashes. Existing frozen contract, approved amendment, C07 evidence/snapshot/GUI records, six completed cards and `docs/VERIFICATION.md` are byte-unchanged. MS-00/MS-01 closure remains; all G01–G11 remain UNVERIFIED. Existing durable recovery references/copies were not changed. No ignored/untracked instruction file was overwritten; the old V1 draft stays untracked and unchanged, not silently replaced or promoted.

## Exact modified-file inventory

| File | Reason |
|---|---|
| [AGENTS.md](../../AGENTS.md) | Team entry point, one accountable writer per card and three-tier test decision; original product/security constraints retained. |
| [CLAUDE.md](../../CLAUDE.md) | Matching team entry point, role/authority boundaries and evidence tiers. |
| [README.md](../../README.md) | Visible draft team-plan/backlog/interface navigation and prospective transition; current setup/usage/closure/GUI instructions retained. |
| [docs/ARCHITECTURE.md](../ARCHITECTURE.md) | Separate implemented baseline from proposed component responsibilities; preserve provider/local filesystem/security boundaries. |
| [docs/LIMITATIONS.md](../LIMITATIONS.md) | Explicitly label all team additions missing/partial and runtime dependencies unknown; preserve known limits. |
| [docs/development-plan/00_MASTER_PLAN.md](../development-plan/00_MASTER_PLAN.md) | Integrate sole authoritative draft team revision §18: complete traceability/backlog, reconciled old cards, dependencies/rotation, test tiers and decisions; mark old allocations historical. |
| [docs/development-plan/01_USER_INTERFACE.md](../development-plan/01_USER_INTERFACE.md) | Add one section-specific team applicability/card/interface note; preserve original technical and historical body. |
| [docs/development-plan/02_WORKSPACE_CONTEXT.md](../development-plan/02_WORKSPACE_CONTEXT.md) | Add one section-specific team applicability/card/interface note; preserve original technical and historical body. |
| [docs/development-plan/03_CONVERSATION_MEMORY.md](../development-plan/03_CONVERSATION_MEMORY.md) | Add one section-specific team applicability/card/interface note; preserve original technical and historical body. |
| [docs/development-plan/04_API_COMMUNICATION.md](../development-plan/04_API_COMMUNICATION.md) | Add one section-specific team applicability/card/interface note; preserve original technical and historical body. |
| [docs/development-plan/05_AGENT_ORCHESTRATION.md](../development-plan/05_AGENT_ORCHESTRATION.md) | Add one section-specific team applicability/card/interface note; preserve original technical and historical body. |
| [docs/development-plan/06_TOOLS_CODE_EDITING.md](../development-plan/06_TOOLS_CODE_EDITING.md) | Add one section-specific team applicability/card/interface note; preserve original technical and historical body. |
| [docs/development-plan/07_MODEL_INFERENCE.md](../development-plan/07_MODEL_INFERENCE.md) | Add one section-specific team applicability/card/interface note; preserve original technical and historical body. |
| [docs/development-plan/08_SECURITY_GOVERNANCE.md](../development-plan/08_SECURITY_GOVERNANCE.md) | Add one section-specific team applicability/card/interface note; preserve original technical and historical body. |
| [docs/development-plan/09_OPERATIONS_RELIABILITY.md](../development-plan/09_OPERATIONS_RELIABILITY.md) | Add one section-specific team applicability/card/interface note; preserve original technical and historical body. |
| [harness/README.md](../../harness/README.md) | Team Jira/MR/CI/review flow; no new governance layer. |
| [harness/docs/CLAUDE_ROLE.md](../../harness/docs/CLAUDE_ROLE.md) | Peer plus independent review, final MR/dependency validity and RISE evidence limits. |
| [harness/docs/CODEX_ROLE.md](../../harness/docs/CODEX_ROLE.md) | Human implementer accountability and scope/test-tier application. |
| [harness/docs/MIGRATION_MATRIX.md](../../harness/docs/MIGRATION_MATRIX.md) | Append current task provenance; preserve old migration/recovery records verbatim. |
| [harness/docs/THREAT_MODEL.md](../../harness/docs/THREAT_MODEL.md) | Shared-contract, snapshot, capability/evidence and multi-developer risks. |
| [harness/policy/ENGINEERING_POLICY.md](../../harness/policy/ENGINEERING_POLICY.md) | Accountable human/Codex assistance, concurrent independent cards, independent reviews and final test policy. |
| [harness/templates/REVIEW.md](../../harness/templates/REVIEW.md) | Separate peer/Claude/owner roles and affected re-review after changes. |
| [harness/templates/SNAPSHOT.md](../../harness/templates/SNAPSHOT.md) | Final MR/dependency/CI/profile identities and changed-input applicability. |
| [harness/templates/TASK.md](../../harness/templates/TASK.md) | Provisional implementer/reviewer, Jira/MR/contracts/parallelism and test tiers. |

## Exact new-file inventory and final card map

The only new shared interface is [RISE_TEAM_API_V1.md](../contracts/RISE_TEAM_API_V1.md), a DRAFT proposed API/security/limits/provider contract. This change report is the review handoff, not another plan or governance ledger. The existing [Master Plan §18](../development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) remains the sole roadmap. No deployment runbook is fabricated before actual topology; T26 creates it when authorized.

| Current card file / purpose | Milestone traceability | Dependencies | Provisional implementer / human reviewer |
|---|---|---|---|
| [docs/tasks/team/RISE-T01.md](team/RISE-T01.md) — Team contracts and decision readiness | Cross-cutting. | none | Sahar / Philip |
| [docs/tasks/team/RISE-T02.md](team/RISE-T02.md) — GitLab CI and reviewed merge-request gates | MS-CI. | RISE-T01 | Sahar / John |
| [docs/tasks/team/RISE-T03.md](team/RISE-T03.md) — Privacy-preserving diagnostic foundation | MS-02 diagnostic slice. | RISE-T01 | John / Sahar |
| [docs/tasks/team/RISE-T04.md](team/RISE-T04.md) — Context policy and protected-read regression | MS-03. | RISE-T01 | Philip / Sahar |
| [docs/tasks/team/RISE-T05.md](team/RISE-T05.md) — Host-owned sessions and New Chat | MS-04. | RISE-T01 | Philip / John |
| [docs/tasks/team/RISE-T06.md](team/RISE-T06.md) — Provider selection and capability foundation | CAP-39/41/42; MS-E1 portability slice. | RISE-T01 | John / Philip |
| [docs/tasks/team/RISE-T07.md](team/RISE-T07.md) — Individual credentials and backend token lifecycle | MS-E1 identity slice. | RISE-T01, RISE-T03 | Philip / John |
| [docs/tasks/team/RISE-T08.md](team/RISE-T08.md) — Server-enforced project and tool policy | CAP-63 new project policy; MS-E1/MS-E4. | RISE-T01, RISE-T03, RISE-T07, RISE-T10 | Sahar / Philip |
| [docs/tasks/team/RISE-T09.md](team/RISE-T09.md) — Secure client and gated remote transport | MS-E1 G-REMOTE. | RISE-T03, RISE-T04, RISE-T06, RISE-T07, RISE-T08 | John / Sahar |
| [docs/tasks/team/RISE-T10.md](team/RISE-T10.md) — Readiness and bounded admission | MS-02 readiness/admission slice. | RISE-T03, RISE-T06 | Sahar / John |
| [docs/tasks/team/RISE-T11.md](team/RISE-T11.md) — Retained split parent: RISE discovery and adapter integration (retained split parent, no separate implementation) | MS-E1 provider slice; CAP-39/42/46. | RISE-T11a, RISE-T11b | Philip / Sahar |
| [docs/tasks/team/RISE-T11a.md](team/RISE-T11a.md) — RISE target discovery | MS-E0/MS-E1 target-discovery slice; CAP-39/42/46/53 facts. | RISE-T01 | John / Philip |
| [docs/tasks/team/RISE-T11b.md](team/RISE-T11b.md) — RISE adapter integration | MS-E1 provider slice; CAP-39/42/46. | RISE-T06, RISE-T09, RISE-T10, RISE-T11a | Philip / Sahar |
| [docs/tasks/team/RISE-T12.md](team/RISE-T12.md) — Multi-turn history and context budgeting | MS-05. | RISE-T04, RISE-T05, RISE-T06, RISE-T08 | John / Philip |
| [docs/tasks/team/RISE-T13.md](team/RISE-T13.md) — Protected agent tool registry and file listing/reading | MS-13 model-independent slice; CAP-15/17/35. | RISE-T04, RISE-T08 | Sahar / John |
| [docs/tasks/team/RISE-T14.md](team/RISE-T14.md) — Real-model edit and tool capability evaluation | MS-06; MS-12 local-development slice. | RISE-T06 | John / Sahar |
| [docs/tasks/team/RISE-T15.md](team/RISE-T15.md) — Neutral structured tool turns and agent transport | MS-13 model-dependent slice. | RISE-T03, RISE-T06, RISE-T08, RISE-T12, RISE-T13, RISE-T14 | Philip / John |
| [docs/tasks/team/RISE-T16.md](team/RISE-T16.md) — Bounded agent lifecycle kernel | MS-14 model-independent slice. | RISE-T01, RISE-T05, RISE-T13 | John / Philip |
| [docs/tasks/team/RISE-T17.md](team/RISE-T17.md) — Read-only agent integration and recovery | MS-14 integration slice. | RISE-T10, RISE-T12, RISE-T15, RISE-T16, RISE-T28 | Sahar / Philip |
| [docs/tasks/team/RISE-T18.md](team/RISE-T18.md) — Agent Activity UI and permission visibility | MS-15 read-only slice. | RISE-T05, RISE-T16 | Philip / Sahar |
| [docs/tasks/team/RISE-T19.md](team/RISE-T19.md) — Single-file proposal generation and patch validation | MS-07. | RISE-T03, RISE-T04, RISE-T05, RISE-T08, RISE-T14 | Sahar / John |
| [docs/tasks/team/RISE-T20.md](team/RISE-T20.md) — Native diff preview without writes | MS-08. | RISE-T19 | John / Philip |
| [docs/tasks/team/RISE-T21.md](team/RISE-T21.md) — Write-path security and permission gate | MS-09 G-WRITE. | RISE-T08, RISE-T20 | Philip / Sahar |
| [docs/tasks/team/RISE-T22.md](team/RISE-T22.md) — Explicit Apply Reject and verified Undo | MS-10. | RISE-T21 | Sahar / Philip |
| [docs/tasks/team/RISE-T23.md](team/RISE-T23.md) — RISE tool compatibility multi-user isolation and capacity | MS-12 RISE slice; MS-E3/MS-E4. | RISE-T08, RISE-T10, RISE-T11b, RISE-T12, RISE-T17, RISE-T18 | John / Sahar |
| [docs/tasks/team/RISE-T24.md](team/RISE-T24.md) — Integrated security and feature regression | MS-11/MS-16 integration verification. | RISE-T02, RISE-T12, RISE-T18, RISE-T22, RISE-T23, RISE-T28 | Philip / John |
| [docs/tasks/team/RISE-T25.md](team/RISE-T25.md) — Outstanding C07 G01–G11 manual verification | MS-11 transferred GUI gate. | RISE-T01 | Sahar / John |
| [docs/tasks/team/RISE-T26.md](team/RISE-T26.md) — GX10 operations deployment and rollback evidence | MS-E2/MS-E5. | RISE-T09, RISE-T11b, RISE-T23 | Philip / Sahar |
| [docs/tasks/team/RISE-T27.md](team/RISE-T27.md) — First RISE release and pilot acceptance | MS-11/MS-16/MS-E6 release gate. | RISE-T02, RISE-T24, RISE-T25, RISE-T26 | Sahar / Philip |
| [docs/tasks/team/RISE-T28.md](team/RISE-T28.md) — Bounded content search through protected reads | CAP-18 promoted from optional backlog. | RISE-T04, RISE-T08, RISE-T13 | John / Philip |

New non-card files in the original proposal remain `docs/contracts/RISE_TEAM_API_V1.md` and this report. RV-05 adds only `RISE-T11a.md` and `RISE-T11b.md`; T11 is retained as a split parent, not renumbered/reimplemented. There are 30 unique planning IDs/files, 29 active work units plus the parent. Every card remains PLANNED / NOT AUTHORIZED, every assignment provisional, and each primary differs from its human reviewer. Team governance is inactive until explicit owner acceptance of Master Plan §18, then each card separately needs GO. Repository Markdown cards/contracts are authoritative for technical scope and acceptance; Jira holds assignments/status/dependency references/links.

## Sequence, reconciliation and unresolved decisions

[Master Plan §§18.5–18.8](../development-plan/00_MASTER_PLAN.md#185-complete-required-backlog-and-dependencies) contains the authoritative DAG, ready-set examples, every old draft C07–C18 and MS-12…MS-E6 disposition, and decisions. T01 is contract/decision ratification, not implementation GO. First simultaneous candidate set after separate authorizations: T03 John / T02 Sahar / T05 Philip. Later roles rotate through security, tools, sessions, agent, editing and integration. Shared files require temporary rotating integration coordination; branches do not make changes semantically independent.

Read-only agent path T13/T28/T15/T16/T17/T18 has no T19–T22 editing ancestor. Manual editing follows T19 → T20 → T21 (written G-WRITE) → T22. T11a discovery / T11b integration / T23/T24/T26 actual RISE acceptance has explicit external gates. T27 requires CI/integration/G01–G11/operations evidence, independent review and owner acceptance; no pilot/deployment first. Changed behavior reopens only affected evidence applicability, not settled historical milestones.

Contradictions resolved prospectively: old V1 excluded required team agents/auth/remote/multi-user; old MS-13 waited for all MS-11 and MS-15 for editing; one-writer policy prevented independent team work; provider factory is still hard-coded despite an existing adapter seam; old draft C07 closure summary is stale; MS-04 view disposal conflicted with host transcript replay; and the owner’s final testing decision explicitly requires the three evidence tiers. Historical documents/results and the untracked draft are not rewritten to hide these facts.

Final testing policy: preserve deterministic mocks/FakeProvider, real local-model development/integration, and actual RISE compatibility/security/performance/multi-user verification. None ran in this documentation task. Mock/local PASS is never RISE PASS. Final model/runtime/protocol/context/capacity, topology/TLS/host/data approval, issuer/token lifetime/revocation, project role/capability administration/read consent, context/dirty/save/target decisions, evaluation thresholds, diagnostic retention, supported platforms, runner/artifact hosting and named RISE approval roles remain owner/external decisions. This plan does not choose them by implication.

## Documentation validation

- Markdown local links/anchors: **559 local links/anchors checked across 69 Markdown files; zero broken targets/anchors**.
- **30 unique planning IDs (29 active units and one retained split parent)**; dependencies reference existing cards, zero cycles or orphaned active requirements (including T14’s conditional actual-RISE dependency on T11b); Master table/card dependencies and primary/reviewer agree.
- Every required RISE capability mapped to existing baseline or planned cards; conditional features explicitly excluded/gated.
- All cards carry scope, dependencies, provisional distinct implementer/reviewer, boundaries, acceptance, tests/evidence, security, DoD and NOT AUTHORIZED status.
- **51 protected source/test/dependency/frozen/historical/untracked files hash-checked**, excluding the newly authorized checksum inventory against the before-inventory; no app imports/tests/services or inference operations.
- `git diff --check`: **PASS**; all 32 untracked proposed Markdown files (including the two split cards) receive no-index whitespace checks. HEAD/index remain unchanged.
- Harness SHA256 inventory: RV-01 now explicitly authorizes only affected entries. Remove the temporary README warning, finish all Markdown first, refresh only changed entry hashes as the final repository mutation, then execute `shasum -a 256 -c SHA256SUMS.txt` from `harness/`; all 12 entries must pass. Actual final command output is captured in the external handoff artifacts/final response; no stale-entry exception is accepted. Unaffected manifest lines must remain byte-identical.


## Independent Claude review request

Re-review read-only RV-01–RV-19 against the correction delta, current complete draft, retained T11 parent/new T11a/T11b units and preserved HEAD; use the full independent review if available. Check capability coverage; old/new card mapping; DAG/dependencies; rotating implementer/reviewer roles and workload; provider independence and structured turns; auth/project/root/session/run/turn/call binding, cancellation/limits, local tool/Apply security; final mock/local/RISE policy; G01–G11/release gates; source/history preservation; relative links and checksum limitation. Distinguish documentation readiness from owner acceptance or implementation authorization. Report concrete findings with ID/severity/file:line/evidence, and any blocking contract ambiguity. Do not edit, stage, run application tests/contact servers or approve a milestone on the owner’s behalf. No independent PASS has been supplied for this change set.

## RV-01–RV-19 correction handoff

**READY FOR INDEPENDENT CLAUDE RE-REVIEW** once final manifest verification succeeds; not owner-approved or production-ready. Authority: owner’s “RISE Documentation Review Corrections”, affected Markdown and affected checksum entries only. The standalone full Claude report was not found or supplied; its path/text was requested. The owner-supplied RV-01–RV-19 descriptions are the explicit correction inventory. No additional reviewer wording, severity, report identity or completed re-review is invented.

| Finding | Edited location | Correction applied; independent re-review pending |
|---|---|---|
| RV-01 | harness/README.md; harness/SHA256SUMS.txt | Temporary warning removed; affected-entry-only refresh is the final mutation, with all 12 checks required afterward. |
| RV-02 | Master §12/C-08/§18; AGENTS/CLAUDE; harness policy/README/roles/templates | Original implementation rule restored verbatim; proposed team governance activates only after explicit owner acceptance of §18 and separate card GO. |
| RV-03 | API: Bounded run observation history; T15/T17; ARCHITECTURE | Server-owned ordered call/result history retains all accepted pairs across turns, capped at five records/96 KiB/300 s, isolated and purged on every terminal/expiry; replay/forgery/order/turn-3 tests required. |
| RV-04 | API: Restricted loopback development profile; T13/T15/T17 | Fixed synthetic identity/project and bounded read-only grant; no edit/admin/production permissions or remote fallback; remote/wildcard/Host/escalation negatives required. |
| RV-05 | T11/T11a/T11b; Master §18 tables/waves; supporting 07 plan; current report | Retained split parent; early discovery T11a depends only on T01 plus approved access/early contract, no product changes. T11b retains provider/security/transport/readiness and discovery dependencies; no unrelated renumbering. |
| RV-06 | T14/T15/T17; Master graph/table/waves | T14 no longer depends on T12; T15 no longer depends on T28; T17 now joins T28 content search. Conditional actual-RISE evaluation depends on T11b; entire graph checked. |
| RV-07 | T10; API local profile | Explicit Host/name/port/origin controls and DNS-rebinding/forwarded-header negatives restored before model/request work. |
| RV-08 | Master §18.7; policy §7; AGENTS/roles; T27 | John-implemented cards require independent human and Claude dispositions before his owner acceptance. T27 primary is provisionally Sahar, reviewer Philip; John’s acceptance remains separate. |
| RV-09 | T01; Master §18.8 | Record contribution/licence/ownership decision owner and affected-work prerequisites; no invented agreement/licence/legal or RISE sign-off; independent planning not blocked. |
| RV-10 | T03; T09 | Legacy provider URL/model/config/raw-exception leakage included in response/log tests; required before remote deployment, envelope/code/status compatibility preserved. |
| RV-11 | T04; T09 dependency | Editor-context protection must match/exceed attachment policy before remote code sharing; common protected-file/path fixtures; attachments never weakened. |
| RV-12 | T19/T20/T21/T22 | L-05/L-06/L-08 action-specific correlated diagnostic acceptance/tests added for proposals/diff/refusals/native approval/Apply/Undo with zero payload/path/credential disclosure. |
| RV-13 | Master §18.4; T01/T11a/T11b/T26 | CAP-44 is conditional runtime switching, not generic adapter portability; CAP-53 maps governance/model inventory/licences/approvals/exceptions; CAP-63 has explicit policy/security acceptance. |
| RV-14 | Master §18.7; policy §7; README/role/entry notes | Repository Markdown cards and accepted contracts own technical scope/acceptance; Jira tracks assignments/status/referenced dependencies/links, never a conflicting scope source. |
| RV-15 | Master §18.0; policy §7; current report | Unsupported assessment-provenance assertion removed; state actual owner decision to use deterministic mocks/FakeProvider, real local model and actual RISE evidence distinctly. |
| RV-16 | API: Protected tool contract / finish / numeric limits | Paired inclusive bounded line ranges, capped list depth/entries/directories/candidates/time and whole-file guards defined. Client finish is labelled client_reported and cannot override server-known failure or prove task success. |
| RV-17 | API: Mandatory RISE tool-calling decision gate; T23/T27; Master §18.8 | Mandatory target tool NO-GO blocks unchanged agent/release acceptance; explicit owner target/remediation/reviewed-scope decision required; no silent Agent removal or local/mock substitution. |
| RV-18 | T01; Master §18.8 | T01 closes on accepted defined planning/contract/decision-register deliverables; external facts/rights/access gate only affected downstream work. |
| RV-19 | API: Typed webview-to-host boundary; T05/T18/T22 | Closed typed version/epoch/session/message union, stale/replay/unknown-field validation and host-derived authority; native Apply never comes from webview/model text; negative tests required. |

### Exact paths affected by this correction pass

Modified existing Markdown (includes pre-existing untracked proposal files; unrelated earlier changes preserved):

- `AGENTS.md`
- `CLAUDE.md`
- `docs/ARCHITECTURE.md`
- `docs/contracts/RISE_TEAM_API_V1.md`
- `docs/development-plan/00_MASTER_PLAN.md`
- `docs/development-plan/07_MODEL_INFERENCE.md`
- `docs/tasks/RISE_TEAM_PLAN_CHANGE_REPORT.md`
- `docs/tasks/team/RISE-T01.md`
- `docs/tasks/team/RISE-T03.md`
- `docs/tasks/team/RISE-T04.md`
- `docs/tasks/team/RISE-T05.md`
- `docs/tasks/team/RISE-T06.md`
- `docs/tasks/team/RISE-T09.md`
- `docs/tasks/team/RISE-T10.md`
- `docs/tasks/team/RISE-T11.md`
- `docs/tasks/team/RISE-T13.md`
- `docs/tasks/team/RISE-T14.md`
- `docs/tasks/team/RISE-T15.md`
- `docs/tasks/team/RISE-T17.md`
- `docs/tasks/team/RISE-T18.md`
- `docs/tasks/team/RISE-T19.md`
- `docs/tasks/team/RISE-T20.md`
- `docs/tasks/team/RISE-T21.md`
- `docs/tasks/team/RISE-T22.md`
- `docs/tasks/team/RISE-T23.md`
- `docs/tasks/team/RISE-T26.md`
- `docs/tasks/team/RISE-T27.md`
- `harness/README.md`
- `harness/docs/CLAUDE_ROLE.md`
- `harness/docs/CODEX_ROLE.md`
- `harness/docs/MIGRATION_MATRIX.md`
- `harness/policy/ENGINEERING_POLICY.md`
- `harness/templates/REVIEW.md`
- `harness/templates/SNAPSHOT.md`
- `harness/templates/TASK.md`

New split cards only:

- `docs/tasks/team/RISE-T11a.md`
- `docs/tasks/team/RISE-T11b.md`

Final affected-entry-only integrity edit: `harness/SHA256SUMS.txt`. No other non-Markdown project file may change.

### Verification and remaining decisions

Documentation-only validation checks relative links/anchors, 30 unique IDs/29 active units, hard and conditional DAGs, no orphaned active requirement, card/Master dependency and assignment parity, read-agent independence from editing, every RV-specific acceptance clause, model-tier consistency, protected bytes and exact scope. Use `git diff --check`; new untracked Markdown also receives no-index whitespace checks. All application tests, runtime/CI code and inference endpoints remain untouched. Final command outputs/snapshots and exact delta/full diff are in the external review artifacts supplied with the handoff.

Remaining decisions: explicit owner acceptance of §18 and each card; contribution/licence/ownership arrangements for affected contributions; real target/protocol/capacity/access, TLS/topology/data policy, identity/token administration, project role/read-consent policy, source/save/target semantics, thresholds, runner/artifact hosting and named RISE approval roles. T01 can accept their recorded downstream gates without resolving every external fact. T11a may discover target facts early with approved access. Full-review provenance remains limited to the owner-provided finding list until the standalone review is supplied.

Deliberately not applied: no active team-governance switch, legal agreement/licence, target selection, conditional runtime/Agent scope waiver, implementation, application tests, service contact, Git staging/commit/push/merge or milestone acceptance. Closed C01–C07, frozen C07 contract/amendment, VERIFICATION and G01–G11 history, untracked V1 draft and prior recovery copies remain unchanged. Current untracked proposals were privately hash-preserved before correction (recovery reference in migration record).


## Full-audit reconciliation — current correction pass

**Historical pass status (superseded by the current clarification above).** **READY FOR INDEPENDENT REVIEW — NOT OWNER-ACCEPTED.** The original full audit was not found in repository Markdown and its text/path was requested. The table below describes corrections verified against current documents/source and the explicit owner instruction, not independently authenticated original review evidence. Full finding closure cannot be asserted without that report. Prior review records above remain historical; their older five-record observation description is superseded by the current contract's four-call/five-model-step, 96 KiB bounds.

| Finding | Current disposition / location |
|---|---|
| FA-01 | Proposed §18.2 explicitly reconciles A-03/A-04/CMPLX-09: bounded backend observations, host orchestration, common new stream envelope, frozen C07 unchanged. |
| FA-02 | Contract/T08/T12/T19 bind development identity/project and fresh host sessions; read-only profile refuses proposals. Authenticated loopback proposal grants remain a separate owner decision. T12/T19 depend on T08; T08 consumes T10 Host enforcement. |
| FA-03 | D-24 PENDING in §18.8/T01/policy/entry points: applicable data-owner/RISE approval required before confidential RISE content goes to external developer AI. |
| FA-04 | Policy §7 and references propose explicit card-scoped implementation/tests/in-scope correction/development-branch commit-push authority only after baseline acceptance plus separate card GO. Historical solo rules unchanged. |
| FA-05 | §18.8/T07/T08/T09 require bounded written C-09/D-22 authorization before auth/policy infrastructure implementation; plan acceptance is not Enterprise authorization. |
| FA-06 | Contract route/type ownership map and T05/T06/T08/T09/T10/T12/T15 scopes name single primary writers/consumers, including first policy.ts creation and shared neutral tool types. |
| FA-07 | One team SSE schema defines conversation/Agent subsets, trim counts, safe errors/terminals/cancel, ID/order/schema validation; T12 owns common validation, T15 Agent subset. C07 stays unchanged. |
| FA-08 | T14 uses T06 neutral types/approved transport; a missing evaluation seam needs bounded owner-authorized revision, not incompatible protocol/bypass. |
| FA-09 | T01 defines reproducible installed local model/runtime/digest/settings/fixture/command profile; T02 consumes it. No execution/download or RISE evidence inferred. |
| FA-10 | T10 solely owns Host enforcement/negatives; T08 owns profile settings/effective listener safety, non-loopback inference and failed-remote-auth fallback negatives. |
| FA-11 | T08 first creates policy.ts; T05 proposes limited typed message-routing extraction with C07 regression evidence, no broad refactor. Shared-file coordination remains mandatory. |
| FA-12 | §18.8/T01 record separately owner-authorized baseline commit after acceptance; no Git mutation now. |
| FA-13 | UNASSESSED: original finding/evidence not supplied or found; no invented correction. |
| FA-14 | UNASSESSED: original finding/evidence not supplied or found; no invented correction. |
| FA-15 | UNASSESSED: original finding/evidence not supplied or found; no invented correction. |
| FA-16 | UNASSESSED: original finding/evidence not supplied or found; no invented correction. |
| FA-17 | UNASSESSED: original finding/evidence not supplied or found; no invented correction. |

This pass modifies the Master Plan §18, team contract, Architecture's prospective note, T01/T02/T05/T06/T07/T08/T09/T10/T12/T14/T15/T19, root AGENTS/CLAUDE, Harness README/roles/policy/task template/migration record and affected checksum entries only. No files are created in the repository. Exact per-pass paths/diff, documentation-validation commands/results, before-hashes and private recovery locator are supplied in the handoff artifacts. No source/test/configuration/workflow or historical product-evidence change is permitted.

Dependency changes are limited to T08 requiring T10's existing Host enforcement, and T12/T19 requiring T08's route policy. T14 local evaluation remains independent of T12; T15 remains independent of T28; T17 still joins content search. All assignments remain provisional and distinct; no card, team baseline or external access is authorized. The read-only Agent path remains independent of editing. Required mock/local/RISE tiers, G01–G11 and final security/review/release gates remain intact.

Open decisions: original full-audit report/evidence and FA-13–FA-17 details; explicit owner baseline acceptance and later card/branch grants; bounded D-22 authorization; D-24 disclosure policy; contribution/IP arrangements; identity/role/expiry policies; separately approved authenticated loopback edit-proposal grant; reference local profile particulars; any minimum structured-evaluation adapter seam missing at T06 (bounded owner revision before affected T14 runs, never a circular wait for T15); actual RISE target/capabilities/access/TLS/topology/capacity; CI runners/artifacts and release approvers. None is declared resolved here. Documentation static checks do not prove runtime security or model compatibility.

Documentation checks executed for this pass: 69 Markdown documents, 569 local links/anchors with zero failures; 30 unique planned IDs (29 active units and retained T11 parent); no hard/conditional dependency cycles or orphaned active release requirements; Master/card/report dependency and assignment parity; distinct reviewers and unchanged rotating assignments (10/10/9 primary units). Sixty protected non-document/product-history hashes matched the before-inventory; historical Master §§1–17 and policy §§1–6 were unchanged. `git diff --check` and untracked-proposal whitespace checks passed. Harness hashes are refreshed only after final Markdown edits and their actual verification output is supplied separately. No application tests, services or model calls were run.


## FA-13–FA-17 final audit cleanup — latest correction pass

**Historical pass status (superseded by the current clarification above).** **READY FOR INDEPENDENT CLAUDE REVIEW — NOT OWNER-ACCEPTED.** The owner supplied these five findings reproduced from Claude's original audit in “RISE Final Audit Cleanup (FA-13 to FA-17)”. They were checked against the actual repository at HEAD `7a6c0aa6c280f279dfeb192b247992f3c1761e02`. This section supersedes only the preceding pass's UNASSESSED dispositions and missing-finding statements for FA-13–FA-17; the earlier report remains historical. It claims neither independent re-review nor owner acceptance. FA-01–FA-12 corrections remain intact.

| Finding | Status | Correction / residual |
|---|---|---|
| FA-13 | PARTIALLY RESOLVED (historical; see current clarification above) | Master §3.1/policy §3 now identify the current inspected HEAD, retaining the earlier inspection as historical context. Master §18.3 makes the extension manifest/adjacent lockfile authoritative for extension development and future CI. `.gitignore` still mislabels tracked instruction files; root `@types/vscode ^1.144.0` differs from extension `~1.140.0` (engine `^1.141.0`). Those non-Markdown files are deliberately unchanged; dependency/API compatibility assessment remains open. |
| FA-14 | RESOLVED | Master §15 adds a prospective §18.8 reference for D-11/D-18/D-20/D-21. Original decision rows remain unchanged; current GitHub origin is distinguished from proposed GitLab adoption, required read-only Agent scope from old V2 allocation, and deferred runtime UI/switches from provider configuration. No proposed replacement is accepted. |
| FA-15 | RESOLVED | Master §18.4 explicitly classifies CAP-09/20/27/28/38/43/62 with existing definitions and decision gates. No new capability/card, implementation claim or scope authorization. |
| FA-16 | RESOLVED | Master §18.7 and T25/T27 distinguish early baseline evidence from final GUI verification. Repeat affected G01–G11 variants after relevant T05/T18/T22 changes; every variant needs applicable evidence before pilot/release/MS-11/V1 closure. Planned work cannot supply PASS. No GUI tests executed or existing verification records altered. |
| FA-17 | RESOLVED | Master §18.7 removes the second T15 assignment from the later kernel wave, retaining its earlier primary slot and all card dependencies/assignments. The T15 card is unchanged. |

Exact latest-pass files: `docs/development-plan/00_MASTER_PLAN.md` (§§3.1, 15, 18.3, 18.4, 18.7); `harness/policy/ENGINEERING_POLICY.md` (§3 current tracking note only); `docs/tasks/team/RISE-T25.md` (scope/acceptance/evidence); `docs/tasks/team/RISE-T27.md` (acceptance); this report (append this section); `harness/docs/MIGRATION_MATRIX.md` (append recovery/provenance); `harness/SHA256SUMS.txt` (affected policy/migration entries only, refreshed last). No repository files are created/deleted. Existing unrelated changes, old V1 draft and durable recovery records are preserved.

T25 retains T01 as its early baseline prerequisite. Its final-verification phase additionally waits for the relevant T05/T18/T22 UI changes; this timing condition does not block the earlier separately authorized baseline session. All hard dependencies and assignments remain unchanged. The final-phase conditional edges are included in graph validation. All 30 card IDs remain PLANNED / NOT AUTHORIZED, with 29 active work units plus the retained T11 parent.

**Historical pass validation (configuration scope superseded above).** Validation evidence is supplied with this pass's exact before/after diff, before-hashes, Markdown/card/DAG checks, whitespace results and final 12-entry Harness checksum output. Source/tests/configuration/CI/JSON/lockfiles/ignore files, frozen C07 contract/amendment and verification history remain unchanged. No application tests, servers, model calls or Git mutations are authorized/performed. No new contradiction identified; `.gitignore` cleanup and manifest/API-version reconciliation remain separately reported residuals, not silently fixed.

Focused independent review: verify the five reproduced findings against current sections; confirm unchanged original decision rows and FA-01–FA-12 controls; check all seven capability classifications; trace T25 post-UI reruns through T27; count one T15 primary wave entry; rerun links/DAG/whitespace/checksums and compare latest-pass path/historical/source hashes. All baseline/card/branch/data-access decisions from the preceding pass remain pending.
