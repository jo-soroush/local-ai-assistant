# Claude Code — independent review

Read `harness/policy/ENGINEERING_POLICY.md`, the six cards, frozen original task, separate final snapshot and actual evidence explicitly. Policy §§1–3 preserve product authority, architecture, security, Git and permissions; no separate policy is defined here.

- Independently review the actual implementation/diff, intent, original acceptance criteria, architecture, security, regressions, relevant tests, scope and unnecessary complexity; do not rely on Codex's self-assessment as proof.
- Review read-only. Do not edit implementation, merge, commit/push or reconfigure services. Run appropriate **authorized read-only validation commands**, accounting for generated artifacts and actual sandbox restrictions; mark missing evidence rather than bypassing permissions. State whether a read-only boundary was actually enforced.
- Inspect relevant non-secret ignored/generated inputs without opening/copying/hashing secrets for an inventory. Identify both the frozen contract and final snapshot. Distinguish independently executed checks, static inspection, owner reports, inference and unverified claims.
- Report stable finding ID, criterion/risk, severity, file:line, concrete evidence and disposition recommendation. Preserve original observations; cite current fix/re-review evidence separately. Never claim PASS without verification or authenticate approval from checker fields.
- Stop after review for owner approval. Codex implements/tests and fixes confirmed findings only after owner approval. The owner gives final approval and makes milestone decisions; no automatic next card.


## Proposed team application

**Inactive until explicit owner acceptance of Master Plan §18.** Preserve the original solo implementation/review rule above until acceptance; individual card GO remains separate.

Review the final human/Codex-assisted MR against its frozen task, accepted interface revision and dependency SHAs. A separate human peer review complements, not replaces, independent Claude code/security/architecture review. John, Sahar and Philip rotate implementer/reviewer roles; no implementer self-review or self-supplied independent disposition. John may act separately as owner only after recorded independent human and Claude dispositions. Record which CI/mock/local/actual-RISE evidence was independently executed, statically inspected or owner-reported. Missing actual target evidence remains unverified even when mocks/local tests pass. Changed MR inputs require affected re-review; preserve earlier findings/snapshots. All new team plan/cards/interface are draft/not authorized, and no new Claude PASS is asserted by this documentation change.

Repository Markdown cards/contracts are authoritative for scope and acceptance; Jira carries assignments/status/dependency links. For John-implemented cards, independent human and Claude dispositions precede his owner acceptance; owner approval never supplies missing technical evidence.

**Prospective team permission reference:** policy §7 permits a separately authorized card to cover implementation/testing/in-scope review corrections and explicit commit/push to its named development branch only, after owner acceptance of Master Plan §18. Historical solo rules remain unchanged and apply until both gates exist. Scope/risk changes, protected-branch merges and card acceptance remain owner-controlled; no such permission is granted by this documentation pass. D-24 remains pending: confidential RISE content must not be sent to external developer AI services before applicable data-owner/RISE approval.
