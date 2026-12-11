# Installed harness repair — D-1 through D-9

This is a repair/recovery and requirement-coverage record, **not another policy or roadmap**. The owner expressly selected the installed `harness/` as the only development harness and authorized the supplied D-1…D-9 corrections. No prior root policy is restored or new parallel harness created. All implementation dispositions below await independent review; they are not a Claude acceptance verdict.

## Baseline, recovery and file scope

Baseline HEAD: `97a3bf6e773509375cfb5f07f9a23128fd0d30fb`. Pre-existing changes include modified docs/VERIFICATION.md, untracked development plans and root .DS_Store, and the untracked installed harness. They are not milestone closure or approval evidence.

Before editing, the entire installed harness and ignored AGENTS.md/CLAUDE.md were copied to `/private/tmp/rise-installed-harness-repair-2026-11-18-oa9wem7u` and verified against SHA-256 hashes. `before.json` there inventories 81 baseline tracked/non-ignored-untracked files plus relevant ignored working agreements **in total**; it excludes ignored dependencies/builds and secrets. `head.txt` and `status-before.txt` preserve provenance. The separate frozen TASK_CONTRACT.md contains owner scope/criteria and no future implementation digest. Final hashes, diffs/check results and the post-edit snapshot are recorded separately there.

For authorized rollback, verify backup hashes, check for later user edits, then restore only this repair's affected harness/root-entry paths and remove only files this repair created whose bytes still match its final snapshot. Do not reset Git or restore unrelated changes. No branch/worktree is relied on for ignored/untracked file recovery. This private temporary directory may be purged: retain it in an approved durable local location before relying on long-term recovery. Previous removed root documents remain historical recovery material only, not active policy.

| Paths | Action |
|---|---|
| AGENTS.md, CLAUDE.md | Update installed policy/role pointers and visible product/developer safety summaries; no candidate-only execution prohibition |
| harness/policy/ENGINEERING_POLICY.md | Repair authority, original restrictions, separate identities/evidence and lightweight workflow; no risk-tier/state-machine subsystem |
| harness/docs/CODEX_ROLE.md, harness/docs/CLAUDE_ROLE.md | Keep role-only duties; explicit owner-approved fixes and authorized read-only validation |
| harness/README.md | Describe actual installed layer, correct authority and optional diagnostic commands/limits |
| harness/templates/TASK.md, harness/templates/REVIEW.md | Keep usable Markdown forms; no future digest or invented approval timestamp |
| harness/templates/SNAPSHOT.md | Add the separate post-implementation form |
| harness/docs/EVIDENCE_FORMAT.md | Add optional three-input format, field requirements, digest algorithm, method mapping, synthetic example and limits |
| harness/tools/evidence_check.py, harness/tests/test_evidence.py | Repair and test reported consistency only; no application-test changes |
| harness/docs/THREAT_MODEL.md | Retain useful threat notes and actual limitations, refer to shared policy |
| harness/docs/MIGRATION_MATRIX.md | Replace obsolete adoption matrix with this actual scoped repair/coverage record |
| harness/SHA256SUMS.txt | Regenerate for the installed files; excludes itself; integrity only, not validation/approval |
| harness/START_HERE_FA.md, harness/docs/SOURCE_MAP.md, harness/docs/VALIDATION.md, harness/docs/ADOPTION_PLAN.md | Remove obsolete candidate-only provenance/adoption material, verified before deletion and recoverable outside repo |
| harness/.DS_Store | Remove this package's Finder artifact only; root .DS_Store is preserved and .gitignore is unchanged |
| All product code/tests/dependencies/settings, six cards, roadmap, architecture/limitations, docs/VERIFICATION.md and .gitignore | Preserve byte-for-byte; no product suite, application or milestone work |

## Finding dispositions

