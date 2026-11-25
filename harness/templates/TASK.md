# Frozen Task Contract — before implementation

May be a concise section preserving the unchanged owner request; JSON/checker use is optional.

- Task ID / revision:
- Owner request reference; date only if known (do not invent approval/timestamp):
- Original six-card/approved milestone scope and exact acceptance references:
- Baseline HEAD / relevant pre-existing changes:
- Allowed paths / forbidden paths / non-goals:
- Permissions: file changes, network/cloud disclosure, dependencies, sensitive actions:
- Required behavior and relevant threat boundaries / negative cases:
- Required checks: each name, exact command or observation procedure, cwd, evidence method, expected criterion (at least one check if using the optional checker):
- Required independent review / owner and security gates:
- Expected artifact categories and identity method (not future digests):
- Recovery reference / rollback / scope-change procedure:
- Frozen contract reference or canonical JSON digest:

Freeze before implementation. Any scope/criteria revision needs explicit owner approval and preserves the original. **No final snapshot ID or artifact manifest belongs in this frozen contract.** Capture them later in `harness/templates/SNAPSHOT.md`, referencing this contract. For optional checker field names and canonical digests, see `harness/docs/EVIDENCE_FORMAT.md`.
