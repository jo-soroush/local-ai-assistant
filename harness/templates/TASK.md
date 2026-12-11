# TASK — Authorized Card Scope

**Template:** RISE-HARNESS-TASK-01 | **Revision:** 1.0 (2026-12-10) | **Status:** DRAFT FOR TEAM REVIEW

Complete before implementation. This template is not an authorization. Use one logical TASK record in Jira or a linked GitLab MR/document; do not duplicate the card or backlog. Follow the accepted Engineering Policy, Development Workflow, Review Policy and Evidence Format. The existing effective Harness remains in force until the replacement is accepted. Replace placeholders with actual facts or mark them PENDING, BLOCKED or NOT APPLICABLE with reasons. Never infer a grant from readiness, an assignment or this form.

## 1. Task identity and accountability

| Field | Record |
|---|---|
| Executable card ID / title / exact revision | [ID, title, revision and immutable reference] |
| Jira issue / GitLab MR (when available) | [references] |
| Governing Master Plan, Cards, API and policy revisions | [exact accepted revisions/references; applicable contract/profile versions] |
| Accountable human implementer | [name] |
| Separate human peer reviewer | [name; not implementer] |
| Authorization | [recorded decision, authority, date, exact permitted scope; PENDING until granted] |
| Objective | [bounded outcome and original card references] |

Use executable children, not aggregate parent records. AI assistance is optional and attributed; it does not replace human accountability or review.

## 2. Prerequisites and decisions

| Type | Requirement / reference | Status and evidence / decision |
|---|---|---|
| Start dependency | [card ID and acceptance reference] | [actual status] |
| Additional acceptance dependency | [card ID and acceptance reference] | [actual status; may remain pending during authorized preparation] |
| Applicable decision / gate | [D / G / approved decision reference] | [authority, scope, status, evidence] |
| Contract / profile dependency | [exact consumed revision and required capability] | [accepted/pending and evidence] |

Repeat rows as needed. Record D-22 before affected auth/policy work, D-24 before affected external AI disclosure, and other applicable gates at their specified boundary. Distinguish contract-only/deterministic preparation from model-enabled work. Missing required start permission or prerequisite blocks affected work; an acceptance-only dependency does not itself authorize preparation. Do not waive original criteria.

## 3. Baseline, permitted scope and access

| Field | Record |
|---|---|
| Actual starting Git HEAD / target base | [full object IDs, observed working-tree status] |
| Existing changes | [relevant dirty/untracked paths and preservation plan; no secret contents] |
| Development branch / shared integration | [named branch, shared-file ownership for this card, base, contract revision, merge order and temporary integrator if needed] |
| Permitted paths | [exact reviewed repository-relative paths/directories, intended operations and boundaries] |
| Exclusions | [protected, unrelated or explicitly excluded paths and actions] |
| Authorized environment and access | [local/CI/actual target as applicable; permitted tools, services, endpoints and data classes; no secrets] |
| Dependencies / external requests / AI use | [explicitly permitted changes or NONE; applicable data-owner approval reference; D-24] |
| Commit / push / integration permission | [explicit grant and named branch, or NOT AUTHORIZED; MR/protected-branch rules remain] |
| Recovery | [applicable approved recovery method and non-secret record reference before overwrite; otherwise reason N/A] |

Inspect actual tracked paths before approval. No broad wildcard grant, protected-secret inventory, destructive cleanup, unrelated refactor, unapproved network/service operation or direct protected-branch modification. Record whether routine in-scope review corrections are included in the grant. Scope, criteria, permission or risk changes require a reviewed amendment; preserve the original task and user changes.

## 4. Acceptance criteria and verification plan

Link the original card checklist without rewriting it. Include all applicable CAP/SI/QG, diagnostic L, GUI G, compatibility, security and gate requirements. Add rows for each required check or link a complete traceable matrix.

| Original criterion / case ID | Required or supplementary (reason) | Planned procedure / expected outcome | Required evidence method / tier / environment |
|---|---|---|---|
| [reference] | [classification] | [command and cwd or manual/static procedure, expected result] | [AUTOMATED / HUMAN_OBSERVED / STATIC_INSPECTION etc.; mock, real local or actual RISE if inference-related] |

Record required regressions and negative/security cases, fixture and setup, approved synthetic inputs, candidate/build/profile identity needed, and expected safe artifacts. Use actual approved canonical commands and environment; do not invent product behavior, require all test tiers indiscriminately or substitute a lower tier for required target evidence. No execution result, future hash or PASS is asserted here. Actual results belong in SNAPSHOT; independent findings and disposition belong in REVIEW.

## 5. Start decision and change control

- **Current disposition:** [PENDING / AUTHORIZED within recorded scope / BLOCKED; cite authority and evidence]
- **Outstanding blockers / acceptance dependencies:** [items, affected work, required decision/evidence]
- **Scope amendments:** [NONE or dated reviewed change references; retain original baseline]
- **Expected handoff:** [TASK reference, actual SNAPSHOT and MR/diff, independent REVIEW and applicable acceptance/gate records]

Begin only when the effective policy, required start dependencies and applicable permissions are satisfied. Authorization applies only to this bounded task; it does not authorize another card, release, pilot or deployment. Final acceptance requires the actual candidate, applicable mandatory checks, independent human review and the required CI/decision gates.
