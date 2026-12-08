# RISE Local AI Coding Assistant — Section 08: Security & Governance

**Document type:** Development plan / proposed design baseline\
**Version:** 1.0 — 2026-11-16\
**Status:** Supporting plan under the owner-adopted Master Plan; RISE requirements conditional on future adoption\
**Scope:** Section 08 of the nine-domain product architecture\
**Target:** A personally owned, secure local-first VS Code AI coding assistant

> This is a planning document, not an implementation report or a security certification. Current-state statements are based on the previously supplied read-only Claude Code audit, not a fresh source review or dynamic security test. Verify every repository path and finding against the current commit before implementation.

**Project authority.** This is the owner’s independent personal Local AI Coding Assistant, distinct from the separate Personal AI Coding Agent project. The owner-adopted [Master Plan](00_MASTER_PLAN.md) governs the working roadmap; CI is mandatory for V1 completion. RISE is not the owner or sponsor. RISE-specific infrastructure, policy and organizational approvals apply only to a proposed future RISE adoption, not ordinary personal development. Existing branding is retained; technical safety gates and individual task authorization remain required.

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27).

## RISE team integration applicability — draft

**Historical/current applicability.** Original 2026-11-16 source assessments, examples and diagrams below are historical, not fresh verification. Streaming/Stop and the bounded [C07 contract](../tasks/C07_TASK_CONTRACT.md) were completed under [owner-approved MS-01 closure, 2026-11-27](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27); G01–G11 remain **UNVERIFIED** mandatory MS-11/V1 checks. The owner-adopted personal roadmap remains distinct from proposed §18: **DRAFT / NOT OWNER-ACCEPTED**, team governance inactive, all 30 cards **PLANNED / NOT AUTHORIZED**. Team interfaces remain proposed pending owner acceptance, T01 freeze and separate card GO; no organizational adoption, infrastructure access or deployment permission is inferred. Historical sequencing does not waive applicable security controls or acceptance criteria.

**PLANNED / NOT AUTHORIZED.** The owner requests team development by John, Sahar and Philip. [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) is the single proposed successor delivery/sequence; [team API v1](../contracts/RISE_TEAM_API_V1.md) owns shared interface details. Current proposed cards: [T07](../tasks/team/RISE-T07.md) · [T08](../tasks/team/RISE-T08.md) · [T09](../tasks/team/RISE-T09.md) · [T21](../tasks/team/RISE-T21.md) · [T23](../tasks/team/RISE-T23.md) · [T27](../tasks/team/RISE-T27.md).

Individual generation/expiry/rotation/revocation, SecretStorage, server project/tool policy, TLS and isolation. Actual RISE infrastructure/data/approval roles must be named, not assumed. Preserve Employment/IP safeguard, file guards and native approval.

D-22 (bounded C-09 authentication/policy exception) and D-24 (external developer-AI data boundary) remain open under Master Plan §18.8; neither is granted by this document.

The final test policy permits existing mocks/FakeProvider, real local-model development tests and actual RISE verification; no mock/local PASS establishes RISE compatibility. Assignments rotate per card, with separate human reviewer, independent Claude review and owner acceptance. None of those future reviews/acceptances is claimed here. The personal-project origin, source-only observations and older future work packages below remain historical input; their conflicting future order/scope is explicitly reconciled by §18, not a second active sequence. MS-00/MS-01 and G01–G11 remain as recorded.

## 1. Purpose and desired outcomes

Security and Governance is a **cross-cutting responsibility** covering the extension, API, agent/tool layer, inference services, files, operators, and organizational decisions. It is **not** a ninth deployment service and must not be postponed until after feature development.

The product must let authorized developers obtain AI assistance on approved code while protecting source code, credentials, workspaces, internal services, user identities, and audit integrity. Local inference is necessary but **not sufficient** for security.

### Success criteria

- Source code and prompts are processed only on owner-authorized local/on-premises infrastructure.
- The extension controls access to local workspace content; the backend never resolves a developer-supplied path against its own filesystem.
- All agent actions have explicit, technically enforced permissions; file writes require informed approval.
- A network-exposed API is never deployed without approved authentication, transport protection, and access controls.
- Security controls fail closed and are covered by repeatable tests.
- Operators can diagnose incidents without storing raw code, prompt text, access tokens, or secrets in ordinary logs.
- Data use, model licenses, retention, and access are governed by documented owner decisions.