| Finding | Codex correction / verification target |
|---|---|
| D-1 High | Frozen contract holds baseline, original criteria and required checks only. Later snapshot contains contract_id plus final manifest; evidence/review cite contract_id and snapshot_id independently. Canonical digests avoid self-reference. Tests prove an implementation change leaves the contract untouched and stale references block. |
| D-2 High | Policy §1, README and entry points explicitly preserve C01–C06/M1–M4 card authority; draft Master Plan applies only to approved later scope. The C-09/MS-01 streaming conflict is an open owner decision before affected product work; no cards/roadmap text changed. |
| D-3 High | Policy §§2–3 restore original product architecture/security/Git/authorization rules; both entry points expose essential safety and distinguish product constraints from developer permissions. Role docs restore explicit authorized read-only validation and fixes only after owner approval. Coverage below. |
| D-4 Medium | Installed owner-selected status replaces candidate/not-installed/debug-only instructions. Obsolete adoption and Persian quick-start files removed; checks require task authorization, not a stale blanket prohibition. Installed status is not production/security certification or independent acceptance. |
| D-5 Medium | Optional worktrees; outside-repo hash-verified recovery before ignored/untracked instruction edits; actual in-repo recovery note here. Clean-checkout provisioning requires owner-approved agreements; no implicit .gitignore/staging/commit. No durable backup is falsely claimed. |
| D-6 Medium | Nonempty checks/criteria and full digest syntax; separate identities; original finding history plus current fix references; DEFERRED recognized but cannot satisfy mandatory gates; FIXED and NOT_APPLICABLE need evidence; all reported failures retained alongside malformed/wrong/stale data; extra failed checks surface; reviewer/owner-reference shape checked with PENDING allowed and explicit self-report limits; duplicate-key/deep/oversized/invalid JSON handled; all diagnostic outcomes nonzero (1/2/3), never approval. Regression tests exercise these behaviors. |
| D-7 Medium | OWNER_REPORTED added separately from direct observation; policy mapping preserves exact historical labels/limits. Optional schema/example documented, templates distinguish contract/snapshot/review, owner-request reference/date-only-if-known prevents invented approval timestamps. |
| D-8 Medium | Remove state model, risk tiers and four obsolete candidate documents. Keep one installed policy, short role duties, useful threat notes, practical templates and an optional non-authoritative checker. Small tasks may use three sections in one handoff; no required JSON ledger or worktree. |
| D-9 Low | Remove only harness/.DS_Store and regenerate integrity manifest; exclude secrets from read/hash inventories; Codex role explicitly requires owner approval before confirmed fixes. No .gitignore change. |

D-6 field/consistency checks do not authenticate identities, owner decisions, complete file inventories or real execution. Malicious self-reported records can be internally consistent. Final independent review and owner approval remain outside the checker; no checker output means milestone PASS.

## Original requirement coverage

Original instruction line references identify the pre-replacement AGENTS.md (94 lines) and CLAUDE.md (17 lines), independently supplied/recovered as historical requirements; their old file contents are not restored as a competing policy. The six-card document and all detailed scopes/acceptance criteria are retained unchanged.

