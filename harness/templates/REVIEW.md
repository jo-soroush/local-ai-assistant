# Independent Review and owner decision

- Task ID / frozen contract reference or hash:
- Final reviewed snapshot reference or hash (not just HEAD):
- Reviewer identity/reference and actual read-only boundary/limits:
- Commands/evidence independently checked versus merely inspected or owner-reported:
- Original criteria, scope, architecture, security, regression and non-secret ignored/build input coverage:
- Findings: stable ID, criterion/risk, mandatory criterion or optional suggestion, severity, file:line, original observation/snapshot and concrete evidence:
- Disposition: OPEN / FIXED / NOT_APPLICABLE / DEFERRED / ACCEPTED_RISK / UNVERIFIED:
  - FIXED: fix reference, current fix snapshot, executed verification/re-review evidence; retain the old observation.
  - NOT_APPLICABLE: evidence/rationale and current reviewed snapshot.
  - DEFERRED: owner authorization reference, rationale and destination; never satisfies an unmet mandatory criterion.
  - ACCEPTED_RISK: owner reference/rationale, only where the original project gate permits; never waives a mandatory safety gate.
- Reason for reopening settled evidence, if any:
- Review conclusion: FAIL / BLOCKED / UNVERIFIED / READY_FOR_OWNER, with limitations:
- **Separate owner decision**: PENDING if absent; otherwise actual owner/request reference and identified contract/snapshot. Date only if known; never invent a signature or approval.

A reviewer/owner label or digest is reported data, not authenticated identity or cryptographic attestation. Independent review and owner approval are required even for small tasks; the optional checker cannot supply either. See `harness/docs/EVIDENCE_FORMAT.md` if using JSON.
