# Implementation Snapshot — after implementation

Team-specific fields below apply only after explicit owner acceptance of Master Plan §18; original solo roles remain unchanged until then. Card authorization and owner acceptance remain separate.

Separate from the frozen Task Contract; may be a separate section in the same concise handoff.

- Accountable implementer / Jira-MR / exact MR head and base; consumed contract/dependency revisions:
- CI artifacts and actual mock/local/RISE test-tier results; profile identity and external verification gaps:
- Concurrent integration changes and checks/reviews affected by later commits:
- Task ID / frozen contract reference or hash:
- Actual HEAD / dirty state / capture time (only if known):
- Actual changed files/diff:
- Relevant non-secret instruction/source/ignored/generated inputs and final SHA-256 digests:
- Relevant symlink targets without following into protected/out-of-scope content:
- Exclusions, runtime/build identity limits and artifact inventory limits:
- Actual commands/procedures, cwd, environment, exits/counts/warnings and results, each linked to this snapshot:
- Final snapshot reference/digest (computed after its payload is complete, never inside a self-hashed JSON payload):

Do not read/hash secret files for inventory. HEAD alone does not identify dirty or ignored artifacts. The optional checker computes snapshot_id from canonical snapshot JSON, which contains task_id, contract_id and artifact_manifest but **not** its own snapshot_id. The frozen contract remains unchanged. See `harness/docs/EVIDENCE_FORMAT.md`.
