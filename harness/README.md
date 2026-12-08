# RISE — Installed Dual-Agent Engineering Harness

[Back to Main README](../README.md)

This is the owner's selected development harness: Codex implements/tests; Claude independently reviews; the owner gives final approval and makes milestone decisions. It is not part of the application, a second roadmap, or a production/security certification.

Read [Engineering Policy](policy/ENGINEERING_POLICY.md) explicitly, then the appropriate [Codex role](docs/CODEX_ROLE.md) or [Claude role](docs/CLAUDE_ROLE.md). Root AGENTS.md/CLAUDE.md are entry points. Package-relative references resolve from `harness/`; product paths such as `docs/VERIFICATION.md` resolve from the repository root.

**Historical baseline applicability.** The [six-card document](../RISE_LOCAL_AI_ASSISTANT_6_CARDS.md) governs C01–C06/M1–M4. The owner-adopted [Master Plan](../docs/development-plan/00_MASTER_PLAN.md) is the independent personal project’s working roadmap. CI is mandatory for V1 completion; each milestone still needs its own authorization. RISE is not the project owner or sponsor; its organizational approval matters only for proposed future adoption. See the [Main README milestone status](../README.md#milestone-status). The [C07 contract](../docs/tasks/C07_TASK_CONTRACT.md) records the owner’s bounded C-09 streaming/cancellation authorization. This README does not reinterpret or override the Engineering Policy or grant further authorization.

## Practical use

1. Freeze approved scope/criteria/baseline in [task contract template](templates/TASK.md) or the unchanged owner request. Never freeze a future implementation digest.
2. Implement minimally and execute relevant authorized checks. Record actual results and the final [snapshot template](templates/SNAPSHOT.md), referencing the frozen contract separately.
3. Claude reviews the actual snapshot using [review template](templates/REVIEW.md). Codex fixes confirmed findings only after owner approval; the owner decides final acceptance of the reviewed snapshot.

Three short sections in one handoff are sufficient for small tasks. Worktrees are optional. Required reviews, original criteria and security/owner gates always remain. See policy §3 for hash-verified recovery and clean-checkout provisioning of ignored/untracked agreements. Nothing here grants new network, file, cloud-agent or Git permissions.

## Optional checker — not approval

The checker is a local consistency diagnostic, not a runner, attestation or acceptance authority. Its schema and synthetic example are in [Evidence Format](docs/EVIDENCE_FORMAT.md). With task authorization, from the repository root:

```sh
python3 -B -m unittest discover -s harness/tests -v
python3 -B harness/tools/evidence_check.py CONTRACT.json SNAPSHOT.json EVIDENCE.json
```

CLI exits: **1 FAIL**, **2 BLOCKED**, **3 CONSISTENT_NOT_ATTESTED**. There is deliberately no zero/success exit. Inspect the structured result; never wire it to automatic approval or reinterpret 3 as a passed project gate. The JSON format is optional, not a second mandatory evidence ledger.

Application tests are documented in the [Main README](../README.md#tests) and component READMEs; run them only for relevant authorized work. The extension suite compiles into ignored `out/`; some product tests need local sockets. No dependency install, sandbox bypass or service restart is implied. Harness tests do not substitute for product tests, GUI observations, independent review or owner approval.

[SHA256SUMS.txt](SHA256SUMS.txt) records SHA256 hashes for the current harness files except itself and verifies their byte identity. Update the affected entries after file changes; every entry must pass verification. A passing hash check provides no security certification or approval. [Migration Matrix](docs/MIGRATION_MATRIX.md) records scoped repairs/recovery and requirement coverage; it is not a second policy. [Threat Model](docs/THREAT_MODEL.md) records residual risks. Actual agent loading, OS/network enforcement, confidential external processing authorization and final acceptance require their own evidence/owner decisions.


## Proposed three-developer workflow

**Reviewed proposal — NOT OWNER-ACCEPTED; effective only after explicit owner acceptance of Master Plan §18.** The owner-reported audit readiness does not activate team governance. Until acceptance the original implementation rule above remains in force; every card separately needs owner GO. [Master Plan §18](../docs/development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) owns the complete backlog, capability traceability, dependencies and rotating assignments. John, Sahar and Philip have no permanent technical domains. One owner-authorized card has one accountable human implementer, working directly or with Codex assistance, and a separate human reviewer plus independent read-only Claude review. Disjoint ready cards can proceed in parallel after contracts are accepted and the cards authorized. Shared-file coordination/merge order is temporary and rotates.

Repository Markdown card/accepted technical contract → Jira assignment/status/dependency links → GitLab MR → implementation and authorized evidence → human peer review plus independent Claude review → applicable CI → owner decision for exact reviewed snapshot. No automatic merge/deploy/push. Changed commits/contracts/dependencies require affected recheck/re-review. For initial CI bootstrap record reviewed local checks and require the new pipeline itself to pass. Retain the three existing logical records. Markdown cards/contracts own scope and acceptance; Jira/MR links do not replace them. John-implemented cards require independent human and Claude dispositions before his owner acceptance; see policy §7.

Tests use mocks/FakeProvider, our real local model and actual RISE server, with explicit tiers. Unknown final model does not block unrelated authorized work. RISE-dependent checks stay UNVERIFIED/BLOCKED until actual target evidence; local/mock PASS is never RISE PASS. Every new card is PLANNED / NOT AUTHORIZED; this documentation pass does not run tests, create workflows or open a milestone.

After explicit §18 acceptance, a separate written card GO may grant its assigned developer implementation/testing/in-scope corrections. Commit/push requires an express grant for the named development branch only; see [policy §7](policy/ENGINEERING_POLICY.md#7-proposed-team-governance-and-final-testing-decision). Owner control remains over protected-branch merges, scope changes, accepted risks and card acceptance. Historical solo rules still apply until activation and the explicit grant.

[D-22 and D-24](../docs/development-plan/00_MASTER_PLAN.md#188-decisions-external-blockers-and-release-gates) remain pending. D-22 requires a separate bounded C-09 authorization before T07/T08/T09 authentication/project-policy infrastructure work; baseline acceptance is not an unrestricted Enterprise GO or permission for remote deployment. D-24 requires applicable data-owner/RISE approval before confidential RISE content is sent to Codex, Claude or other external developer AI services. Neither this harness nor local application inference provides that clearance.
