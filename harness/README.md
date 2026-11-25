# RISE — Installed Dual-Agent Engineering Harness

This is the owner's selected development harness: Codex implements/tests; Claude independently reviews; the owner gives final approval and makes milestone decisions. It is not part of the application, a second roadmap, or a production/security certification.

Read `policy/ENGINEERING_POLICY.md` explicitly, then the appropriate `docs/CODEX_ROLE.md` or `docs/CLAUDE_ROLE.md`. Root AGENTS.md/CLAUDE.md are entry points. Package-relative references resolve from `harness/`; product paths such as `docs/VERIFICATION.md` resolve from the repository root.

The six-card document governs C01–C06/M1–M4. The draft Master Plan applies only to owner-approved later scope. Its C-09/MS-01 streaming conflict requires an explicit owner decision before affected work; no roadmap is changed here. Current MS-00 status/evidence stays in the existing verification record. Do not start MS-01 through this harness maintenance task.

## Practical use

1. Freeze approved scope/criteria/baseline in `templates/TASK.md` or the unchanged owner request. Never freeze a future implementation digest.
2. Implement minimally and execute relevant authorized checks. Record actual results and the final `templates/SNAPSHOT.md`, referencing the frozen contract separately.
3. Claude reviews the actual snapshot using `templates/REVIEW.md`. Codex fixes confirmed findings only after owner approval; the owner decides final acceptance of the reviewed snapshot.

Three short sections in one handoff are sufficient for small tasks. Worktrees are optional. Required reviews, original criteria and security/owner gates always remain. See policy §3 for hash-verified recovery and clean-checkout provisioning of ignored/untracked agreements. Nothing here grants new network, file, cloud-agent or Git permissions.

## Optional checker — not approval

The checker is a local consistency diagnostic, not a runner, attestation or acceptance authority. Its schema and synthetic example are in `docs/EVIDENCE_FORMAT.md`. With task authorization, from the repository root:

```sh
python3 -B -m unittest discover -s harness/tests -v
python3 -B harness/tools/evidence_check.py CONTRACT.json SNAPSHOT.json EVIDENCE.json
```

CLI exits: **1 FAIL**, **2 BLOCKED**, **3 CONSISTENT_NOT_ATTESTED**. There is deliberately no zero/success exit. Inspect the structured result; never wire it to automatic approval or reinterpret 3 as a passed project gate. The JSON format is optional, not a second mandatory evidence ledger.

Application commands remain unchanged (run only for relevant authorized work, not merely for harness edits):

```sh
(cd backend && .venv/bin/python -m pytest -q)
(cd vscode-extension && npm run typecheck && npm test)
```

The extension suite compiles into ignored `out/`; some product tests need local sockets. No dependency install, sandbox bypass or service restart is implied. Harness tests do not substitute for product tests, GUI observations, independent review or owner approval.

`SHA256SUMS.txt` inventories all current harness files except itself; it proves byte identity only. `docs/MIGRATION_MATRIX.md` records scoped repairs/recovery and requirement coverage; it is not a second policy. `docs/THREAT_MODEL.md` records residual risks. Actual agent loading, OS/network enforcement, confidential external processing authorization and final acceptance require their own evidence/owner decisions.
