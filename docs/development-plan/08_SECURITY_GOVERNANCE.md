# RISE Local AI Coding Assistant — 08 Security & Governance

**Document ID:** RISE-DOMAIN-08  
**Revision:** 1.0 — rebuilt technical design, 2026-12-10  
**Status:** Proposed for team review; not implementation authorization or executed evidence.  
**Repository destination:** `docs/development-plan/08_SECURITY_GOVERNANCE.md`

## 1. Purpose and authority

Protect developer workspaces, credentials, confidential information and shared inference resources through deterministic controls at every trust boundary. Security is a cross-cutting responsibility in the existing extension and FastAPI backend, not a separate service or a feature postponed until deployment.

This document describes the security design and its integration responsibilities. It does not create a second security policy, API contract, task roadmap or organizational authorization.

| Authority | Revision | Responsibility |
|---|---|---|
| `RISE_MASTER_PLAN_v4.md` | v4 | Product scope, architecture, security invariants, decisions and gates |
| `RISE_DEVELOPMENT_CARDS_v3.md` | v3 | Executable scope, dependencies, tests and acceptance |
| `RISE_TEAM_API_V1_v3.md` | v3 | Proposed sole shared team API v1 and internal interfaces; acceptance through T01 |

Principal inputs: Master Plan §§3–4, 6–8, 10–14; Cards T01, T03a/b, T04, T07a/b, T08a/b, T09, T13, T15a/b, T17, T19–T24, T26/T27; Team API §§2–4, 6–9, 11, 13–17. Preserve frozen legacy chat and `../tasks/C07_TASK_CONTRACT.md`; use `../VERIFICATION.md` for executed evidence. Exact schemas and acceptance requirements belong to their governing authorities. Use card IDs instead of deleted per-card paths; settle canonical document placement during baseline adoption. Keep existing effective security controls and Harness restrictions until an accepted replacement exists. A conflict blocks affected work pending reconciliation.

## 2. Scope and reported baseline

| Area | Reported existing behavior | Target first-release behavior |
|---|---|---|
| Local transport | Loopback restriction; current local provider | Explicit restricted/authenticated local modes; gated approved remote transport |
| Identity | No product authentication established | Individual opaque bearer credentials, approved lifecycle and revocation |
| Authorization | Client protected-read controls | Server project/operation policy intersected with mandatory host safeguards |
| Workspace | Protected file reads and explicit context | Consistent read/search/context protections and separate guarded write path |
| Agent and edits | Model-driven tools and writes not implemented | Bounded read-only Agent; separately approved manual single-file editing |
| Diagnostics | Request IDs and limited error logging | Safe correlated events, controlled audit and conditional persistence |
| Organizational readiness | RISE target, approvals and isolation not verified | Recorded authority, target-specific security/capacity evidence and gated pilot |

These are reported planning baselines, not fresh source inspection or runtime results. Existing C07 streaming/Stop acceptance is limited to its recorded scope. G01–G11 and actual shared-target evidence remain outstanding. Sahar's prototype is reuse input, not accepted shared-product authentication or logging evidence.

Excluded from first release: external inference, unrestricted filesystem access, autonomous writes, shell/terminal/subprocess tools, new-file or multi-file editing, durable conversation memory, Auto Mode and Web Search. Do not introduce IAM platforms, databases, gateways, monitoring stacks or new dependencies without a justified and reviewed decision.

## 3. Security architecture and ownership

```mermaid
flowchart LR
    U[Developer] --> W[Unprivileged Webview]
    W -->|Validated messages| H[Extension host]
    H --> S[SecretStorage]
    H --> F[Protected workspace policy]
    F --> WS[Workspace]
    H --> N[Native approval and guarded apply]
    N --> WS
    H -->|Approved transport and bounded payload| B[FastAPI]
    B --> A[Credential validation]
    A --> P[Project and operation policy]
    P --> R[Bounded run and replay checks]
    R --> I[Approved inference adapter and runtime]
    O[Authorized local operator CLI] --> C[Restricted credential registry]
    C --> A
    B --> L[Safe diagnostics and controlled audit]
    O --> L
```

