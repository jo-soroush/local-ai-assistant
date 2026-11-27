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
