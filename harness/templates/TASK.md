# Frozen Task Contract — before implementation

Team-specific fields below apply only after explicit owner acceptance of Master Plan §18; original solo roles remain unchanged until then. Card authorization and owner acceptance remain separate.

May be a concise section preserving the unchanged owner request; JSON/checker use is optional.

- Primary accountable human implementer / separate human reviewer (provisional until owner confirms); Codex assistance and independent Claude role:
- Jira key / GitLab branch-MR reference (PENDING if absent); accepted interface revision and integration dependency SHAs:
- Parallel-card/shared-file coordination and temporary merge order; readiness is not implementation authorization:
- Required test tiers: deterministic mocks/FakeProvider, actual local model, actual RISE; external access gates and no tier substitution:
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

Prospective team authorization fields (only after §18 acceptance): exact designated repository/development branch; whether commit/push and in-scope review corrections are explicitly permitted; allowed tests/access; excluded protected merges/scope changes/risk acceptance. Omitted permissions remain ungranted. Record D-22 and D-24 applicability/decision evidence, not assumed approval.