The diagram shows target responsibilities, not a deployed system or independent services. The registry arrow denotes trusted local credential access, not an administrative HTTP API. The native write path also requires current server policy, G-WRITE and exact user approval.

| Boundary | Responsibility and enforcement |
|---|---|
| Webview → host | Validate messages and active state; no credentials, privileged file I/O or native write authorization in Webview |
| Host → workspace | Enforce local path, consent, content and operation checks at execution; server permission cannot weaken them |
| Host → backend | Approved endpoint, protected transport, authenticated principal where required; bounded validated payloads |
| Backend → inference | Approved model/runtime/profile and transport; no arbitrary developer paths or external inference |
| Model output → operation | Untrusted proposals only; strict validation, policy and bounded execution by trusted code |
| Operator → registry | Restricted local administrative access, atomic lifecycle operations and safe audit |
| Diagnostics and audit | Allowlisted metadata and approved access/retention; no credential disclosure |

Authentication identifies the caller; authorization determines the allowed operation. Neither is equivalent to workspace consent, native write approval or organizational permission. Unknown or invalid authority fails closed. Keep one coherent authorization boundary and shared contract; do not rely on prompt instructions or hidden UI controls as security mechanisms.

## 4. Functional design

### F01 — Security invariants and threat model

| Invariant | Domain application |
|---|---|
| SI-01 | Approved local/on-premises inference only; no external model fallback |
| SI-02 | Backend never opens a developer path supplied by a client |
| SI-03 | Extension alone accesses workspace files; mandatory local policy applies to reads, tools and writes |
| SI-04 | Validate all model outputs, paths, tool names and arguments as untrusted data |
| SI-05 | First-release writes require explicit native hash/version-bound approval |
| SI-06 | No product shell, terminal or subprocess; no unauthorized modification |
| SI-07 | No credentials in any log; metadata/no-path/no-transcript defaults; content separately gated |
| SI-08 | Loopback default; remote only with approved authentication, TLS, allowed endpoints and G-REMOTE |
| SI-09 | Deny unknown identity, permission, capability, malformed inputs and unsafe configuration; no auth fallback |
| SI-10 | Strict CSP, no external assets, safe text rendering; Webview cannot authorize writes |

Project isolation is an additional mandatory requirement: bind applicable user/project/session/run/turn/call/result operations and reject cross-boundary access or replay. T01 establishes threat-model readiness; T21 covers write-path threats; T24 verifies integrated security. Use the Master Plan risk register rather than creating duplicate risk identifiers. Include credential theft/leakage, unsafe exposure, unauthorized edits, execution-adjacent targets, path races, replay, stale policy, cross-user access, injection, resource exhaustion and unsupported model capabilities. Reassess residual risks at the relevant implementation snapshot; no security certification is implied.

### F02 — Deployment modes and identity

- Restricted Local: explicitly selected `local-dev-readonly-v1`, fixed server-derived synthetic principal/project, no real bearer, loopback only and approved read-only operations. It cannot grant `edit.propose`, `edit.apply` or `edit.undo` or become a fallback for failed authentication. Do not let a real bearer override synthetic identity.
- Authenticated Local: individual validated bearer credentials, current server project policy and loopback transport. Use actual authentication and policy for authorized local editing integration.
- Approved Remote: authenticated principal and current project/operation permission, approved topology and data classification, trusted HTTPS and endpoint policy. G-REMOTE applies before each non-loopback hop.
- Deployment/host configuration selects mode; requests cannot switch privilege mode. Public `/health` is minimal; applicable other operations enforce the accepted mode-specific contract. Preserve frozen legacy/C07 wire behavior and accepted compatibility boundaries; no new unauthenticated remote access.

### F03 — Credential lifecycle and operator CLI

