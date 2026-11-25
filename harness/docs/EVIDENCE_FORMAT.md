# Optional reported-evidence format

The Markdown templates remain usable without JSON. This optional format checks consistency of **reported** records only. No execution, filesystem inventory, identity, permission, signature or approval is authenticated. Do not include prompt/source/secret payloads. Paths inside artifact_manifest are labels; the checker never opens them.

## Identities and three inputs

`record_digest(record)` in tools/evidence_check.py computes SHA-256 of UTF-8 JSON with `sort_keys=True`, `separators=(",", ":")`, `ensure_ascii=False`, `allow_nan=False`. This is canonical **payload** identity, not a raw file hash or signature. Different whitespace in a JSON input does not change it. Git/artifact digests must be full lowercase hexadecimal, not arbitrary labels.

1. Freeze the contract before implementation. Compute **contract_id = record_digest(contract)**. It must not contain snapshot_id or artifact_manifest; no future output digest is knowable here.
2. After implementation create the snapshot with task_id, contract_id and the final artifact_manifest. Compute **snapshot_id = record_digest(snapshot)**. Do not store this ID inside its own snapshot payload.
3. Evidence and its review cite both IDs. Each check cites the current snapshot_id. Any changed relevant input changes the applicable snapshot; do not rewrite the contract or historical findings to match it.

### Contract fields

- task_id: nonempty task/revision identifier; baseline_commit: full 40/64-character Git object ID.
- criteria: nonempty unique list of original acceptance references.
- required_checks: nonempty list of unique name, exact command/procedure, method. Include at least one real scoped check even for documentation work (for example a static scope inspection). INFERENCE cannot satisfy a required criterion.
- Scope, permissions, owner-request reference, recovery and other template fields remain necessary where applicable, as Markdown or additional JSON fields. The checker does **not** verify their adequacy or owner authorization.

### Snapshot fields

- task_id and contract_id reference the frozen task.
- artifact_manifest: nonempty object of relevant non-secret artifact names to full 64-character SHA-256 digests. Record actual source/instruction/dirty/ignored/generated inputs relevant to the claim and exclusions, actual HEAD/dirty state and runtime identity limits alongside it. The checker cannot prove completeness or read files to verify these values.

### Evidence fields

- task_id, contract_id, snapshot_id; checks and findings lists; review object; owner_decision object.
- Each check: unique name, exact command/procedure, method, snapshot_id, result (PASS/FAIL/BLOCKED/UNVERIFIED), and nonempty safe evidence/reference. Every reported failing check is retained, including additional checks not in required_checks; a wrong/stale record must not hide it. A reported nonzero command exit is conservatively surfaced as a failure diagnostic; project review still classifies environment failures separately.
- AUTOMATED checks have an integer exit_code (not a boolean) for executed PASS/FAIL results. For unexecuted BLOCKED/UNVERIFIED checks omit exit_code; never invent an exit. Contradictory result/exit records are rejected. Non-automated observations omit exit_code and require observer/source attribution.
- Methods: AUTOMATED, HUMAN_OBSERVED, STATIC_INSPECTION, OWNER_REPORTED, INFERENCE. Policy §5 maps these to new handoff descriptions; historical VERIFICATION.md labels/classifications are unchanged. OWNER_REPORTED cannot silently replace direct observation or an automated check. INFERENCE is not verified PASS evidence.
- Each finding: unique id, original observed snapshot_id (may be older), severity LOW/MEDIUM/HIGH/CRITICAL, criterion/risk, original evidence, mandatory boolean and disposition. A mandatory failure or open High/Critical cannot be concealed as an optional suggestion. The checker trusts reported classifications; only review of original criteria can validate them.
- FIXED additionally needs fix_reference, verification and current fix_snapshot_id; the original observation stays intact. NOT_APPLICABLE needs rationale and current reviewed_snapshot_id. DEFERRED needs rationale, destination and owner_reference; ACCEPTED_RISK needs rationale and owner_reference. Mandatory unmet findings remain incomplete under either disposition. UNVERIFIED mandatory findings block; OPEN mandatory/severe findings fail. Optional suggestions do not become mandatory failures automatically. Original project gate exceptions must be assessed by the owner/reviewer, not inferred by this checker.
- review: contract_id, snapshot_id, nonempty reviewer identity/reference and evidence/reference, independent exactly true, and conclusion READY_FOR_OWNER/FAIL/BLOCKED/UNVERIFIED. Identity/independence are **self-reported**, not authenticated. The checker verifies field presence and consistency only.
- owner_decision: use `{"status":"PENDING"}` if no real decision exists. A reported APPROVED/REJECTED decision additionally needs owner identity/reference, actual decision reference, contract_id and snapshot_id. It does not become authenticated by being recorded. Do not invent a date, signature or approval; review and owner decisions are separate.

