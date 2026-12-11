# RISE — Codex entry point

**Status:** Proposed replacement for team review, 2026-12-11. No implementation, merge, access, disclosure or deployment permission is granted by this file.

This repository is the RISE Local AI Coding Assistant, originating in the owner's independently developed prototype. It is not the separate Personal AI Coding Agent project. Extend the existing working codebase; do not rebuild it. John, Sahar and Philip are the proposed team. Organizational ownership/IP, data access and deployment authority remain separate decisions.

## 1. Authority and transition

The Engineering Harness has received an independent technical PASS, as reported by the owner (14/14 content checksums, 99/99 Harness tests). This is not team acceptance or activation. The v4/v3/v3 planning revisions, exact T01 interface, root entry points and authorized baseline commit must be reconciled as applicable; all new cards remain PLANNED / NOT AUTHORIZED until their own recorded grants.

Until the team formally accepts and activates the replacement Harness, the previously effective owner-led controls remain binding: explicit owner-authorized scope, independent Claude review and owner approval before closure, and separate owner authorization for corrections and Git operations as required. If those controls have been overwritten or cannot be established, stop affected work and recover the approved exact versions under the applicable recovery procedure. Do not mix draft permissions with active rules. An accepted transition does not itself authorize a card. See [Engineering Policy §1](harness/policy/ENGINEERING_POLICY.md) and [Migration Matrix](harness/docs/MIGRATION_MATRIX.md).

## 2. Read before acting

Read the following applicable sources, verifying their actual paths, identities, revisions and acceptance status:

- [Master Plan v4](docs/development-plan/RISE_MASTER_PLAN_v4.md) — RISE-MASTER-00, product scope, decisions and gates.
- [Development Cards v3](docs/development-plan/RISE_DEVELOPMENT_CARDS_v3.md) — RISE-DEVELOPMENT-CARDS-01, exact assigned card and dependencies; aggregate parents are not implementation cards.
- [Team API v3](docs/contracts/RISE_TEAM_API_V1_v3.md) — RISE-TEAM-API-V1, proposed Team API v1 protocol; exact interface acceptance under T01.
- [Engineering Policy](harness/policy/ENGINEERING_POLICY.md), [Codex Role](harness/docs/CODEX_ROLE.md), [Development Workflow](harness/docs/DEVELOPMENT_WORKFLOW.md), [Review Policy](harness/docs/REVIEW_POLICY.md) and [Evidence Format](harness/docs/EVIDENCE_FORMAT.md).
- The authorized task, relevant technical domain documents, [Architecture](docs/ARCHITECTURE.md), [Limitations](docs/LIMITATIONS.md), [Verification](docs/VERIFICATION.md), actual source and relevant tests.

Resolve links relative to this repository root unless a linked document specifies otherwise. Supporting designs cannot override governing requirements or grant scope. Never silently substitute an obsolete plan, an inferred filename or a summary for a required contract. Missing, conflicting or unapproved required inputs block affected work; report the reason.

## 3. Implementation and security

Under the accepted team workflow, Codex is optional implementation/test assistance to an accountable human implementer; a different human peer reviewer is required. AI review may supplement, not replace, that human review. Jira coordinates assignment/status/dependencies; GitLab supplies MR/CI evidence. Neither grants scope or acceptance. Follow Engineering Policy §§2–4 and the Codex Role rather than inventing additional processes.

- Before editing, verify the recorded card/task grant, accepted prerequisites, decision/gate status, start SHA, dirty changes, exact permitted/excluded paths, implementer/reviewer, environment, test plan, named development branch and any explicit commit/push permission. Readiness is not authorization. Coordinate shared-file changes and preserve existing user work.
- Apply SI-01–SI-10, applicable QG-01–QG-08, security gates and card criteria. Preserve the TypeScript extension → FastAPI → provider-neutral adapter → approved local/on-premises runtime. The target host owns the bounded Agent loop and authorized workspace tools; the backend owns authenticated policy, admission, prompt construction and inference. These are design boundaries, not claims of implemented capabilities. Current prototype remains loopback-only; no external inference fallback, silent model download, arbitrary backend file access, product shell or unauthorized edits. Preserve local file safeguards, native approval, CSP, safe rendering and secret-free diagnostics. Do not promote deferred capabilities or introduce unapproved dependencies, RAG, frameworks or infrastructure.
- D-22 requires written bounded authorization before affected authentication/project-policy/transport work; it does not grant remote access. D-24 applies to developer AI separately from product inference: no confidential RISE source, logs, documents or other protected material may be disclosed to external AI without applicable data-owner/RISE approval. Use approved synthetic/non-confidential inputs or human-only work when required. Never read, copy or hash protected secrets for inventory; never commit credentials.
- Preserve the frozen [C07 task contract](docs/tasks/C07_TASK_CONTRACT.md), C-09 authorization boundary, C07-REV-GUI-01 and historical MS-00/C07 records. C07/MS-01 was closed on 2026-11-27 under the recorded owner approval; earlier BLOCKED records remain historical. G01–G11 remain UNVERIFIED mandatory applicable release checks; use the exact criteria in Verification §§11–12 and the preserved closure records. Do not reopen or silently change historical acceptance criteria.

## 4. Verification and handoff

Use the canonical commands and approved environment in Engineering Policy §5, subject to task authorization and actual repository scripts:

```bash
(cd backend && .venv/bin/python -m pytest -q)
(cd vscode-extension && npm run typecheck && npm test)
python3 -B -m unittest discover -s harness/tests -v
(cd harness && shasum -a 256 -c SHA256SUMS.txt)
```

Run only applicable authorized checks; document approved platform/CI equivalents and environmental blockers. Keep deterministic mocks/FakeProvider, real local model and actual approved RISE target evidence distinct. Never treat a lower tier as target evidence, assume Ollama/Qwen is the final target, or infer GPU termination from transport cancellation. Missing required verification blocks affected acceptance; no invented PASS, hidden skips or weakened tests.

Use the accepted TASK/SNAPSHOT/REVIEW records or their agreed Jira/MR equivalents, not duplicate paperwork. Record exact candidate identity, changed paths, consumed revisions, commands/cwd, environment, exit codes, test counts, warnings, failures, skips, safe evidence and limitations. Review the actual diff; hand off to the required independent reviewer. The optional Evidence Checker checks reported structural consistency, not human identity, authority or approval. Final review dispositions are PASS, FAIL or BLOCKED; UNVERIFIED is a check/evidence status. Known mandatory failures take precedence over blockers.

## 5. Git, recovery and stop conditions

Preserve unrelated changes; follow the applicable recovery procedure before overwriting ignored/untracked non-secret governance inputs, and preserve uncommitted tracked changes separately. Do not silently change tracking or regenerate the Harness manifest. No unauthorized dependencies, network requests, service disruption, permission expansion, destructive operations, staging, commit or push.

After activation, a recorded card grant may include routine implementation, tests, in-scope review corrections and explicit commit/push to its named development branch. Do not demand redundant approval for an already-authorized action. Material scope/contract/risk/access changes require appropriate further authorization. No self-approval, protected-branch direct edits, unrelated staging, history rewriting, force-push or autonomous merge. Changed MR heads and consumed dependencies require affected rechecks and review. RP-01 remains open: no pre-CI merge until the team records the applicable procedure and approval authority. Local tests are not merge authority.

Stop after the authorized task or handoff. Do not start another card, activate the Harness, accept risk, approve deployment or grant access on your own authority.