- Reuse compatible Sahar prototype components only after interface, security and contribution review. Generate cryptographically strong random opaque bearer tokens; store SHA-256 verifiers rather than plaintext secrets; validate with secure comparison. Reject ambiguous/multiple credentials and malformed headers. Use trusted server-derived `Principal`, not a client username, role or project selector.
- Issue, rotate and revoke through a local CLI on the backend server, accessible only to authorized operators. Do not introduce an admin HTTP route, default admin key or shared end-user credential. The CLI is an administrative utility, not an Agent tool or an exception to SI-06.
- Restrict registry access to the backend and authorized local management process. Require atomic updates under concurrent reads/management operations, including interrupted updates and failure recovery. Do not assume a particular file format, locking primitive, database or worker count.
- Display a newly issued or rotated token only once to the authorized operator. Deliver by an approved secure channel, never chat or logs. Keep the one-time output separate from diagnostic/audit sinks. Record safe issue/rotate/revoke and failure events; do not log verifier, token, credential reference, CLI arguments or registry contents. Any operator/target audit identifiers need approved trusted provenance and D-13 review.
- Enforce expiry, rotation, revocation and active-run invalidation. Revocation must become effective within an agreed short, tested bound. Refuse new affected work and late continuations/results; signal cancellation and purge invalidated state under the approved contract. Do not equate transport close with observed inference stop.
- T07a resolves configurable lifetimes, maximum revocation latency, active-run behavior, concurrent update/locking, multi-worker consistency and approved delivery procedure before implementing the affected behavior. T01 defines shared authentication/logging interfaces and finite configurable clock-skew/replay settings; T07a acceptance includes T03a integration evidence. No numeric settings are chosen here.

### F04 — Client credential handling

Keep bearer retrieval and use in the extension host via VS Code `SecretStorage`. Never place credentials in ordinary settings, Webview state/HTML, workspace, URL/query, Git, VSIX, error messages, diagnostic output or model context. Send the credential only to its approved destination over the accepted transport. Handle missing, invalid, expired, revoked and rotated credentials distinctly using safe contract error categories; no automatic auth fallback. On logout or changed identity/project/endpoint, invalidate affected local operations, sessions/history, cached policy and pending proposals; ignore late events. Do not claim server-side revocation solely because the client has cleared its stored credential. T07b closes only after T07a and T03a/b acceptance prerequisites.

### F05 — Project membership and operation policy

Use the accepted `authorize` interface with server-derived principal, requested project, operation, resource scope and expected policy version. Resolve membership, role-to-operation mapping and effective permissions from trusted server data. Deny unknown memberships, actions, stale versions, unavailable policy and mismatched identity. CAP-63 membership authority, role map and read-consent granularity remain open.

T08a establishes the versioned restricted read-only policy and synthetic binding; T08b integrates real identity and authenticated membership. The contract's operation vocabulary and tool registry are authoritative, including independent tool permission checks and separate `edit.propose`, `edit.apply`, `edit.undo` and `edit.audit` permissions. A cached policy snapshot is a presentation hint, not a grant. Re-evaluate policy at each applicable request, tool/turn/result and native edit boundary. Version/profile changes explicitly refresh and invalidate affected work. No policy can override local protected-file rules or native approval. D-22 written bounded team approval precedes affected authentication and policy implementation; it never grants remote access.

### F06 — Isolation, replay and bounded state

Bind each live run to the actual authenticated or fixed synthetic principal, project, session, mode, current credential validity and policy/profile revisions. Validate attempt, turn, call and result correlation and ordering; refuse unknown, expired, terminal, stale, duplicated, reordered or cross-boundary operations. Do not expose another principal's run existence. Atomically claim/advance turns before dispatch to avoid concurrent duplicate execution. No automatic replay of possibly dispatched Agent/edit operations. Purge ephemeral observations on terminal, invalidation or expiry; no durable transcript or recovery database.

Follow Team API §6.2: bounded per-principal attempt replay protection, server-clock validation and finite time windows; retain reservations for their valid lifetime and fail closed at capacity rather than evicting valid protection. T01 specifies configurable skew and age settings and a distinct safe clock-skew error. Do not weaken replay protection to handle clock differences. Verify multi-worker/restart behavior before enabling deployment configurations that rely on it. D-11 evaluated finite limits and D-15 admission policy constrain runs and inference separately; fail-fast remains until queue approval.

### F07 — Transport and approved destinations