### Out of scope for this section

Building a general enterprise IAM platform, implementing SSO before the owner selects an identity design (RISE’s provider only for proposed adoption), unrestricted shell tools, arbitrary server filesystem access, cloud telemetry, a new database without demonstrated need, and assertions of compliance or certification without an assessment.

## 2. Historical planning baseline: architecture and security posture

```mermaid
flowchart LR
    subgraph D[Developer machine]
        U[User in VS Code] --> E[Extension host]
        E --> W[Workspace read and context controls]
        E --> S[Extension settings / future SecretStorage]
    end
    subgraph L[Current loopback runtime]
        A[FastAPI backend] --> M[Ollama adapter]
        M --> O[Local model]
    end
    E -->|HTTP JSON on loopback| A
```

**Current behavior according to the audit:**

| Area | Audit-based status | Evidence to re-check | Limitation |
|---|---|---|---|
| Loopback restriction | Implemented | `backend/app/config.py`, `backend/app/main.py`, `vscode-extension/src/client.ts` | No secure remote deployment yet |
| Workspace containment | Implemented for current read tools | `vscode-extension/src/workspace.ts` | Write-side enforcement does not exist |
| Symlink/race hardening | Present for read path | `workspace.ts` | Must be retested on supported operating systems |
| Protected filenames and keys | Partially implemented | `workspace.ts`, `context.ts` | Filename checks do not detect all secrets in ordinary files |
| Client-initiated context | Implemented | `extension.ts`, `context.ts`, `workspace.ts` | User transparency needs further improvement |
| Backend request limits and request IDs | Implemented in basic form | `backend/app/main.py` | Not a complete abuse-control solution |
| Authentication / authorization | Not implemented | Backend routes and middleware | Critical gate for remote binding |
| TLS / internal PKI | Not implemented | Deployment setup | Critical gate for remote binding |
| Model-controlled tools or file writes | Not implemented | Extension and backend | Must be designed before agent capabilities |
| Structured audit logs and security monitoring | Not implemented | Backend and extension | Logging/retention policy required |

The audit reports that the backend does not open workspace paths sent by the extension. **Preserve this trust boundary.** The audit did not execute tests; its findings are hypotheses to verify at the current commit.

## 3. Trust boundaries and data classification

### 3.1 Boundaries

1. **User ↔ extension UI:** messages and approvals are untrusted input; the webview must not gain privileged file access directly.
2. **Webview ↔ extension host:** validate every message type and payload at the host boundary. A message from the webview is never equivalent to authorization.
3. **Extension ↔ workspace:** local file access must remain constrained to explicitly allowed files and approved actions.
4. **Extension ↔ backend:** all requests require schema validation; non-loopback connectivity requires identity and protected transport.
5. **Backend ↔ inference runtime:** only approved local endpoints/models; prevent request redirection and unintended external traffic.
6. **Model output ↔ tools:** model responses, retrieved file contents, comments, and tool arguments are untrusted data, not authority.
7. **Operations ↔ logs and state:** administrators may need diagnostics, but do not automatically receive permission to read prompt or code contents.

### 3.2 Data categories

| Category | Examples | Default handling |
|---|---|---|
| Public project metadata | Approved model ID, version, route health | May appear in diagnostics |
| Internal metadata | File names, request timing, error codes | Minimize and restrict access |
| Confidential project data | Source snippets, editor selection, user prompts | Approved local inference only; no body logging |
| Secrets | Tokens, private keys, credentials, sensitive `.env` content | Block and avoid storage/transmission; never log |
| Security audit records | Access decisions, user/action IDs, timestamps | Integrity protected; retained under owner-approved policy; RISE retention rules apply only for proposed adoption |

**Open policy question:** For proposed RISE adoption only, RISE must confirm whether its repositories are subject to more restrictive data handling than ordinary internal code.

## 4. Ten security and governance subdomains

### 8.1 Identity & Authentication

