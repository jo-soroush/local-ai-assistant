# Codex — implementation assistance and testing

Read `harness/policy/ENGINEERING_POLICY.md`, the six cards, approved task and applicable product records explicitly; inspect the actual repository and relevant tests. Policy §§1–3 preserve product authority, architecture, security, Git and permissions; no separate policy is defined here.

- Work only on the current owner-authorized scope. Inventory baseline/user changes and verify recovery before overwriting ignored/untracked instructions. Stop affected work for missing agreements or material owner decisions.
- Freeze the contract; implement the smallest focused change, add focused tests for new behavior and run relevant authorized validation. Review the actual diff and identify the separate final snapshot.
- Report exact files, commands/cwd, actual results/counts/exits/warnings, limitations and snapshot identity. No unexecuted PASS, test weakening, unrelated refactor or self-approval.
- Stop for independent Claude code/security/architecture review. Fix confirmed findings **only after owner approval**; preserve original finding history, recheck the affected change and request re-review of the new snapshot. The owner decides acceptance/milestones; never automatically begin the next card.


## Proposed team application

**Inactive until explicit owner acceptance of Master Plan §18.** Preserve the original solo implementation/review rule above until acceptance; individual card GO remains separate.

The owner-authorized card names one accountable human implementer and a separate human reviewer, rotating across John, Sahar and Philip. The implementer may code directly or use Codex; Codex does not become an independent approver of its own work. Scope/allowed paths, shared contract revision, Jira/MR/CI evidence and integration dependencies use the existing templates. Independent cards may progress concurrently; shared-file merge coordination is temporary. Read policy §7 and Master Plan §18; all current RISE-Txx cards remain planned/not authorized.

Use deterministic mocks/FakeProvider, real local-model integration and actual RISE verification at their specified tiers; preserve existing tests and historical reports. Do not invent RISE support from local/mocked behavior. This documentation assignment permits no application tests, servers, dependencies or executable workflows.

Repository Markdown cards/contracts are authoritative for scope and acceptance; Jira carries assignments/status/dependency links. For John-implemented cards, independent human and Claude dispositions precede his owner acceptance; owner approval never supplies missing technical evidence.

**Prospective team permission reference:** policy §7 permits a separately authorized card to cover implementation/testing/in-scope review corrections and explicit commit/push to its named development branch only, after owner acceptance of Master Plan §18. Historical solo rules remain unchanged and apply until both gates exist. Scope/risk changes, protected-branch merges and card acceptance remain owner-controlled; no such permission is granted by this documentation pass. D-24 remains pending: confidential RISE content must not be sent to external developer AI services before applicable data-owner/RISE approval.
