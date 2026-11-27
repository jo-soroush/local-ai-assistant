# RISE — Installed Dual-Agent Engineering Harness

[Back to Main README](../README.md)

This is the owner's selected development harness: Codex implements/tests; Claude independently reviews; the owner gives final approval and makes milestone decisions. It is not part of the application, a second roadmap, or a production/security certification.

Read [Engineering Policy](policy/ENGINEERING_POLICY.md) explicitly, then the appropriate [Codex role](docs/CODEX_ROLE.md) or [Claude role](docs/CLAUDE_ROLE.md). Root AGENTS.md/CLAUDE.md are entry points. Package-relative references resolve from `harness/`; product paths such as `docs/VERIFICATION.md` resolve from the repository root.

The [six-card document](../RISE_LOCAL_AI_ASSISTANT_6_CARDS.md) governs C01–C06/M1–M4. The owner-adopted [Master Plan](../docs/development-plan/00_MASTER_PLAN.md) is the independent personal project’s working roadmap. CI is mandatory for V1 completion; each milestone still needs its own authorization. RISE is not the project owner or sponsor; its organizational approval matters only for proposed future adoption. See the [Main README milestone status](../README.md#milestone-status). The [C07 contract](../docs/tasks/C07_TASK_CONTRACT.md) records the owner’s bounded C-09 streaming/cancellation authorization. This README does not reinterpret or override the Engineering Policy or grant further authorization.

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