Enforce actual loopback binding and approved endpoints by default. T09 verifies both extension-to-backend and backend-to-inference hops separately; D-02/D-04/D-05 govern topology, approved data, CA, scheme/host/port, TLS termination, proxy and egress. Require validated certificates; refuse unsafe bind/config, wrong host/CA, redirects, downgrade, unapproved proxy routing, URL credentials and arbitrary model endpoint overrides. No silent fallback or model download. Keep connect, idle and total deadlines distinct. Resolve the real extension host in Remote-SSH, containers and other remote development configurations before interpreting loopback. Non-loopback use requires recorded G-REMOTE opening and applicable authority, not merely a successful local TLS fixture.

### F08 — Workspace, tools and untrusted content

Reuse protected local read/search/context paths rather than creating a parallel unsafe implementation. Enforce workspace root containment, resolved path and supported URI policy, protected directories/names, private-key/content rules, binary/encoding and size limits, symlink and identity/race safeguards with supported-platform evidence. T04 reconciles protection parity between editor and disk attachments and explicit visible source/consent. D-06/D-07/D-12 decide sharing defaults, dirty-buffer source and secret block/redact/override rules. Do not claim filename rules detect every secret. Remote context sharing is intentional and default off pending approval.

Model-proposed reads/searches must use the contract's read-only allowlist, strict arguments and bounded results through the same local guards; never silently attach unrelated content. Agent permission is not blanket workspace permission. Treat source code, retrieved snippets, user text, model output and Webview messages as untrusted data. A system prompt may guide output but cannot grant authority. D-11 and G-AGENT gate model-enabled operation after evaluation, bounded lifecycle and adversarial evidence. Cancel local and remote work on invalidation as applicable; ignore late results.

### F09 — Native write security and human control

First release allows only a separately authorized manual edit of one user-selected existing eligible file. T19 validates bounded exact-match proposals without writing; T20 shows complete native diff without writes; T21 establishes threat model, protected-target matrix, refusing stub and adversarial evidence. Do not enable Apply implementation before recorded G-WRITE authorization. T22 implements explicit native Apply/Reject and verified Undo within approved scope.

Server permission to propose is not permission to write. For Apply/Undo require fresh authenticated policy and native consent bound to the exact proposal, target URI, base/candidate digest and document version as applicable. Reject stale, ambiguous, overlapping, out-of-range, protected, execution-adjacent or changed targets under approved rules. Revalidate path/identity, document and policy immediately before the action; deny on unavailable/revoked policy. Use native `WorkspaceEdit` for approved buffer operations, verify the result and invalidate stale approval. D-08/D-09 govern eligible targets and buffer/save/Undo semantics; no direct disk write or silent save absent approved decision. Do not overwrite intervening user changes on Undo. No model-selected target, implicit chat approval, shell, new-file/multi-file or autonomous edits. Host audit reports are not independent server proof of actual buffer state.

### F10 — Privacy, diagnostics and audit

Distinguish safe approved metadata, confidential code/prompt/response/context data and secrets. Minimize all transmission. Confidential product data stays within approved local/on-premises processing; D-05 governs classification and sharing. Conversation history remains host memory; G-PERSIST and D-14 gate future durability. Credentials and real secrets must never enter logs, traces, fixtures, error dumps, package artifacts or external services. Treat raw paths, source, prompts, diffs, transcripts, query text and raw provider/configuration errors as excluded from default diagnostics.

Use the single closed event vocabulary and safe fields of Team API §14. Server-derived principal IDs where applicable, explicit synthetic/unauthenticated classification, opaque correlation IDs, approved model/profile/prompt/policy identifiers, safe outcomes and observed metrics only. Distinguish diagnostic events from access-controlled audit; CAP-52 requires authorized accountability without reading code. Native reports remain host-reported; audit cannot grant permission or prove an unexecuted action. Bound sinks and handle failures without changing security decisions. Test ordinary and error paths, access logs, CLI, packaging and audit with synthetic leakage sentinels. Do not invent identity, elapsed time or upstream cancellation proof.

JSONL is the agreed persistence design, not an activation decision. D-13 records when persistence may be enabled and approves access, retention, rotation, deletion and sink limits; Khaled confirms content mandate and permitted readers with applicable data-policy authority. Content logging is separately off by default, per-project and approval-gated; never log tokens/credentials/secrets. No durable audit or application-managed JSONL until applicable approval, and no full audit acceptance without required approved storage/access evidence.