| Original obligation | Active destination |
|---|---|
| AGENTS:3–14 small local VS Code assistant; TypeScript/FastAPI/adapter/Ollama/controlled tools; no cloud | Policy §2; both root Product constraints sections |
| AGENTS:16–23 read cards, inspect repo, approved task only, no assumed features | Policy §§1/4; both entry points and role docs |
| AGENTS:27–33 Codex implementation/testing, focused changes, actual file/test/limitation report, stop for review | Policy §4; Codex role and root entry point |
| AGENTS:35–43; CLAUDE:4–5,8–12 actual independent code/security/architecture/test review, read-only validation, severity/location, no false PASS | Policy §§3–5; Claude role and root entry point |
| AGENTS:45; CLAUDE:14 fixes by Codex only after owner approval | Policy §4; both role docs and root roles |
| AGENTS:47; CLAUDE:6,13 owner final approval/milestone decisions, stop after review | Policy §§1/3/4; both roles/entry points and review template |
| AGENTS:51–54 separate extension/backend, provider-specific adapter only, Ollama first, future local-server seam | Policy §2; both root Product constraints sections |
| AGENTS:55–57 no unapproved RAG/fine-tuning, existing files/deps, no needless frameworks/abstractions | Policy §2; both root Product constraints sections |
| AGENTS:61–62; CLAUDE:11 no application cloud inference/APIs or external source disclosure | Policy §2; both root Product constraints sections; developer disclosure separately restricted by §3 |
| AGENTS:63 workspace confinement | Policy §2; both root Product constraints sections |
| AGENTS:64 no arbitrary model-generated shell | Policy §2; both root Product constraints sections |
| AGENTS:65 user approval for file changes/sensitive actions | Policy §§2–4; both root Product/Development sections; task authorization is not repeated unnecessarily |
| AGENTS:66 no committed credentials/secrets | Policy §3; both root Development sections |
| AGENTS:68–80 inspect/minimal implementation/focused tests/validation/diff/actual report/stop; no automatic next card | Policy §4; both roles/entry points |
| AGENTS:84–87 preserve user changes, no unrelated refactor, no force-push/history rewrite, no unapproved commit/push | Policy §3; both root Development sections |
| AGENTS:89–94 correctness/reliability/security/maintainability/simplicity | Policy §§2/4; Codex focused workflow |
| CLAUDE:16 unknown final RISE model/server | Policy §2; both root Product constraints sections |
| Cards §§1–6 all local-only/minimal-stack/workspace/consent/architecture/role constraints; individual C01–C06 acceptance/dependencies/exclusions; M1–M4; deferrals/final DoD | Original file byte-preserved; policy §§1–2 preserves its authority and all criteria without summarizing them away |
| Master Plan C/A constraints, approved later scope, applicable SI/DoD/QG/hard gates and decision defaults | Original files byte-preserved; policy §§1–2/5 references applicable original gates without promoting draft over cards |
| Existing context/attachment safeguards, backend statelessness, prompt/API compatibility and other product requirements | Source/tests/roadmap preserved; policy §1 requires all valid original requirements, not only the safety summary |
| docs/VERIFICATION.md labels, original MS-00 evidence/closure boundaries and historical limits | Byte-preserved; policy §§1/5, no retroactive reclassification or status change |

## Remaining decisions and limits

- **Owner decision still required before affected product work:** reconcile streaming scope (C-09 versus cards §5/MS-01). This does not block the expressly authorized harness repair, which implements no streaming feature.
- Owner chooses future tracking/provisioning of ignored/untracked agreements and durable recovery storage. No Git policy is silently changed. Confidential external developer-agent processing still needs owner authorization and applicable RISE policy; no new organizational approval is inferred.
- Future automatic file loading, runtime permission enforcement and production readiness are not established by these documents or tests. Both agents can miss defects.
- The audit's carry-over remarks about docs/VERIFICATION.md references/packet-capture wording are outside this task; that file is not changed. No independent judgment or correction of MS-00 history is implied.
- Test output and final byte-integrity checks for this repair are separate handoff evidence. No final Claude verdict, owner acceptance or milestone transition is fabricated.


## Personal ownership clarification — recovery record

Before the owner-authorized documentation correction, the untracked `RISE_V1_DEVELOPMENT_CARDS_DRAFT.md` was copied byte-for-byte to `/private/tmp/local-assistant-ownership-wn7_vi0l/untracked-draft.before.md` and SHA256-verified: `e127916510d1efc917bb65d3ea57b5001efa8d6918b343ed671cc1fdcf7ed51b`. This temporary recovery copy is not durable storage; do not rely on it for long-term rollback. Before any authorized restore, recheck the hash and subsequent owner edits. The draft remains untracked; no Git tracking or history changes are authorized. Prior migration records above are unchanged.


## Consolidated documentation correction — durable private recovery

Before this correction, recovery set `DOC-CONSOLIDATION-2026-11-27-a32cde11` preserved all affected current documentation, the untracked development-card draft, frozen C07 records, and the previous ownership-correction baseline, report, manifest and original draft copy. The private durable location is recorded in the owner handoff, outside the repository; no private locator is published here. Recovery manifest SHA256: `0c97a2d37dd36e05d62d8920aa9cb27b22e20ef72c1086d9355fe0b1c52df7bc`; 30 copied files were hash-verified. The earlier temporary recovery references remain historical, but their relevant bytes now also exist in this durable set. The draft remains untracked; no staging, tracking or history change is authorized. Restore only after checking the manifest, applicable owner authorization and any later edits.


