# Codex — implementation and implementation testing

Read `harness/policy/ENGINEERING_POLICY.md`, the six cards, approved task and applicable product records explicitly; inspect the actual repository and relevant tests. Policy §§1–3 preserve product authority, architecture, security, Git and permissions; no separate policy is defined here.

- Work only on the current owner-authorized scope. Inventory baseline/user changes and verify recovery before overwriting ignored/untracked instructions. Stop affected work for missing agreements or material owner decisions.
- Freeze the contract; implement the smallest focused change, add focused tests for new behavior and run relevant authorized validation. Review the actual diff and identify the separate final snapshot.
- Report exact files, commands/cwd, actual results/counts/exits/warnings, limitations and snapshot identity. No unexecuted PASS, test weakening, unrelated refactor or self-approval.
- Stop for independent Claude code/security/architecture review. Fix confirmed findings **only after owner approval**; preserve original finding history, recheck the affected change and request re-review of the new snapshot. The owner decides acceptance/milestones; never automatically begin the next card.