### F11 — Engineering governance and future gates

Team decisions govern ordinary technical work; supervisor and applicable RISE/data/infrastructure/security authorities govern their respective requirements and permissions. Record D-22 scope, cards, exact allowed paths, identity mechanism and loopback test environment before affected auth/policy work. D-24 is independent: no confidential RISE content to external developer AI until approved data classification, destination, retention/access and authority are recorded. Human non-author peer review remains mandatory; AI review is supplemental and conditional. Preserve existing effective controls, secret exclusions, frozen interfaces and historical evidence while replacing the Harness; do not weaken safety through documentation cleanup. No implementation, Git migration, push, release, network exposure or deployment authority is inferred from this document or a green pipeline.

Auto Mode (T29) and Web Search (T30) remain separate later capabilities. Auto requires separate approved existing-file scope, validation, policy, Undo and G-WRITE; multi-file scope open. Web Search is off by default, project opt-in, public documentation only initially, with approved destinations/provider, egress and confidential-query handling under D-04/D-05/D-13. No unrestricted network tools or inference exception. G-MULTIUSER requires actual-target identity/project/session/run isolation and measured capacity before shared pilot. G-PERSIST remains deferred.

## 5. Delivery traceability

| Card | Domain responsibility | Principal capability references (non-exhaustive) |
|---|---|---|
| T01 | Threat model, shared auth/logging interface, decision readiness | CAP-47, CAP-53 |
| T03a, T03b | Safe metadata, identity/correlation and fault diagnostics | CAP-51, CAP-57 |
| T04, T13, T28 | Protected reads, context consent and bounded tools/search | CAP-15, CAP-18, CAP-21, CAP-35, CAP-54 |
| T07a | Backend credential registry/lifecycle and local CLI | CAP-48, CAP-50 |
| T07b | Credential storage and authenticated client | CAP-48, CAP-50 |
| T08a, T08b | Restricted and authenticated project policy/isolation | CAP-48, CAP-51, CAP-52, CAP-63 |
| T09, T11b | Approved transport and inference destination | CAP-49, CAP-50 |
| T14a, T14b, T15a, T15b, T17 | Evaluated bounded Agent, untrusted tool output and activation | CAP-35, CAP-37, CAP-45, CAP-63 |
| T19, T20, T21, T22 | Proposal, native review, write gate and verified apply/undo | CAP-29, CAP-30, CAP-31, CAP-32, CAP-33, CAP-34 |
| T23, T24, T26, T27 | Actual target isolation, security regression, deployment and release | CAP-48, CAP-52, CAP-54, CAP-55, CAP-63 |
| T29, T30 | Later gated Auto Mode and Web Search | CAP-64, CAP-65 |

T07a/b follow accepted T01 and applicable D-22; T07a acceptance requires T03a, T07b acceptance requires T07a and T03a/b. T08a follows T01/T03a/b/T10; T08b follows T08a/T07a/T07b. T09 waits for all its accepted prerequisites; T11b requires T06/T09/T10/T11a. Restricted local Agent work does not require T07 or remote integration; actual RISE work requires full applicable policy/history, T11b and remote gates. Manual proposal T19 requires full T08 and explicit authenticated permission. T21 precedes G-WRITE and T22. The Cards dependency matrix and additional acceptance dependencies remain authoritative; this table creates no new scheduling or authorization layer.

## 6. Verification and acceptance