Duplicate JSON keys at any depth, duplicate check/finding IDs, malformed types, non-JSON numeric constants, deep/oversized input, empty required checks and stale references are rejected. FAIL diagnostics take precedence when recorded failures coexist with structural/incomplete evidence; both reasons are retained. An unreadable/unparseable file produces BLOCKED because its records cannot be assessed.

CLI diagnostic exits are 1 FAIL, 2 BLOCKED, **3 CONSISTENT_NOT_ATTESTED**. There is no approving/zero diagnostic outcome, even if an input asserts owner approval. Help/argument handling is not a diagnostic result. Never treat this tool as a successful CI/release gate. Prefer the normal concise Markdown handoff unless structured comparison is useful.

## Synthetic example — not project execution evidence

The following three JSON blocks are a consistent illustrative contract, a later snapshot and evidence. They are not actual tests, a real review or an owner decision. Synthetic artifact hashes demonstrate syntax only. Store separately only if exercising the optional checker; do not use them as project acceptance evidence.

Contract (frozen first):

```json
{
  "task_id": "EXAMPLE-ONLY",
  "baseline_commit": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "criteria": [
    "Owner-approved original criterion reference"
  ],
  "required_checks": [
    {
      "name": "inspect",
      "command": "Inspect the synthetic diff for allowed-path changes",
      "method": "STATIC_INSPECTION"
    }
  ]
}
```

Snapshot:

```json
{
  "task_id": "EXAMPLE-ONLY",
  "contract_id": "d6569f5d468e6a46fb2e0875e7a42961bd824cf0f2e3f5d8cb44e916bab21de8",
  "artifact_manifest": {
    "synthetic.txt": "18c4f85a180cf29ddc1f8e3a3143ff54d643d1c306dbe610f4f70482632071d4"
  }
}
```

Evidence:

```json
{
  "task_id": "EXAMPLE-ONLY",
  "contract_id": "d6569f5d468e6a46fb2e0875e7a42961bd824cf0f2e3f5d8cb44e916bab21de8",
  "snapshot_id": "0f9cef97703e08d9d2c18d58bc6c0d864e076ff2953aca449d3a49dc775fb3fa",
  "checks": [
    {
      "name": "inspect",
      "command": "Inspect the synthetic diff for allowed-path changes",
      "method": "STATIC_INSPECTION",
      "result": "PASS",
      "observer": "Example reviewer (fictional)",
      "evidence": "Example only, not executed project evidence",
      "snapshot_id": "0f9cef97703e08d9d2c18d58bc6c0d864e076ff2953aca449d3a49dc775fb3fa"
    }
  ],
  "findings": [],
  "review": {
    "contract_id": "d6569f5d468e6a46fb2e0875e7a42961bd824cf0f2e3f5d8cb44e916bab21de8",
    "snapshot_id": "0f9cef97703e08d9d2c18d58bc6c0d864e076ff2953aca449d3a49dc775fb3fa",
    "reviewer": "Example independent reviewer (fictional)",
    "independent": true,
    "conclusion": "READY_FOR_OWNER",
    "evidence": "Example only, not an actual review"
  },
  "owner_decision": {
    "status": "PENDING"
  }
}
```

From the repository root, with task authorization: `python3 -B harness/tools/evidence_check.py CONTRACT.json SNAPSHOT.json EVIDENCE.json`. These illustrative records yield CONSISTENT_NOT_ATTESTED, exit 3, not approval.
