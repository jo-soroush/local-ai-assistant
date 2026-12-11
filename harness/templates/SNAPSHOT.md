# SNAPSHOT — Implementation and Verification

**Template:** RISE-HARNESS-SNAPSHOT-01 | **Revision:** 1.0 (2026-12-10) | **Status:** DRAFT FOR TEAM REVIEW

Complete after authorized work and update for each candidate submitted for review. Use one logical SNAPSHOT record in the existing Jira/GitLab workflow, with safe artifact references instead of duplicate logs. Follow Engineering Policy §§4–8, Development Workflow, Review Policy and Evidence Format §§2–8. Preserve the effective Harness until the replacement is accepted. Replace placeholders with observed facts, or UNVERIFIED, BLOCKED or NOT APPLICABLE with reasons. This record neither changes the TASK grant nor supplies independent review or acceptance.

## 1. Task and candidate identity

| Field | Record |
|---|---|
| TASK / executable card / authorized amendments | [exact revision and authorization references; original criteria] |
| Implementer / intended independent reviewer | [human names; reviewer disposition belongs in REVIEW] |
| Jira / GitLab MR / CI | [issue, MR, pipeline/job and artifact references if available] |
| Capture time / candidate identity | [actual timestamp if known; stable reference to this exact record] |
| Starting baseline / candidate HEAD / MR base and head | [full observed Git object IDs; distinguish tested and submitted revisions] |
| Working-tree and build identity | [tracked diff, staged/unstaged changes and relevant non-secret untracked/ignored inputs; identify actual compiled/installed build and service when applicable] |
| Consumed contracts and dependencies | [accepted Master Plan, Cards, API, policy and other relevant revisions, dependency/lockfile and model/prompt/profile identities] |
| Evidence inventory | [approved non-secret artifact identities, SHA-256 of exact bytes where needed, or immutable CI references; exclusions and reasons] |

HEAD alone does not identify a dirty build. Identify relevant dirty diffs and inputs reproducibly; distinguish the source, generated code, VSIX, and running service. Use normalized repository-relative labels. Do not follow symlinks into protected or out-of-scope content, or read/copy/hash protected secrets for inventory. Record applicable safe symlink information and inspection limits. Record a snapshot digest only after the referenced payload is complete; do not hash a record that includes its own digest as part of that digest's input.

## 2. Actual change and scope verification

| Changed path / artifact | Actual change and purpose | TASK scope / criterion reference | Inspection result |
|---|---|---|---|
| [repository-relative path] | [added/modified/deleted; concise description] | [authorized scope or recorded amendment] | [actual evidence and disposition] |

- **Actual diff / comparison:** [base, candidate and safe diff reference; actual inspection method and result]
- **Preserved work and recovery:** [existing changes preserved; applicable approved recovery reference and verification, or N/A with reason]
- **Dependencies, configuration and access:** [actual changes/operations, permitted references, relevant D-22/D-24 decisions; no credentials; NONE if none]
- **Parallel integration:** [shared-file/contract changes, affected cards, merge order and required rechecks; NONE if none]
- **Deviations and unauthorized changes:** [observed issues and disposition; stop affected work and escalate scope deviations; NONE if verified absent]

Do not treat intended changes as the actual diff. Do not erase unrelated work, hide failed attempts or expand authorization to remedy an unrelated finding. Record evidence of scope checks and relevant unchanged controls without claiming more than inspected.

## 3. Execution environment and actual checks

**Environment(s):** [environment ID, OS/architecture, relevant language/tool/runtime/dependency versions, actual test/build settings, approved fixture/data and access boundaries]. For inference, identify hardware, model/runtime/digest, prompt/profile, limits and settings as applicable. Give each distinct candidate/environment a traceable reference; record unavailable identities and affected claims. Use synthetic permitted fixtures and approved endpoints only.

| Case / original criterion | Required or supplementary (reason) | Candidate / environment / tier | Method / actor / date | Actual command and cwd or observed procedure / expected outcome | Actual result / status | Safe evidence reference |
|---|---|---|---|---|---|---|
| [case ID; CAP/SI/QG/L/G or card criterion] | [applicability] | [exact tested identity; mock, real local, actual RISE or N/A] | [actual method and attribution] | [invocation or reproducible procedure, fixture and expected behavior] | [observed behavior, exit, counts, timing, warnings/errors/skips and disposition as applicable] | [authorized excerpt or immutable artifact identity] |

Repeat rows or link a complete traceable check matrix. Use actual AUTOMATED, HUMAN_OBSERVED, STATIC_INSPECTION, REPORTED or INFERENCE methods under Evidence Format. Capture relevant pass/fail/skip/error/cancel counts, exit status, duration and warnings when available; use N/A with reason rather than invented zeros. For a blocked/unexecuted check, state why and do not invent an exit code. Record required regressions, negative cases, faults, CI and security checks; report any omitted coverage. A document-only task requires actual scoped document/reference/diff checks, not fabricated product execution. Link failed attempts, corrections and rechecks to their respective candidates and environments; never replace the original results with a green summary.

## 4. Specialized evidence and remaining gates

Use Evidence Format §6 and the original card criteria for applicable additional evidence. Link records rather than reproduce a second checklist. Keep deterministic mock, real local model and actual RISE evidence distinct; lower-tier results cannot satisfy a required target check. Record relevant profile/threshold approval, raw scored outcomes, safe diagnostic sentinel results, cancellation observation boundaries, edit approval/apply/undo evidence, isolation/capacity observations or deployment/rollback identity as applicable. No inference termination or GUI behavior is established solely by helper tests. T25 preserves the original G01–G11 variants; link actual qualifying GUI evidence when required.

| Criterion / gate / dependency | Actual status and evidence | Remaining gap / required action and authority |
|---|---|---|
| [mandatory check, acceptance dependency or applicable gate] | [PASS / FAIL / UNVERIFIED / BLOCKED / NOT APPLICABLE with reason] | [specific next step and reference; no silent deferral] |

Capture residual risks, inaccessible checks, environment restrictions and evidence reused from another candidate with a reason it remains applicable. A mandatory gap blocks acceptance. Record permitted risk/deferral decisions separately with actual authority and rationale; never waive a non-waivable gate or mark an unexecuted check PASS.

## 5. Handoff and integrity

- **Actual implementation/check disposition:** [observed results, known failures, blockers and limitations; ready for review only within its actual scope]
- **Final candidate / diff / artifact references:** [identities of the actual submitted candidate and safe evidence, capture time if known]
- **Outstanding rechecks:** [affected changes after earlier tests, changed MR heads or consumed revisions, additional acceptance dependencies]
- **Independent REVIEW:** [PENDING or actual separate review reference; no self-approval]
- **Merge / card acceptance / release:** [separate actual decision references or PENDING; no permission inferred]

Use approved storage and access under D-13/D-24. Never include raw credentials, secret-file contents, confidential payloads or unapproved source/logs in evidence; use safe metadata and synthetic inputs. If required safe evidence cannot be obtained, record BLOCKED. Hashes identify bytes only, not reviewer identity, authority, correctness or complete coverage. Preserve historical results, including C07 and `docs/VERIFICATION.md` records. Do not submit this proposed Markdown template to the legacy evidence checker as if it were the old schema. Changed candidates require affected rechecks and renewed independent review. This handoff is not an approval, merge grant or release decision.
