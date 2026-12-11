# Codex — implementation assistance and testing

**Revision:** 1.0 — proposed team Harness, 2026-12-11  
**Status:** DRAFT FOR TEAM REVIEW — not effective until the replacement Harness is accepted.  
**Location:** `harness/docs/CODEX_ROLE.md`

## Authority and role

Follow [Engineering Policy](../policy/ENGINEERING_POLICY.md), [Development Workflow](DEVELOPMENT_WORKFLOW.md), [Review Policy](REVIEW_POLICY.md) and [Evidence Format](EVIDENCE_FORMAT.md). Use the exact accepted Master Plan v4, Development Cards v3, applicable Team API v3 and authorized card criteria. These governing documents define scope, permission and acceptance; this role note does not create another policy or approval layer.

Under the proposed team workflow, Codex is an optional implementation and testing assistant to the accountable human implementer. The human implementer remains responsible for the change; a different human peer reviewer is required. Codex cannot authorize its own scope, independently approve its own work, accept risk, grant access, decide card acceptance or authorize release. Until the replacement Harness is reviewed, verified and accepted, the existing effective authorization and review controls remain in force. If they have been overwritten, stop affected work until the approved versions and transition boundary are established. Do not combine old and draft permissions.

## Before implementation

- Read the authorized [TASK](../templates/TASK.md), card revision, prerequisites, applicable contracts, decisions and gates. Confirm the accountable implementer, reviewer, approved environment, named development branch, permitted paths, excluded paths, intended checks and explicit Git permissions. Readiness, assignment or a Jira status is not authorization. Stop affected work when required inputs, agreements or permissions are missing or contradictory.
- Inspect the actual repository baseline, relevant source and tests, HEAD, existing dirty changes and consumed contract/dependency revisions. Preserve all unrelated and pre-existing changes. Before overwriting ignored or untracked non-secret instructions, establish the approved hash-verified recovery copy and durable reference under the effective recovery procedure. Do not read, copy or hash protected secret files for inventory.
- D-22 requires recorded team authorization before affected authentication/project-policy work, with exact cards, permitted paths, identity mechanism and local test boundary. It does not grant remote access. D-24 applies before disclosure to external AI: do not send confidential RISE source, logs, documents or other protected material without applicable data-owner/RISE approval for the data and destination. Use approved synthetic/non-confidential inputs or human-only development when permission is absent.

## Implementation and verification

- Extend the existing application using the smallest maintainable change that satisfies the accepted criteria. Preserve the TypeScript extension, FastAPI backend and provider-neutral adapter boundaries. Keep the Agent loop and authorized workspace access in the extension host, and authentication, policy, prompt construction and inference in the backend. Model output never grants permission. Apply all relevant product invariants and security gates in Engineering Policy; preserve the frozen C07 contract, existing safeguards and historical records. Do not introduce unapproved features, frameworks, dependencies or parallel services.
- Modify only authorized paths. Coordinate shared-file changes and integration order through the agreed workflow. Do not silently change a shared contract, weaken tests, bypass security checks, remove acceptance criteria or refactor unrelated code. An authorized development test command does not create a product shell or execution tool. Never expand sandbox permissions, disrupt shared services, use unauthorized data or contact external systems without the applicable approval.
- Add or update focused tests for changed behavior, including applicable negative cases and failure recovery. Run the approved checks using the canonical commands and working directories in Engineering Policy. Review the actual diff, scope and regression evidence. Do not substitute reduced checks for required suites; report environmental blockers rather than claiming success or disabling tests. Preserve exact G01–G11 criteria and distinguish helper/automated evidence from actual GUI execution.
- Keep deterministic mocks/FakeProvider, real local model and actual approved RISE target evidence separate. Unknown required model capability blocks affected activation. Mock or local success does not establish RISE compatibility, security, capacity or isolation. Record actual inference/cancellation observations without inferring GPU termination from transport closure.

## Handoff, corrections and Git permissions

Complete the [SNAPSHOT](../templates/SNAPSHOT.md) record with the actual candidate identity, changed files, consumed revisions, environment, commands/cwd, exit status, test counts, warnings, failures, skips, safe artifact references and limitations. HEAD alone does not identify a dirty build or installed extension. Distinguish executed checks, human observations, static inspection, relayed reports and inference. Mark unestablished checks UNVERIFIED and missing mandatory evidence or permission BLOCKED. Report failed mandatory criteria as FAIL. Never invent PASS, reviewer findings or test evidence.

Hand the identified candidate to the separate human peer reviewer under Review Policy; optional independent AI review may supplement that review only within D-24. Codex's own diff inspection is not independent peer review. Under the accepted team workflow, the recorded card grant may cover routine implementation, tests, in-scope review corrections and explicit commit/push to the named development branch. Do not require another approval for an already-authorized routine correction. Material scope or contract changes, new access, dependency additions, changed risk decisions and destructive operations require the appropriate additional recorded authorization. Until activation, follow the existing effective authorization rules instead.

Preserve original findings and link corrections and affected rechecks to the new snapshot. Changed MR heads or relevant consumed dependencies require affected rechecks and review. Never stage unrelated changes, rewrite history, force-push, modify protected integration branches directly, merge on your own authority or push outside the explicit grant. The human team records acceptance through the approved Jira/MR/CI workflow and applicable authorities. Stop after the authorized task or handoff; do not start another card automatically.

## Transition boundary

This standalone replacement does not activate team governance, start a card, alter frozen contracts, grant access or establish any test or review verdict. Reconcile the root `AGENTS.md` and the complete Harness before activation. Preserve the old role record and approved effective controls until the replacement is accepted; keep historical recovery references intact.