| Verification focus | Expected evidence |
|---|---|
| Identity and operator lifecycle (F02–F04) | Missing/forged/expired/revoked/rotated token refusal, secure storage, unauthorized operator refusal, no admin HTTP/default key, atomic concurrent registry operations and failure recovery, one-time secret delivery and measured revocation/worker behavior |
| Policy and replay (F05/F06) | Deny-by-default matrix, wrong membership/operation/project/session/run, stale revisions, duplicated/out-of-order and concurrent requests, skew/expiry/capacity/restart cases, no auth fallback; active invalidation and late-result refusal |
| Transport (F07) | Actual unsafe bind refusal, negative CA/host/port/redirect/downgrade/proxy fixtures, credential destination checks, local regression and separately authorized actual remote evidence |
| Workspace and Agent (F08) | Protected-path/binary/size/symlink/race and context consent tests, equivalent platform safeguards, adversarial schema/injection/permission/budget/cancel tests; evaluated model evidence before activation |
| Write path (F09) | Refusing stub and target matrix before G-WRITE, no write on proposal/preview/reject, stale policy/base/version and target substitution refusals, exact authorized Apply and conflict-safe verified Undo after gate |
| Privacy and audit (F10) | Synthetic sentinels across normal/failure paths, logs/errors/CLI/VSIX, safe server correlation and audit binding, approved retention/access/deletion evidence if enabled |
| Actual target and release (F11) | G-REMOTE, G-AGENT, G-WRITE, G-MULTIUSER as applicable; multi-principal/project/session/run isolation and capacity on approved target, integrated regressions, reproducible deployment/rollback, final G01–G11 evidence |

Use deterministic mocks/FakeProvider, approved installed real local model and actual approved RISE target as distinct evidence tiers. Record snapshot SHA, command/cwd, environment/profile, exit code, actual pass/fail/skip counts, warnings and safe evidence. Follow common Definition of Done and all applicable SI-01–SI-10 plus project isolation, QG-01–08, L-01–09 and release gates. Preserve exact frozen C07 and legacy contracts and original GUI criteria. No mock/local PASS establishes RISE compatibility; required absent/unrun checks remain UNVERIFIED. Actual-target tool NO-GO blocks T23 and unchanged first release. No unresolved Critical/High finding silently waived; explicit authorized residual risk acceptance only where permitted. Human peer approval and final independent review remain required.

## 7. Decisions and review constraints

- D-03: agreed opaque registry/CLI direction; T07a resolves exact lifecycle, revocation, active-run invalidation, update/locking, worker consistency and delivery details. T01 owns configurable skew/replay settings and safe error semantics.
- D-02/D-04/D-05: topology, TLS/CA/allowed endpoints, egress and data classification/transfer remain open. No remote use before G-REMOTE.
- CAP-63/D-06/D-07/D-12: membership source, roles, read consent, visible sharing, source and secret handling need approved decisions. Existing guards remain mandatory.
- D-08/D-09/D-10/D-11: write target/approval and save/Undo policy, edit evaluation/fallback and finite Agent limits remain gated; no fixed thresholds selected here.
- D-13/D-14/D-15/D-16: diagnostic/audit persistence and content, deferred conversation persistence, provisional queue and actual worker capacity remain governed decisions. Default privacy and fail-fast preserved.
- D-17/D-18/D-19/D-23: supported host/platforms, GitLab/runner and artifact access, licence/contribution terms and VS Code compatibility remain subject to relevant review and evidence.
- D-22/D-24: written team authorization and external developer-AI confidentiality permissions are distinct pending requirements. Neither is granted by this document. Future T29/T30 remain separately gated.

**Design decision:** ADOPT deterministic deny-by-default authorization, least privilege, local operator credential administration, protected host boundaries, native human approval and metadata-first diagnostics as specified by the governing documents. Benefit: bounded authority and independently testable security without extra services. Trade-off: registry consistency, policy freshness and native operation races require explicit decisions and negative tests; do not assume simplicity eliminates these risks. EVALUATE only the unresolved storage/concurrency mechanisms and target-specific controls within authorized scope. AVOID speculative IAM platforms, duplicate authorization stacks, external telemetry and prompt-only safeguards. Relevant AI Engineering Playbook and Technology Catalog principles support deterministic controls, governance, least privilege and human approval; they do not introduce new product requirements or technology.

**Review status:** Newly authored from the three specified planning revisions, following Domain 01–07 format without using the superseded Domain 08 as design authority. No product changes, tests, builds, inference, fresh source audit or independent acceptance were performed. Actual repository installation, frozen contract compatibility, T01 acceptance, outstanding decisions and replacement Harness remain pending. The three governing documents are unchanged.
