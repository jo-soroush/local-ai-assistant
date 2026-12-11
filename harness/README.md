# RISE Local AI Coding Assistant — Engineering Harness

- **Revision:** 1.0 — proposed team Harness, 2026-12-11
- **Intended location:** `harness/README.md` (not `harness/tools/README.md`)
- **Status:** DRAFT FOR TEAM REVIEW — not effective until the replacement baseline is reviewed, verified and accepted under Engineering Policy §§1 and 8.

## Purpose and authority

This Harness supports human-led development of the existing RISE Local AI Coding Assistant by John, Sahar and Philip. It defines the development workflow, security boundaries, verification, independent human peer review and evidence required for integration. It is not the product's runtime Agent Engine, a second roadmap, a permission system or a security sandbox. It introduces no additional service or mandatory AI dependency.

Read the exact accepted Master Plan (RISE-MASTER-00 v4), Development Cards (RISE-DEVELOPMENT-CARDS-01 v3) and applicable Team API contract (RISE-TEAM-API-V1 v3; exact interface acceptance under T01). Resolve these by document identity and verified installed repository paths. The team-agreed direction does not establish acceptance of the exact revised documents. The nine technical domains support design; they cannot expand the approved card scope. Missing or conflicting governing inputs block affected work. Jira coordinates assignment, dependencies and status; GitLab holds source, MR, CI and review evidence. Neither grants authority by itself.

## 1. Read the Harness

All paths in the table are relative to `harness/`. Product paths are relative to the repository root unless explicitly stated otherwise.

| File | Purpose |
|---|---|
| [Engineering Policy](policy/ENGINEERING_POLICY.md) | Governing development rules, security invariants, permissions, quality gates and activation. Read first. |
| [Development Workflow](docs/DEVELOPMENT_WORKFLOW.md) | Prepare, implement, verify, review, integrate and close an authorized card. |
| [Review Policy](docs/REVIEW_POLICY.md) | Independent human review, findings, rechecks and separate acceptance. |
| [Threat Model](docs/THREAT_MODEL.md) | Product and development-process threats, residual risks and security evidence. |
| [Evidence Format](docs/EVIDENCE_FORMAT.md) | Evidence requirements and optional machine-readable schema v2. |
| [Codex Role](docs/CODEX_ROLE.md) / [Claude Role](docs/CLAUDE_ROLE.md) | Optional authorized AI implementation assistance / read-only review assistance. |
| `docs/MIGRATION_MATRIX.md` | Historical migration, recovery and provenance record; preserve unchanged, not an active policy. |
| [TASK](templates/TASK.md) / [SNAPSHOT](templates/SNAPSHOT.md) / [REVIEW](templates/REVIEW.md) | Reusable handoff templates, usable as sections in Jira/MR records. |
| [Evidence Checker](tools/evidence_check.py) / [Harness Tests](tests/test_evidence.py) | Optional reported-record consistency diagnostic and its regression suite. |
| `SHA256SUMS.txt` | Recorded file-byte integrity manifest; regenerate for the exact reviewed replacement set only. |

Use the root `AGENTS.md` and `CLAUDE.md` as entry points once reconciled with the accepted policy. Read the actual relevant source, tests, component READMEs and `docs/ARCHITECTURE.md`, `docs/LIMITATIONS.md` and `docs/VERIFICATION.md`. Do not infer implemented behavior from target-design documents.

## 2. Daily development

1. Select an executable card; verify start dependencies, applicable decisions and gates. Record the bounded authorization, baseline, allowed paths, tests, development branch, access and any commit/push permission in TASK. Assign one accountable human implementer and a different human peer reviewer. Aggregate parents are not implementation tasks.
2. Implement only authorized scope; preserve unrelated changes and coordinate shared-file integration under Master Plan §9. AI assistance is optional and subject to D-24. D-22 requires written bounded authorization before affected authentication/project-policy work. Do not treat card selection or a green test as permission.
3. Run applicable checks, inspect the actual diff and record actual results, candidate identity and remaining gaps in SNAPSHOT. Never weaken a test, omit a failed attempt or substitute a lower evidence tier for a required target check.
4. A separate human reviewer examines the final candidate and records REVIEW, findings and disposition. Authorized AI review is supplemental only. Fix confirmed in-scope findings within authorization; new scope or access requires the applicable approval. Recheck and review affected changes when the MR head or consumed dependency changes.
5. Integrate through the authorized GitLab MR process with non-author human approval and applicable mandatory CI. Before CI is operational, follow the approved transition procedure and record reproducible local checks; T02 establishes the blocking pipeline. Record card acceptance separately from merge and release. Update Jira and stop at the authorized boundary; do not start another card automatically.

Keep one logical TASK, SNAPSHOT and REVIEW record per work unit; reuse Jira/MR sections and safe evidence links rather than maintaining a parallel ledger. The templates and optional JSON are not extra approval gates.

