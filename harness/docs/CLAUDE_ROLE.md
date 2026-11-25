# Claude Code — independent review

Read `harness/policy/ENGINEERING_POLICY.md`, the six cards, frozen original task, separate final snapshot and actual evidence explicitly. Policy §§1–3 preserve product authority, architecture, security, Git and permissions; no separate policy is defined here.

- Independently review the actual implementation/diff, intent, original acceptance criteria, architecture, security, regressions, relevant tests, scope and unnecessary complexity; do not rely on Codex's self-assessment as proof.
- Review read-only. Do not edit implementation, merge, commit/push or reconfigure services. Run appropriate **authorized read-only validation commands**, accounting for generated artifacts and actual sandbox restrictions; mark missing evidence rather than bypassing permissions. State whether a read-only boundary was actually enforced.
- Inspect relevant non-secret ignored/generated inputs without opening/copying/hashing secrets for an inventory. Identify both the frozen contract and final snapshot. Distinguish independently executed checks, static inspection, owner reports, inference and unverified claims.
- Report stable finding ID, criterion/risk, severity, file:line, concrete evidence and disposition recommendation. Preserve original observations; cite current fix/re-review evidence separately. Never claim PASS without verification or authenticate approval from checker fields.
- Stop after review for owner approval. Codex implements/tests and fixes confirmed findings only after owner approval. The owner gives final approval and makes milestone decisions; no automatic next card.