## Approved MS-01 criteria revision — recovery and review change set

Before editing the untracked closure amendment or cards draft, recovery set `MS01-CRITERIA-REVISION-2026-11-27-d3a418b0` preserved 29 pre-revision documentation/contract files in private durable storage outside the repository; SHA256 verification passed. Original manifest SHA256: `d68e3919decec72840044b3689c4a1a12817dfca94704fe089414a15d2383cfd`. The prior consolidation recovery set and its original draft/recovery history remain unchanged. The amendment is included as a new-file addition in the complete final review diff; it cannot become Git-tracked without an index operation, and this task explicitly forbids staging. Both current untracked files remain unstaged; no tracking/history change is claimed. Private locators and final identities are supplied in the owner handoff.

## Owner-authorized MS-01 closure and local commit

The subsequent “OWNER GO — Close MS-01 and Commit Final Changes” authorizes one local commit including the approved amendment, superseding only the earlier no-staging/no-commit restriction for the explicitly verified change set. Before updating its current-status note, the amendment was verified byte-identical to the durable `after/` copy in recovery set `MS01-CRITERIA-REVISION-2026-11-27-d3a418b0`; the set's final manifest SHA256 is `2d7080691068b363d54d2c66b38cacbbde879055cebdb72342c37e56afb3fdeb`. The untracked V1 draft also matches its durable recovery copy and remains excluded from staging. Original recovery copies and historical records remain intact. No push or later milestone is authorized.


## RISE team documentation integration — draft

The owner’s “RISE Team Development Plan Integration” request authorizes Markdown planning/governance/card changes only, not implementation, test execution, CI workflows, Git changes or owner acceptance. Baseline HEAD: `7a6c0aa6c280f279dfeb192b247992f3c1761e02`. Before editing, 36 tracked Markdown files and relevant non-secret source/test/dependency and pre-existing untracked-file hashes were inventoried. Before-inventory SHA256: `f4b3e019c7f00c32fded67cc83b5afd1df376df08ae6dbf37d3f4fe1b9ce10ad`. This task’s working review copy is temporary, not a new durable recovery claim. Existing untracked V1 draft, completed C01–C07, verification/C07 records and their prior recovery history remain unchanged. No ignored/untracked instruction file was overwritten; proposed team cards use a new directory.

The single Master Plan’s draft §18 maps every old future card/milestone to bounded RISE-Txx successors. Team workflow replaces whole-project single-writer assumptions with one accountable human per card, separate human reviewer and additional independent Claude review. Mocks/FakeProvider, real local model and actual RISE verification are distinct under the final testing decision. Templates add Jira/MR/CI/contract/dependency identities without a second governance system. All new cards/contracts/plan revisions remain planned and unaccepted. See the [change report](../../docs/tasks/RISE_TEAM_PLAN_CHANGE_REPORT.md) for exact scope, validation, integrity limitations and pending review.

## RV-01–RV-19 correction recovery and authority

Before editing the pre-existing untracked team cards, interface and change report, private durable recovery set `RISE-RV-CORRECTIONS-07cd9df4` preserved 30 files byte-for-byte; all copies were hash-verified. Manifest SHA256: `d983698913f207330628974dfb30f08f2d7f07ac1d10a7bbba1d44ab3c899929`. The private locator is in the owner handoff; old V1 draft and earlier recovery history remain unchanged. The owner's “RISE Documentation Review Corrections” authorizes affected Markdown corrections and affected SHA inventory entries only. Prior team wording is a draft until explicit owner acceptance of Master Plan §18; no new governance, card or deployment approval is inferred. Historical paragraphs above remain records of their respective passes, not proof of team acceptance. Independent Claude re-review is required.

## Full-audit reconciliation recovery and provenance