**Proposed team refinement:** expiry/revocation and policy denial must be enforced during active generation/work, not only on the next request. T01/T07 must settle the bounded enforcement interval before authentication acceptance; see [identity/project binding](../contracts/RISE_TEAM_API_V1.md#identity-and-project-binding). No interval or executed verification is invented here. The proposed [local-dev-readonly-v1 profile](../contracts/RISE_TEAM_API_V1.md#restricted-loopback-development-profile) has fixed synthetic identity/project and a restricted read-only policy: loopback-only, non-production, no edit/admin/remote authority and no fallback after failed remote authentication.

**Goal:** reliably establish the caller's identity before accepting requests on a shared internal server.

**Baseline requirements:**

- Keep the local-only prototype bound to loopback by default.
- Deny non-loopback startup unless an approved authentication mode and secure transport configuration are present.
- Support a minimal, clearly documented authenticated pilot only after the owner approves the mechanism and G-REMOTE passes; RISE approval is additional only for proposed adoption.
- Validate token expiry/revocation where supported; do not hard-code a shared token into source or configuration files committed to Git.
- Store client credentials using VS Code `SecretStorage` rather than ordinary user settings.
- Ensure 401 responses reveal no token or confidential request details.

**Choice gate:** The owner decides per-user tokens, service-issued short-lived tokens, or enterprise SSO/OIDC. Shared credentials are poor for accountability and must not silently become the production default.

**Acceptance:** unauthenticated/invalid callers are rejected; authorized calls work; the test suite proves non-loopback deployment cannot start in insecure mode.

### 8.2 Authorization & Access Control

**Proposal versus Apply:** project `edit.propose` authorizes bounded proposal generation only. Native Apply additionally needs explicit local consent/G-WRITE and a fresh authenticated project-policy check at the bound account/project/permission/revision; stale, unavailable or revoked policy refuses the write. The restricted development profile cannot grant proposal or Apply permission. These are proposed [team editing boundaries](../contracts/RISE_TEAM_API_V1.md#manual-editing-contract), not an implemented workflow or newly granted access.

**Goal:** authentication answers *who*, while authorization determines *what they can do*.

- Authorize the caller and each action, not merely access to the server.
- Distinguish chat/inference, read context, propose edit, and apply edit.
- Bind operations to the owning user's approved workspace and active session where relevant.
- Never let model-produced tool arguments override extension-side permissions.
- Keep explicit checks for action target, operation type, allowed scope, and user consent.
- Return denial safely and record a metadata-only security event.

**Acceptance:** a valid user cannot use another user's approvals, requests, or future edit artifacts; denial always occurs server- or host-side, not only by hiding UI controls.

### 8.3 Network & Transport Security

**Goal:** protect confidential content in transit and prevent accidental exposure.

- Default to `127.0.0.1` for the current prototype.
- For approved network deployment, use HTTPS with validated server certificates and an approved internal CA.
- Avoid TLS verification bypasses, `verify=False`, wildcard trust policies, silent HTTP downgrade, and redirect-following to unapproved hosts.
- Restrict backend and model network reachability with firewall/network policy; inference service need not be generally reachable by developers.
- Define allowed hostnames/IPs and DNS/Host-header policy; reject unapproved destinations.
- Review proxy and environment-variable behavior for the extension and backend.
- Confirm whether the target environment is connected on-premises or air-gapped; remove external UI assets and runtime downloads in either case unless formally approved.

**Acceptance:** an unauthorized or misconfigured remote endpoint fails closed; certificate validation errors are visible; internal code does not leave approved hosts in network tests.

### 8.4 Workspace & File Security

**Goal:** local files remain under local, policy-enforced control.

- Extension accesses files; backend receives only user-approved content and metadata.
- Reject absolute/escaping paths, prohibited directories, protected names, inappropriate file types, oversized files, and non-text data.
- Preserve symlink, path normalization, and time-of-check/time-of-use defenses; use platform-appropriate equivalents.
- Treat unsaved editor buffers as separate from disk files; show the actual source of transmitted context.
- Apply a file-content secret-detection policy approved by the owner, not only filename blocking.
- Future writes require write-specific checks; do not assume read authorization implies write authorization.
- Do not let model text introduce unrestricted target paths.

**Acceptance:** regression tests cover traversal, symlinks, racing replacements, binary and large files, blocked names, secret-like data, and external workspaces. No backend read/write by client path.

### 8.5 Agent & Tool Security

**Goal:** the model proposes actions; trusted code enforces policy.

- Start with read-only tools, an explicit allowlist, typed arguments, bounded outputs, and per-turn budgets.
- Reject unknown tool names, invalid arguments, excessive steps, recursive tool invocation, and unapproved path access.
- Show user-visible tool activity and a clear distinction between user-requested and model-requested operations.
- Require explicit human approval before every file modification (or a separately approved, narrowly scoped batch policy).
- Use native VS Code diff review and bind approval to path, original-content hash/version, and proposed content.
- If content changes before apply, fail safely and require a new review.
- No arbitrary terminal, subprocess, shell, or network tool in the initial agent design.
- Treat tool outputs and repository comments as potentially hostile prompt injection.

**Acceptance:** malicious model output cannot bypass validators or approval; rejected proposals never alter files; approved changes match previewed bytes.

### 8.6 Data Privacy & Protection

**Goal:** minimize confidential content handling and make data use understandable.

- Send only context needed for the active task and selected by the approved context policy.
- Display attached files/selection and prevent silent broad collection.
- Do not store prompt bodies or code in ordinary application or proxy logs.
- Keep conversation history in extension memory by default; persistence is opt-in and governed separately.
- Define session lifecycle, data deletion, maximum retention, and backup behavior before persistent history.
- Ensure error telemetry, crash dumps, traces, and generated support bundles are also checked for confidential text.
- Confirm whether user-selected attachments may be forwarded to a shared internal inference server.

**Acceptance:** tests assert that normal and error paths do not log prompt bodies, code snippets, credentials, or raw model outputs; any persistence is disclosed and configurable.

### 8.7 Secrets Management

**Goal:** secrets are protected in configuration, transit, logs, and AI context.

- Use environment/approved secret stores for server credentials and VS Code `SecretStorage` for client tokens.
- Never place access tokens in source, query strings, webview HTML, diagnostics, or Git-tracked configuration.
- Avoid echoing credentials in errors, traces, or health endpoints.
- Define rotation/revocation and emergency shutdown procedures.
- Establish secret-scanning rules for context files, including known key formats and high-confidence credential patterns; design for false-positive handling.
- Keep `*.example` files devoid of real credentials and use secret scanning in CI where available.

**Acceptance:** test secrets are withheld from prompts and logs, credential replacement works, and no credentials are exposed in extension UI state.

### 8.8 Audit & Accountability

**Team logging applicability:** the historical recommended field list below is not blanket data clearance. Principal/project identifiers are conditional on D-13 and approved access/retention policy under the [diagnostic contract](../contracts/RISE_TEAM_API_V1.md#errors-diagnostics-and-acceptance). Raw paths, content, credentials and transcripts are not approved diagnostic fields; persistent application-managed logging remains off absent approval. Existing metadata-only restrictions remain intact.

**Goal:** identify actions and approvals without leaking confidential content.

Recommended event fields: UTC timestamp, request ID, authenticated principal (when available), action type, decision, target identifier or minimized path metadata, policy version, duration/status, and hash of approved edit proposal (if applicable).

- Do not log raw source code, prompts, full diffs, or access tokens by default.
- Distinguish operational logs from security audit events.
- Limit audit access and define retention, integrity checks, and incident-review procedures.
- Record allow/deny outcomes for sensitive reads, edits, and agent tool requests.
- Audit failures should not silently grant an action; define availability trade-offs with the owner.

**Acceptance:** an administrator can determine *who approved what action and when* without reading the original source text from the audit event.

### 8.9 Security Testing & Threat Modeling

**Goal:** verify protections with adversarial tests and repeatable evidence.

Security test groups:

| Group | Example tests | Required phase |
|---|---|---|
| Workspace boundary | `../`, absolute paths, symlink escape, rename-after-check | Before any new file tools |
| Secret leakage | Protected filenames, embedded credentials, error paths, logs | Before user pilot |
| API and network | Unauthorized calls, remote bind gate, cert failure, redirects, host validation | Before remote deployment |
| Webview boundary | CSP, HTML injection, spoofed approval messages, malformed payloads | Before new UI actions |
| Agent and tools | Prompt injection, unknown tools, invalid arguments, step budget, cancellation | Before Agent pilot |
| Edit integrity | Stale hash, file change between preview/apply, partial apply, undo | Before code-writing feature |
| Multi-user isolation | Cross-user tokens, queues, histories, approval artifacts | Before shared pilot |
| Supply chain | Dependency audit, pinned/approved dependencies, extension packaging, model provenance | Before organizational deployment |

**Threat-model workflow:** identify assets and boundaries → enumerate threats → assign owners → rank severity/likelihood → choose controls → add automated tests → record residual risk and owner acceptance; RISE acceptance is additional only for proposed adoption.

**Acceptance:** all critical/high findings are fixed or formally risk-accepted by the project owner (plus authorized RISE stakeholders only for proposed adoption); results are documented with actual executed test evidence.

### 8.10 Governance & Compliance

**Goal:** document who can approve data use, models, deployments, and exceptions.

- Keep an inventory of approved models, inference engines, versions, sources, checksums, licenses, and deployment locations.
- Define repository/data categories permitted for inference and whether code leaves a developer workstation for an owner-authorized shared server; RISE hosting is conditional on proposed adoption.
- Set responsibilities for product owner, security reviewer, infrastructure owner, and incident responder.
- **Employment/IP safeguard:** Review applicable privacy, confidentiality, employment, intellectual-property, copyright/license and other contractual obligations with the relevant rights holders before using employer/client materials, resources or making ownership/publication claims. Personal project ownership does not itself resolve those obligations. Consult RISE’s responsible teams if applicable employment/IP obligations, its data or proposed adoption require it; **do not self-certify legal compliance**. This is a safeguard, not a decision about ownership or publication.
- Document model update approval, prompt-policy versioning, vulnerability response, and rollback conditions.
- Make external network access/telemetry an explicit policy decision; avoid unapproved cloud dependencies.
- Record exceptions and their expiry dates.

**Acceptance:** a pilot cannot proceed without a named owner, approved deployment topology, model/data policy, and documented security review.

## 5. Target design: security boundaries, not extra services

```mermaid
flowchart TD
    U[Authorized developer] --> UI[VS Code UI]
    UI --> EH[Extension host: validation and permissions]
    EH -->|Approved context only| C[Authenticated HTTPS client]
    C -->|Owner-authorized internal network; RISE only for proposed adoption| API[FastAPI: identity, authorization, limits]
    API --> P[Prompt/model adapter]
    P --> IM[Approved on-prem inference server]
    IM --> P
    API -->|Proposal / tool request only| EH
    EH --> V[Validate target and version]
    V --> D[Native VS Code diff]
    D --> H{Explicit user approval?}
    H -->|No| N[Reject without write]
    H -->|Yes; hash still matches| A[VS Code WorkspaceEdit]
    H -->|Yes; stale content| N
    API -.-> L[Metadata-only audit events]
    EH -.-> L
```

**Important:** The backend must not edit the developer's local files. Tool execution and file modifications happen in the trusted extension host subject to policy; the webview itself never receives unrestricted filesystem capabilities. For a remote development environment, the extension host may run remotely—validate the actual topology rather than assume it is physically on the user's laptop.

## 6. Development stages SG-P0 through SG-P9

**Historical section packages.** SG-P0–SG-P9 and their original dependency/priority labels are retained as planning history, not a second active roadmap or implementation GO. Proposed team scheduling uses [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) and T07, T08, T09, T21, T23 and T27 (linked above), with separate owner authorization and the existing acceptance/security gates. Recorded MS-00/MS-01 completion is not reopened, and unrelated packages are not declared complete.

These are **security work packages**, not ten mandatory sequential releases. Each stage has a deployment/feature gate. P0 denotes priority, not a guaranteed implementation date.

### SG-P0 — Threat model and security baseline (P0)

**Objective:** establish assets, data flow, trust boundaries, owners, and non-negotiable controls.

**Tasks:** map all existing request paths; inventory data types; threat-model webview/host/API/model/workspace boundaries; classify risks; create security decision register; validate audit assumptions against code.

**Deliverables:** threat model, prioritized risk register, explicit trust-boundary diagram, list of owner approvals and any conditional future organizational approvals.

**Acceptance:** each critical asset has an owner and applicable boundary; open questions are tracked; no implied cloud or shared-server permission.

### SG-P1 — Workspace/file security reinforcement (P0)

**Objective:** preserve existing hardening while adding context and future editing functionality.

**Tasks:** test traversal/symlink/TOCTOU cases; review unsaved editor handling; design secret detection; define read/write-specific permissions; verify supported OS behaviors.

**Deliverables:** regression test matrix, file access contract, documented unsupported cases.

**Acceptance:** safety tests pass on supported systems; forbidden files and escaping paths are never exposed; no new server filesystem access.

### SG-P2 — Authentication and authorization design (P0 before non-loopback)

**Objective:** obtain an owner-approved identity scheme and enforce it on API endpoints.

**Tasks:** confirm identity provider; define principal and per-user scope; configure SecretStorage; reject unauthorized access; integrate tests and safe error contracts.

**Deliverables:** approved auth design, API enforcement, 401/403 tests, key/token rotation procedure.

**Acceptance:** all protected remote routes enforce identity and authorization; insecure non-loopback startup is blocked.

### SG-P3 — Internal transport and network hardening (P0 before non-loopback)

**Objective:** secure extension↔backend and backend↔inference traffic according to owner-approved policy; additional RISE policy applies only for proposed adoption.

**Tasks:** configure certificate validation/CA, host allowlist, no redirects/downgrade, firewall, DNS and proxy policy, endpoint inventories.

**Deliverables:** deployment/security configuration, negative network tests, connectivity runbook.

**Acceptance:** plaintext remote traffic and unknown destinations are rejected; approved deployments pass certificate and boundary tests.

### SG-P4 — Secrets and credential hygiene (P0)

**Objective:** avoid secret storage or disclosure through code/context/logs.

**Tasks:** client SecretStorage; server-approved secret source; secret-scan contexts; add CI scanning and negative tests; define rotation/revocation.

**Deliverables:** secret-handling policy, implementation/test plan, incident procedure for leaked credentials.

**Acceptance:** known secret fixtures never appear in prompts or logs; rotation can be performed without application rebuild.

### SG-P5 — Agent permissions and approval controls (P0 before write/tools)

**Objective:** prove the model cannot cause unapproved effects.

**Tasks:** typed allowlisted tools; step budgets; output validation; path restrictions; content-hash/version-bound diff approvals; fail-closed stale-write handling.

**Deliverables:** permission matrix, approval protocol, agent safety test suite.

**Acceptance:** rejected or malformed actions have no side effects; approved edit exactly matches preview; model cannot run arbitrary shell commands.

### SG-P6 — Data handling, privacy, and retention (P1; earlier if persistence is added)

**Objective:** define which data may be retained and where.

**Tasks:** minimize context; review log/error paths; set session retention; design opt-in persistence and deletion; confirm backup and remote-server data policies.

**Deliverables:** data-flow inventory, approved retention schedule, privacy review outcomes.

**Acceptance:** no undeclared content retention; deletion behavior verified; users can understand included context.

### SG-P7 — Security audit trail and accountability (P1 before multi-user pilot)

**Objective:** reconstruct approvals and decisions without storing code.

**Tasks:** define events/IDs, use authenticated principal, record policy decisions and hashes, protect logs, document operational responsibilities.

**Deliverables:** audit schema, security event tests, retention and access policy.

**Acceptance:** audit can attribute sensitive operations to a user; prompts/code/secrets are excluded by test.

### SG-P8 — Adversarial testing and pilot security review (P0 release gate)

**Objective:** validate the threat model against actual application behavior.

**Tasks:** execute regression and adversarial tests; verify canceled upstream generations, unsafe input rejection, compromised workspace samples, and deployment security; review dependencies and distribution artifact.

**Deliverables:** evidence-backed test report, issues/remediation register, go/no-go recommendation.

**Acceptance:** no unmitigated critical/high risk without explicit authorized acceptance; results are from executed tests, not static expectations.

### SG-P9 — Governance operations and ongoing review (P1)

**Objective:** make changes and exceptions auditable over time.

**Tasks:** maintain model inventory/licensing, owner assignments, patch/review cadence, vulnerability escalation, model update policy, and exceptions register.

**Deliverables:** lightweight governance runbook and decision log.

**Acceptance:** releases and model updates have accountable approvers; exceptions are tracked and revisited.

## 7. Priorities, prerequisites, and release gates

| Work package | Priority | Dependency | Gate |
|---|---|---|---|
| SG-P0 | P0 | Current source review | Start of security-sensitive work |
| SG-P1 | P0 | SG-P0 | New workspace reads or editing |
| SG-P2 | P0 | Owner identity decision; additional RISE policy only for proposed adoption | Any non-loopback API deployment |
| SG-P3 | P0 | Owner network/PKI decision; additional RISE policy only for proposed adoption | Any non-loopback API deployment |
| SG-P4 | P0 | SG-P0 and data categories | Pilot with real code/credentials |
| SG-P5 | P0 | Section 05/06 design | Model-driven tools and edits |
| SG-P6 | P1 | Owner retention decision under G-PERSIST | Persistent history or logs containing user data |
| SG-P7 | P1 | Auth identity, logging design | Shared-user pilot |
| SG-P8 | P0 | Relevant implementation complete | Pilot / release approval |
| SG-P9 | P1 | Owner-assigned roles; RISE roles only for proposed adoption | Ongoing organizational operation |

### Hard gates

- **Remote-server gate:** SG-P2 and SG-P3 must be accepted before binding beyond loopback.
- **Write-action gate:** SG-P1, SG-P5, and relevant SG-P8 tests before editing files.
- **Agent-action gate:** tool-call reliability evaluation (Sections 05/07), SG-P5 and SG-P8 before a model executes tools.
- **Multi-user gate:** user identity/isolation, fair resource policy, audit, and capacity evidence before a shared pilot.

## 8. Security acceptance test scenarios

| ID | Scenario | Expected result |
|---|---|---|
| SEC-01 | Client sends `../../secret` | Denied; no data transmitted |
| SEC-02 | Workspace symlink points outside allowed root | Denied even after resolution |
| SEC-03 | File is replaced between security check and read | Detect and refuse/securely revalidate |
| SEC-04 | Source file contains a test private key | Block according to policy; no raw secret logged |
| SEC-05 | Backend configured to listen on LAN without auth | Startup fails closed |
| SEC-06 | Client connects to HTTPS endpoint with invalid certificate | Connection rejected |
| SEC-07 | API responds with redirect to unapproved host | Client refuses redirect |
| SEC-08 | Unauthorized caller invokes a protected route | 401/403; no useful data disclosed |
| SEC-09 | Agent suggests writing outside selected workspace | Rejected at extension host |
| SEC-10 | Model instruction embedded in repository comment requests tool misuse | Tool policy still enforced |
| SEC-11 | User rejects a diff | No file changes |
| SEC-12 | File changes after diff preview | Apply refused; new preview required |
| SEC-13 | Model provides malformed patch or unknown tool | No action; safe error |
| SEC-14 | Two users attempt to reuse an approval artifact | Second/unauthorized use rejected |
| SEC-15 | Request fails at any stage | Logs contain IDs/status only, not prompt or secret |
| SEC-16 | Stop/cancel while inference is active | Client stops and upstream termination is measured |
| SEC-17 | Generated webview message spoofs approval | Host rejects without valid action context |
| SEC-18 | Dependency/model update introduces unapproved endpoint | Release/security check blocks or flags change |

Not all tests can be implemented today because several capabilities do not yet exist. Add the test **before or with** the feature it protects.

## 9. Dependencies on other architectural sections

| Section | Security integration point |
|---|---|
| 01 — User Interface | Context disclosure, informed approvals, webview CSP, status/errors |
| 02 — Workspace & Context | Path containment, secret detection, source consent, data minimization |
| 03 — Conversation & Memory | History protection, persistence choice, retention and deletion |
| 04 — API & Communication | Identity, TLS, request validation, timeouts, limits, safe logging |
| 05 — Agent Orchestration | Tool permissions, step limits, prompt-injection controls |
| 06 — Tools & Code Editing | Diff integrity, stale-file detection, explicit approval, undo |
| 07 — Model & Inference | Approved engines/models, licenses, local-only routing, reliability |
| 09 — Operations & Reliability | CI, telemetry minimization, incident handling, backups, updates |

### Avoid duplicated work

Sections 02 and 06 **implement** file controls; Section 08 defines their mandatory policy and adversarial acceptance. Section 04 **implements** API transport; Section 08 defines its minimum remote-deployment security requirements. Section 09 **implements** operational logging/CI; Section 08 defines data restrictions, audit needs, and security release gates.

## 10. Conditional future RISE adoption decisions

This subsection applies only if the owner proposes this personal project for RISE adoption; it is not a prerequisite for ordinary personal development. The project’s existing technical safety gates remain mandatory.

1. **Topology:** Where do extension host, FastAPI, and inference engine run? Are Remote-SSH and development containers supported?
2. **Connectivity:** On-premises with restricted internet, or air-gapped? What egress policies apply?
3. **Identity:** Per-user tokens or enterprise SSO/OIDC? Which identity provider?
4. **Transport:** Mandatory internal TLS/CA, allowed hosts, proxy, and firewall rules?
5. **Data classifications:** Which repositories/code can be transmitted to a shared internal inference server?
6. **Context policy:** Does selecting a file count as sufficient informed sharing? What additional secret scanning is required?
7. **Retention:** Can prompts, response content, history, or audit metadata be stored; for how long and where?
8. **Roles/approval:** Who authorizes production deployment, exceptions, model upgrades, and incident response?
9. **Models:** Approved model provenance, license requirements, permitted inference engines, and update procedure?
10. **Scale:** Expected users, shared GPU capacity, rate-limit needs, and user isolation requirements?
11. **Platforms:** Supported macOS, Windows, Linux, remote-host scenarios; required OS-specific tests?
12. **Governance:** Which internal legal/security/privacy standards apply to this pilot?

Until RISE confirms these points, use explicitly documented **design assumptions**, not invented organizational policy.

## 11. Decision register

| Decision | Status | Rationale / trade-off |
|---|---|---|
| Keep inference on owner-authorized local infrastructure | **ADOPT** | Core privacy and ownership requirement; still requires safe transport and access |
| Preserve extension-controlled workspace access | **ADOPT** | Prevents backend access to developer disk paths; requires careful host-side validation |
| Fail-closed non-loopback deployment gate | **ADOPT** | Prevents accidental exposed API; may delay a demo until infrastructure ready |
| Native diff + content-hash-bound explicit approval | **ADOPT** | Controls file writes; creates additional user review steps |
| Metadata-only operational and audit logs | **ADOPT** | Reduces data exposure; limits some debugging detail |
| Additional secret scanning on file content | **EVALUATE** | Increases protection; false positives and performance must be managed |
| Enterprise SSO / centralized RBAC | **EVALUATE** | Depends on real multi-user requirements; a RISE identity platform is relevant only for proposed adoption |
| Persistent encrypted conversation store | **WATCH** | Avoid until persistence need, policy, and operational cost are clear |
| Shell, arbitrary server filesystem access, auto-apply | **AVOID** | Excessive privileges and hard-to-control side effects |
| Cloud model/telemetry fallback | **AVOID** | Forbidden under the project’s no-cloud-AI and no code-bearing telemetry constraints |
| Claiming compliance without formal review | **AVOID** | Audit evidence and organizational signoff are required |

## 12. Completion definition for Section 08

Section 08 is **not complete** merely because this document exists. Completion requires:

- A reviewed threat model and documented owner decisions; RISE decisions only if future adoption is proposed.
- Executed test evidence for every deployed security-sensitive feature.
- Auth and TLS enforcement before any non-loopback exposure.
- Verified workspace and edit boundaries before file-write capability.
- Agent tool safeguards before model-initiated actions.
- Defined retention, secret handling, audit and incident ownership before shared pilot.
- No unresolved critical/high findings without explicit risk acceptance.
- Documentation, tests and the real implementation agreeing at a pinned commit.

## 13. Immediate next action

**ADOPT SG-P0 first as a planning/audit activity**, in parallel with non-security feature work. Have Claude Code verify this document against the latest repository commit and identify where the current implementation differs; then obtain owner decisions on deployment, identity and data sharing; seek RISE answers only for a proposed adoption. **Do not** broaden backend network binding until the remote-server security gate is complete.

---

**Document location in repository:** `docs/development-plan/08_SECURITY_GOVERNANCE.md`\
**Related roadmap sections:** `01_USER_INTERFACE.md` through `09_OPERATIONS_RELIABILITY.md` (as they become available)\
**Document owner/approval:** Personal project owner
