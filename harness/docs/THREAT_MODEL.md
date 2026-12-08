# Harness threat notes

Normative restrictions live only in `harness/policy/ENGINEERING_POLICY.md`.

Assets are source/confidentiality, credentials, original requirements, review evidence and release integrity. Relevant threats include instruction injection from repository/tool/download content, excessive agent permissions, secret leakage through logs or ignored artifacts, forged execution/approval records, stale review identities, omitted dirty/generated inputs, and weakened tests or criteria.

Use actual least-privilege filesystem/network boundaries where available, scoped owner authorization, protected-file exclusions, independent review and preserved criteria. Read-only prompts are not OS enforcement. Worktrees do not supply ignored local agreements. Recovery copies need safe storage; `/private/tmp` can be purged. Follow policy §3 before overwriting instructions.

The checker never opens manifest targets or executes recorded commands; reported hashes, observer/reviewer names, independence flags and owner references cannot authenticate reality. A fabricated but well-formed record may look consistent. A digest does not prove a complete inventory. Reviewers must inspect actual artifacts and execution evidence, and the owner must give a real decision for the reviewed snapshot. Nonzero checker diagnostics are not acceptance gates.

Both agents may miss defects. Future agent loading is not proven by an entry-point link. Cloud developer-agent access to confidential data still needs owner authorization and applicable data-owner policy; RISE-specific organizational permission is additionally required only if its data or future adoption is proposed; local product inference does not settle it. No production, universal confidentiality, GPU cancellation or platform-support guarantee is made.


## Proposed team coordination risks

Parallel cards can disagree about shared contracts, permission defaults, cancellation, profile limits or final reviewed SHA even without textual merge conflicts. One accountable writer per card, separate human reviewer, independent Claude review, pinned interface/dependency identities and temporary merge coordination reduce this risk. Green CI/Jira status does not authorize implementation/release. Branches/worktrees do not enforce security or carry all ignored inputs.

Authentication/project/run IDs must not leak content or substitute for authorization; provider capability declarations and local/mock evidence do not establish actual RISE behavior. Real model/endpoint/topology/profile changes require affected validation. Preserve G01–G11 before pilot/deployment and native write approval; no permanent domain owner or new developer-agent data disclosure permission is introduced.