## 3. Execute applicable checks

Use the approved existing environment and the canonical commands below. Each row specifies its working directory. Do not install dependencies, bypass sandbox restrictions or disrupt services merely to obtain a passing result. Record actual commands, exit codes, available counts, evidence references, environment and candidate identity. Some product tests require loopback sockets; a restricted environment is not proof of a product failure or a PASS. Consult Engineering Policy §5 and Development Workflow §5 for applicability and approved platform equivalents.

| Working directory | Command |
|---|---|
| `backend/` | `.venv/bin/python -m pytest -q` |
| `vscode-extension/` | `npm run typecheck` |
| `vscode-extension/` | `npm test` |
| Repository root | `python3 -B -m unittest discover -s harness/tests -v` |

Keep deterministic/mock (including FakeProvider), real local-model and actual approved RISE-target evidence distinct. A mock/local PASS cannot establish target compatibility, security, capacity or inference cancellation. G01–G11 remain mandatory and UNVERIFIED until qualifying manual results are recorded; T25 and T27 govern their final acceptance. Preserve the frozen C07 contract, approved C07-REV-GUI-01 and historical MS-00/MS-01 closure/evidence in `docs/VERIFICATION.md`. New testing must not retrospectively relabel historical results.

## 4. Optional evidence checker

Use only the matching replacement `tools/evidence_check.py`, `tests/test_evidence.py` and `docs/EVIDENCE_FORMAT.md` together. The schema v2 example and field definitions are in Evidence Format §8. Historical owner-era records require the preserved historical checker and format; do not silently translate them. No JSON record is required merely to duplicate existing Jira/MR evidence.

From the repository root, with explicitly selected authorized non-secret JSON files (replace the illustrative input names):

```bash
python3 -B harness/tools/evidence_check.py TASK.json SNAPSHOT.json REVIEW.json
```

Evidence evaluation returns JSON `status` and `reasons`. Exit 0 is reserved for normal help output and is never a successful evidence evaluation.

| Exit | Meaning |
|---|---|
| 0 | Normal help output (`--help`), no evidence verdict |
| 1 | FAIL |
| 2 | BLOCKED |
| 3 | CONSISTENT_NOT_ATTESTED |
| 64 | Invalid command-line usage, no evidence verdict |

The checker compares reported records and declared identities, digests and evidence tiers. It cannot execute product tests, verify actual artifacts or completeness, authenticate people, enforce scope or approve work. Do not treat exit 3 as a successful CI gate or human approval. The separate unittest suite uses ordinary test-runner exit codes. A passing Harness suite does not establish a product, GUI or release PASS.

No additional `run_checks.py`, `check_scope.py`, `check_integrity.py` or tools README is required by this replacement proposal. Use existing test runners, Git diff inspection, the integrity manifest, human review and the approved T02 pipeline; do not claim those controls are automated or operational until verified.

## 5. Integrity, confidentiality and activation

After the exact replacement file set is assembled and reviewed, regenerate the existing `SHA256SUMS.txt` under separate authorization. Include the intended Harness content, including the two new workflow/review documents and unchanged historical migration matrix; exclude the manifest itself, generated caches and ignored Finder metadata. Use an explicit safe inventory; do not read or hash credentials or protected secret files. On macOS, with a matching manifest, verify from `harness/`:

```bash
shasum -a 256 -c SHA256SUMS.txt
```

Review missing and extra files as well as digest mismatches. Byte identity is not evidence of correctness, permissions or runtime security. Retain the old manifest and exact historical policy/checker/test/format versions in the approved recovery record or recoverable Git snapshot. Preserve uncommitted changes separately and verify durable recovery as required by policy §3.2.

D-24 applies to all developer AI use, logs, attachments, evidence and recovery copies: no confidential RISE material to external AI without applicable data-owner/RISE approval. Keep inference local/on-prem; never grant remote access, weaken existing security protections, or enable edits through this README. G-REMOTE, G-AGENT, G-WRITE, G-MULTIUSER and G-PERSIST remain separate applicable gates. Auto Mode and Web Search remain later, separately gated work.

Before activation, reconcile the actual repository paths, root instructions, Master Plan/Cards/API and supporting documents; verify recovery, the complete Harness file set, regression tests and manifest; obtain independent human review and recorded team acceptance of the exact baseline. Preserve the currently effective controls until that decision. If the working tree is a mixed old/new set or the previous effective files are overwritten, stop dependent development and recover the exact effective baseline through authorized scoped restoration before relying on it. Do not interpret draft replacement files as active permissions. All cards remain PLANNED until separately authorized; no pilot, disclosure, deployment, merge or push is authorized by this README.

**Authoring boundary:** This is the root Harness overview for the proposed replacement, not the earlier tools design README. The supplied replacement files and source documents were inspected for this draft. Actual repository installation, current root instructions, final manifest, independent review and activation remain to be verified. No product or Harness test result is asserted by this README.