The owner’s “RISE Full-Audit Documentation Reconciliation” authorizes relevant Markdown and affected checksum entries only. Before editing pre-existing untracked proposals, private durable set `RISE-FA-DOCS-db1ccae9` preserved 14 contract/report/card files with verified hashes; manifest SHA256 `660a48485f26d5b88468f0ea7e662c33930dcea15732f88ed7f4c8bc43fbd5b1`. The private locator is in the handoff; old drafts/recovery copies remain intact. The preceding focused four-file correction set is also retained privately as recorded in its external recovery locator; no earlier record is rewritten. Original full-audit text/path has been requested but was not found in repository Markdown. The known instruction items are checked against actual documents/source; FA-13–FA-17 and original-review evidence remain unassessed until supplied. No independent review/owner acceptance or new authority is claimed.


## FA-13–FA-17 cleanup recovery and provenance

The owner supplied the five original-audit findings in “RISE Final Audit Cleanup (FA-13 to FA-17)” and authorized existing relevant Markdown/affected checksums only. Before editing T25/T27 and the pre-existing untracked change report, private durable recovery set `RISE-FA13-17-57d98ddb` preserved all three files byte-for-byte; manifest SHA256 `26e54bb71d9f1898dce011e8b91da78c1fbb089f41115288417725d47f4658fe`. The private locator is in the handoff; old V1 draft and every earlier recovery set/record remain unchanged. This supersedes the earlier missing-finding limitation only for the supplied FA-13–FA-17 text, not the historical truth of that record. Current tracking notes are refreshed to HEAD `7a6c0aa6c280f279dfeb192b247992f3c1761e02`; historical evidence/decisions stay intact. No team baseline/card acceptance or Git operation is authorized. See the [latest change report](../../docs/tasks/RISE_TEAM_PLAN_CHANGE_REPORT.md#fa-13fa-17-final-audit-cleanup--latest-correction-pass).


## Historical V1 draft recovery and integrity correction — 2026-12-07

The owner’s “Recover and Verify Historical V1 Draft” authorizes this recovery/documentation-integrity correction only. The owner-supplied recovered file, `RISE_V1_DEVELOPMENT_CARDS_DRAFT.pre-edit-2026-12-07.md`, was supplied by the owner; its verified copy is `recovered/RISE_V1_DEVELOPMENT_CARDS_DRAFT.pre-edit-2026-12-07.md` in recovery set `RISE-DRAFT-INTEGRITY-2026-12-07-9139588e`. The private source and recovery locators are retained in owner-controlled recovery records. Its actual size is **29,407 bytes** and its SHA-256 is `d1e3d5e5565d02ea55740feb20da7a5ff7204a586ea6aed66c792d5edbdb292c`, matching both owner-supplied expectations. It is byte-identical to the prior two-document pass’s pre-edit copy in durable recovery set `RISE-TWO-DOCS-b4a38c4c`; this confirms that baseline, not an earlier original creation date or every intervening draft revision.

The current draft before this recovery pass was **30,237 bytes**, SHA-256 `6001316e3456ef2dc204fba28390a9004918634394f4bdbb822a62badfb4173c`. A byte comparison and focused diff show exactly one change from the recovered file: the authorized 830-byte opening current-status clarification (including its blank-line separation). Removing that insertion reproduces the recovered file exactly. No original card definition or acceptance criterion changed in that pass.

This pass additionally changes only the label `Current state` to `Historical state (superseded by the clarification above)`; the recovered file proves that the contradictory summary below that label predates the opening clarification. Its original text and all original C07–C18 card definitions/criteria remain intact. The final draft is **30,280 bytes**, SHA-256 `c6b0f80f8d66847be69b874755ba08506dfc331b92f5f78a72a31f5fe8c1b3c9`. Reversing this label change and removing the opening clarification reproduces the recovered file byte-for-byte. The Master Plan §18.6 blanket byte-preservation statement is corrected accordingly; earlier migration/correction-pass records remain historical statements about their own snapshots.

Before editing, hash-verified copies of the recovered file, current draft, Master Plan, this migration record and checksum manifest were preserved in the durable, owner-controlled private recovery set `RISE-DRAFT-INTEGRITY-2026-12-07-9139588e` (directory permissions 0700, files 0600). The private locator is retained in owner-controlled recovery records. Its `manifest.json` SHA-256 is `af4b3fea34da17cc5e0ca3572ef173a8ddca23ed2eb631410051ce904c89f791`. The `recovered/` copy holds the owner-supplied file; `before/` holds the pre-correction repository files. Verify manifest/copy hashes and check later owner edits before any authorized restore. Previous recovery sets are retained; temporary directories are not the sole recovery source.

The [draft](../../RISE_V1_DEVELOPMENT_CARDS_DRAFT.md) remains untracked and unstaged. C07/MS-01 closure and original criteria are unchanged; G01–G11 remain UNVERIFIED mandatory MS-11/V1 checks. [Master Plan §18](../../docs/development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) remains NOT OWNER-ACCEPTED, team governance inactive and all 30 team cards PLANNED / NOT AUTHORIZED. No application, test, contract, card implementation or Git-history/index change is authorized or performed.

## Proposed team Harness transition — 2026-12-11

The previous Harness supported the owner-led prototype: Codex implemented and tested, Claude independently reviewed, and the owner decided acceptance. The proposed team Harness assigns one accountable human implementer and a different human peer reviewer to each authorized card. It uses Jira for tracking and GitLab MRs and CI for integration evidence. AI assistance is optional and subject to D-24. The exact replacement remains draft and inactive. Existing authorization and security controls continue to apply. C07 closure, the frozen contract and the G01–G11 obligations are unchanged.

### Governing inputs and Harness inventory

The working copies below were read and their SHA-256 digests verified on 2026-12-11. The planning documents record prior reported agreements and their own outstanding exact-revision checks. These hashes identify files and grant no adoption or implementation authority.

| Governing document | SHA-256 |
|---|---|
| [RISE-MASTER-00 v4](../../docs/development-plan/RISE_MASTER_PLAN_v4.md) | `d3aa098e79cd9ce23eb6178e9b6681e1218bca87cfea99096882247892d25745` |
| [RISE-DEVELOPMENT-CARDS-01 v3](../../docs/development-plan/RISE_DEVELOPMENT_CARDS_v3.md) | `915142a53c959b27c84220f8adfb55e0c2bec739ac95236d35d94c391503dd6b` |
| [RISE-TEAM-API-V1 v3](../../docs/contracts/RISE_TEAM_API_V1_v3.md) | `3c07db5e14fd8471485cae729f67c62691488796fb2ebccfa8b8946e8210a66e` |

The proposed Harness replaces the README, Engineering Policy, role notes, threat model, evidence format, TASK/SNAPSHOT/REVIEW templates and checker/regression suite at their existing paths. It adds [Development Workflow](DEVELOPMENT_WORKFLOW.md) and [Review Policy](REVIEW_POLICY.md) and retains this migration record with its history intact. The manifest lists 14 content files: one README, seven documents in `docs/`, one policy, three templates, one checker and one test file. `SHA256SUMS.txt` is separate and excludes itself.

### Regression and independent review record

The independent verdicts below were reported by the owner from Claude's reviews. The local file, Git and test checks are identified separately. Each result applies to its own candidate.

| Event | Result and provenance |
|---|---|
| Historical committed suite | 64 test definitions verified from source at `9081abe6630c942054dfc3335e0353c48bf338bc`. This revision was not rerun for finalization. |
| Initial full independent Harness audit | Claude reported FAIL. The suite had 79 successful tests and one error caused by the incorrectly named Evidence Format file. |
| Focused independent recheck | Claude reported all seven requested checks passed, 14/14 checksums matched, and 80/80 tests passed. The review covered file placement, integrity and regression. Complete Checker review and formal Harness acceptance were outside its scope. H-01, H-02, H-03, M-01 and the filename portion of M-03 were reported resolved. |
| First Checker correction package | Codex implemented the changes. Claude then reported independent technical PASS with 95/95 tests. M-02, L-01, L-02, L-04 and the required LOCAL_MODEL evidence-tier gap were resolved. N-01 terminology was corrected in that package. |
| Final Checker correction package | Codex implemented C-01 supplementary-check handling and C-02 CLI exit-code clarification. Claude then reported independent technical PASS with 99/99 tests. Codex verified the reviewed Checker, test, Evidence Format and README hashes against the working files. |
| Review Policy governance audit | Claude reported independent technical governance PASS. |
| Final documentation correction package | Codex applied RP-02 through RP-04 and recorded RP-01 as open. Claude reported independent technical PASS with 99/99 tests. Codex separately ran the local 99-test suite with no failures, errors or skips. |

Codex directly verified the historical 12-entry manifest against committed files and reran the working-tree suite before this finalization on 2026-12-11: 99 tests passed with no failures, errors or skips. The owner reported no unresolved mandatory technical blockers in the reviewed candidates. Exact-revision review of the finalized files remains pending.

RP-01 remains open. The team must explicitly record the pre-CI merge procedure and its approval authority before any pre-CI merge can proceed. C-03 (filesystem protection limits) and C-04 (invalid exit-code data types) remain documented residual limitations without formal risk acceptance.

**F-01 (Nit, nonblocking).** The supplied independent finding cites `tools/evidence_check.py:276` and `EVIDENCE_FORMAT.md:108,110` in the reviewed candidate. Optional `blocker` information is validated and noted only for AUTOMATED checks. A supplementary HUMAN_OBSERVED check marked BLOCKED can remain structurally consistent with an empty `blocker` string. The reviewer found no regression. The documentation wording could be read as requiring a nonempty `blocker` for every observation method. F-01 remains open without formal risk acceptance. Checker behavior is unchanged.

Root `AGENTS.md`, `CLAUDE.md` and `README.md` still need reconciliation. The manifest had four expected mismatches before the documentation correction package and seven before finalization. This finalization regenerates it from the 14 expected content files. Exact-revision acceptance of the governing documents, independent review of the assembled Harness, formal team acceptance and activation remain pending. No card authorization follows from this transition record.

### Previous Harness and historical links

The previous committed Harness is recoverable from `9081abe6630c942054dfc3335e0353c48bf338bc` (`docs: preserve reviewed RISE assistant team planning baseline`). All 12 entries in that commit's Harness manifest were verified against the committed bytes. Inspect its contents read-only with `git ls-tree -r 9081abe6630c942054dfc3335e0353c48bf338bc -- harness` and `git show 9081abe6630c942054dfc3335e0353c48bf338bc:harness/SHA256SUMS.txt`. For an authorized recovery, extract the required committed files into a separate approved local directory and verify the saved manifest against them before restoring any path. Compare with current files and preserve later edits before any scoped replacement. Also consult the root entry points at that commit for the matching historical instructions. These Git references recover the committed snapshot only. Intermediate uncommitted versions require separately verified copies.

The four historical Markdown links below are broken in the current tree. The file blobs and both section anchors were verified at the same commit. In the table, `<commit>` means the full SHA above. Use `git show <commit>:<path>` for the recovered text. The original links and prose above remain as historical records.

| Historical reference | Verified path in the commit and section |
|---|---|
| Team documentation integration change report | `docs/tasks/RISE_TEAM_PLAN_CHANGE_REPORT.md` |
| FA-13–FA-17 cleanup change-report section | `docs/tasks/RISE_TEAM_PLAN_CHANGE_REPORT.md`, § “FA-13–FA-17 final audit cleanup — latest correction pass” (line 223) |
| Historical V1 cards draft | `RISE_V1_DEVELOPMENT_CARDS_DRAFT.md`, SHA-256 `c6b0f80f8d66847be69b874755ba08506dfc331b92f5f78a72a31f5fe8c1b3c9` |
| Previous Master Plan §18 | `docs/development-plan/00_MASTER_PLAN.md`, § “18. RISE team delivery revision — DRAFT” (line 1124) |

Private recovery set `HARNESS-DOCS-TRANSITION-2026-12-11-w4o83c0u` holds the byte-verified copies of `DEVELOPMENT_WORKFLOW.md`, `REVIEW_POLICY.md` and `MIGRATION_MATRIX.md` from before the documentation correction package. The corresponding entries in the pre-finalization manifest identify those versions. Private recovery set `HARNESS-FINALIZATION-2026-12-11-iw95br2t` holds hash-verified copies of all three documents and the manifest from immediately before finalization. The owner-controlled recovery directory holds both locators. Recheck hashes and later edits before authorized restoration.
