# RISE Local AI Coding Assistant — 09 Operations & Reliability

**Document ID:** RISE-DOMAIN-09  
**Revision:** 1.0 — rebuilt technical design, 2026-12-10  
**Status:** Proposed for team review; not implementation authorization or executed evidence.  
**Repository destination:** `docs/development-plan/09_OPERATIONS_RELIABILITY.md`

## 1. Purpose and authority

Make the existing VS Code extension, FastAPI backend and approved inference runtime reproducible to build, test, diagnose, operate and roll back. Reliability includes safe failure and accurate evidence, not merely successful chat on a developer machine. Operations is a cross-cutting responsibility, not another runtime service.

| Authority | Revision | Responsibility |
|---|---|---|
| `RISE_MASTER_PLAN_v4.md` | v4 | Product scope, architecture, quality requirements, decisions and release gates |
| `RISE_DEVELOPMENT_CARDS_v3.md` | v3 | Executable scope, dependencies, tests and acceptance |
| `RISE_TEAM_API_V1_v3.md` | v3 | Proposed sole shared team API v1 and diagnostic/admission interfaces; acceptance through T01 |

Principal inputs: Master Plan §§2, 4, 6, 7.4, 8–15; Cards T01, T02, T03a/b, T06, T10, T11a/b, T14a/b, T23–T27; Team API §§3, 5, 9–12, 14–17. Preserve frozen legacy chat and `../tasks/C07_TASK_CONTRACT.md`; use `../VERIFICATION.md` for executed evidence. Use card IDs rather than obsolete per-card paths. Canonical document placement, exact baseline and replacement Harness remain subject to review. This domain defines operational design, not an alternative roadmap, Harness policy, wire schema or acceptance authority. Conflicts block affected work until reconciled.

## 2. Scope and reported baseline

| Area | Reported existing behavior | Target first-release behavior |
|---|---|---|
| Build and tests | Existing Python and TypeScript suites; no functioning GitLab CI | Reproducible clean checkout, reviewed CI and traceable evidence |
| Diagnostics | Request IDs and limited error logging | Versioned safe correlated diagnostics and governed audit |
| Availability | Basic `/health`; loopback application | Distinct liveness, readiness, bounded admission and safe configuration |
| Inference | Local Ollama adapter; no verified target capacity | Approved provider/model profile, measured GX10 compatibility and capacity |
| Cancellation | C07 streaming/Stop within recorded scope | Preserved contract and verified cleanup at each observable boundary |
| Deployment | No approved remote deployment verified | Gated internal topology, runbook, second-person setup and rollback |
| GUI/platform | Outstanding G01–G11; reported Windows partial results | Qualifying build/platform evidence before release |

Reported 156 Python and 139 TypeScript tests with successful typechecking are historical evidence, not freshly executed results. Philip's reported Windows 156/156 backend and 137/139 extension outcomes do not establish full platform compatibility. Sahar's separate prototype and Philip's model evaluation notebooks inform planning, not shared-product acceptance. Actual RISE access, capacity, model and worker topology remain unverified. All new cards remain planned.

Excluded from first release: automatic production deployment, unapproved queueing, durable conversation storage, Auto Mode and Web Search. Do not introduce Kubernetes, brokers, a metrics stack, cloud telemetry, a new database or distributed tracing service without demonstrated need and approved scope.

## 3. Operations architecture and ownership

```mermaid
flowchart LR
    J[Jira: assignment and status] --> R[GitLab branch and MR]
    R --> C[Approved CI and Harness checks]
    C --> E[Snapshot-bound safe evidence]
    H[VS Code extension host and HTTP client] <-->|Approved transport| B[FastAPI and admission]
    B <-->|Neutral adapter| I[Approved inference runtime]
    H --> D[Versioned safe diagnostics]
    B --> D
    I -.->|Observed counters where available| D
    D --> E
    E --> A[Human review and applicable release gates]
    A --> O[Authorized deployment and rollback rehearsal]
```

Logical design only. CI, logging and evidence are responsibilities and processes, not new product microservices. Inference-runtime tracing is conditional on actual instrumentation; the diagram grants no permission to collect source content or operate a remote service.

| Boundary | Ownership and operational responsibility |
|---|---|
| Extension host / HTTP client | Local attempt correlation, UI timing, transport faults, terminal lifecycle and safe diagnostics; no credentials in Webview |
| Backend | Server request identity, safe event classification, readiness/admission, authorization and bounded resource cleanup |
| Provider adapter / runtime | Normalized errors, measured precheck/round-trip/usage and cancellation observations; no fabricated GPU metrics |
| Repository / Harness / CI | Scoped reproducible checks, compatible builds, negative tests, safe evidence and dependency review |
| Team / applicable RISE authority | Independent review, recorded decisions, approved access, operating limits, gate activation and release acceptance |

## 4. Functional design

### O01 — Repository preparation and cross-platform onboarding

- Use Git for versioned source; Jira tracks assignments/status/dependencies, GitLab tracks branches/MRs/CI. Do not duplicate status or build custom synchronization. No new GitHub automation.
- Before authorized GitLab migration, prepare MIT `LICENSE` under D-19 and `.gitattributes` with `* text=auto eol=lf`, preserving binary and line-ending-sensitive fixtures. Review normalization separately; verify no meaningful content changes. Revisit licence if required by RISE; record reuse/contribution terms.
- Exclude generated/local dependency directories and stale build output from source transfer; preserve authoritative manifests, pinned requirements, extension lockfile and security ignore rules. The deleted root npm scaffold is not required for extension builds. Verify actual repository paths and scripts before use.
- Provide short onboarding: authorized checkout, prerequisites, dependency installation, backend/extension setup/start/stop, tests, troubleshooting, known limitations and Jira/roadmap references. Keep it separate from the actual-target operational runbook. Do not transfer secrets or confidential evidence through unapproved tools.
- D-17/D-23 govern supported operating systems, VS Code versions and accessibility. Verify Windows Developer Mode for symlink-dependent tests and the `code --extensionDevelopmentPath=...` terminal alternative to F5. Identify genuinely POSIX-only setups; explicitly document justified Windows skips and retain equivalent applicable protected-read/refusal assertions. Test supported platforms at the qualifying snapshot; macOS results do not prove Windows compatibility.

### O02 — GitLab CI, Harness and integration gates

- After accepted baseline and applicable D-18 approvals, T02 configures approved runners, protected integration branch, bounded card branches/MRs and required non-author review. Pin reviewed head, contract revision, allowed paths and prerequisite evidence. Changed heads require affected checks and review. A green pipeline is not permission to implement, disclose, merge outside policy or deploy.
- CI uses the same accepted Harness checks as local engineering. Separate Python and TypeScript build/test jobs, frozen API regression, applicable security and sentinel checks, and deterministic evidence capture. Use actual pinned dependency inputs and installed approved reference model only where permitted; no automatic download or silent fallback.
- Require dependency/provenance/licence/vulnerability audit, including direct/transitive inputs, findings, limitations and reviewed dispositions; safe SHA-bound artifacts, protected credentials and approved runner/artifact placement. Missing mandatory evidence blocks acceptance. Demonstrate a deliberately failing test prevents integration and required human review is enforced.
- Preserve current effective security controls and existing Harness procedure until the team accepts its replacement. The exact new automation/enforcement mechanism belongs to Harness reconciliation, not this document. Do not discard historical evidence or change governing documents merely to make CI green.

### O03 — Structured diagnostics and privacy

Use the single closed event schema and fixed vocabulary in Team API §14. T01 establishes the minimum shared Logging/Authentication interface before T03a/b and T07a/b; T07 integration requires T03 diagnostic hooks. Feature cards extend the same approved contract. Correlation is server-authoritative: host attempt ID binds to returned server request ID when known; pre-response failures retain local attempt only. Adapter uses backend ID; no claim of runtime tracing without propagation evidence. Authenticated principal comes from trusted server identity; distinguish unauthenticated and synthetic Restricted Local events.

| Coverage | Operational interpretation (see Master Plan §8.3 for exact acceptance) |
|---|---|
| L-01 | Request start, ordered progress, terminal success/fault/timeout/cancel; no stuck busy |
| L-02 | Distinguish extension, HTTP, backend, adapter and observable inference faults or delays |
| L-03 | Safe profile/model/prompt version, TTFT boundary, token/latency/precheck and usage measurements |
| L-04 | Stream start/end, interruption, Stop, downstream close, attempted upstream abort and observed termination |
| L-05 | Proposal, validation, native diff, approval/rejection, apply/undo and stale or security refusal |
| L-06 | Stable safe errors and diagnostic-only likely-cause localization; unknown remains unknown |
| L-07 | Startup/shutdown, classified exceptions, sink failure and recoverable versus process failure |
| L-08 | Correct cross-component correlation; no cross-request mixing, stale events or frozen API change |
| L-09 | Safe version/environment, health/readiness, connectivity and configuration/compatibility diagnosis |

Measure local durations with monotonic clocks, UTC event timestamps for chronology; no cross-machine elapsed time inferred from timestamps. Mark measured/estimated/unavailable counters explicitly. Distinguish adapter first-token receipt from first visible UI token; whole-response TTFT unavailable. Separate precheck, provider round-trip, measured inference and (if approved) queue wait. Use fixed safe error classifications; never dump raw exceptions, request bodies, headers or configuration. One logical terminal outcome per observing component where possible; hard termination, pre-initialization failure or unflushed records may leave unknown outcomes. Missing terminal event is not success.

Metadata is the default. Never log credentials, tokens or secrets; exclude prompts, code, paths, transcripts, attachments, diffs, query text and raw provider details. D-13 governs actual JSONL persistence, access, rotation, retention, deletion, caps and safe drop/failure behavior; persistence remains off pending approval. Optional per-project content mode remains off by default and requires Khaled's confirmed need/readers plus applicable data-policy authorization and explicit allowed classes. Diagnostic failure cannot change authorization, cancellation or request outcome. No automatic external upload.

Operational diagnostics and access-controlled audit have distinct purposes. CAP-52 requires authorized accountability with opaque operation identifiers and trusted principal binding; CLI lifecycle audit records contain no one-time token or verifier. Host-reported native edit events are not independent server proof of user action or buffer content. Follow Team API §14.3 and actual native test evidence. Audit cannot grant permission; full audit acceptance remains blocked without required approved storage/access evidence.

### O04 — Liveness, readiness and bounded admission

- Preserve minimal `/health` liveness and existing legacy/C07 contracts. Implement the proposed readiness interface from Team API §§5/10 after T01; separate live process, available provider, missing model, invalid configuration, unsupported capability and busy admission. Bounded non-mutating checks, no downloads or sensitive addresses; caching/probe limits only as justified by T10.
- Enforce validated finite global and per-principal/request/session limits, one active task per host view, atomic reserve/release and safe busy responses. Bound registered run state separately from provider generation slots: waiting for tool observations holds no generation slot. Release capacity on success, failure, timeout, cancellation and disconnect; account for unknown actual upstream termination without claiming the GPU is idle.
- Initial fail-fast admission remains until D-15-approved queue. Seven concurrent submissions is a provisional minimum measurement target, not a verified capacity or seven parallel generations. Queue capacity, wait time, fairness, cancellation, overload and isolation require approved actual evidence; no durable source queue. D-16 governs GPU/worker topology; do not assume multi-worker safety.

### O05 — Reliability, cancellation and recovery

- Enforce finite connect/idle/total and run-expiry bounds from accepted contracts; use stable typed errors, preserve exactly one logical terminal UI state, suppress stale results and clear pending work. Stop aborts applicable transport/local work and invalidates matching run; no automatic retry of possibly dispatched Agent or edit requests.
- Distinguish request cancellation, transport close, released application capacity, provider abort attempt and independently observed inference termination. Record actual upstream stop YES/NO/UNVERIFIED and method; mock close does not prove runtime or GPU stop. Legacy nonstreaming `/v1/chat` has no C07 disconnect-cancellation path; preserve its compatibility and recorded limitations.
- Inject unavailable backend/provider, missing model, invalid configuration, timeout, malformed stream, busy, revoked/stale policy, read refusal, logging failure and unexpected exceptions. Verify safe diagnosis, resource cleanup and a valid subsequent operation where appropriate. Do not silently resume expired or revoked runs or label partial output complete.
- Preserve distinct lifecycle and evidence-based change outcomes (Proposed, Applied, Checked, Tests Passed, Tests Failed, Not Tested) under Master Plan §7.4. No model assertion substitutes for executed checks; no product test execution tool, shell or subprocess authority.

### O06 — Model evaluation, GX10 performance and shared capacity

- Use T14a predeclared task suite, scoring, repeat conditions, thresholds, fallback policy and safety requirements; T14b records evaluated local profile and measured finite limits under D-11. Follow Domain 07 and the shared contract; no unapproved numeric thresholds or new benchmarking framework. Local profile GO/LIMITED GO/NO-GO and actual-target outcomes remain distinct.
- T11a discovers approved target/runtime/protocol/model identity, context, licences, network boundaries and hardware; T11b verifies adapter compatibility only after required approvals. T23 executes approved actual RISE task variants, authenticated operations, tool/edit capability, policy isolation, revocation/replay, cancellation and capacity. No model substitution or silent removal of required Agent on target NO-GO.
- Record exact snapshot, extension/backend/adapter/runtime build, model digest/profile/prompt version, hardware/GPU/memory, worker topology, workload/input size, context/settings, concurrency, repetitions and raw safe observations. Report latency/TTFT distribution and variability, precheck, generation speed, measured GPU/memory, failures, overload and cancellation method; separate cold/warm conditions when measured. Unavailable instrumentation stays unavailable; no invented production SLA.
- Use T23/T26 evidence to settle actual admission/queue and operational limits under D-15/D-16. G-MULTIUSER requires real identity/project/session/run isolation and measured capacity before shared pilot. Real-target access and operations require approved topology, data and transport under G-REMOTE. No capacity or compatibility inference from fake/local runs.

### O07 — Regression, GUI and release evidence

| Test tier | Scope and evidence boundary |
|---|---|
| Deterministic mocks/FakeProvider | Schemas, permissions, parser, fault/lifecycle, bounded resources, security and regressions; no real inference claim |
| Approved installed real local model | Local streaming/cutoff, tool/edit evaluation, context, cancellation and recovery; no RISE claim |
| Actual approved RISE target | Required compatibility, authenticated isolation, model quality, capacity, real cancellation and release evidence; no substitution |

T24 verifies integrated frozen legacy/C07, context, sessions/history, auth/policy/TLS, diagnostics, readiness, protected read-only Agent, manual edit/diff/Apply/Undo and truthful outcomes. Exercise all applicable SI-01–SI-10 plus project isolation, QG-01–08, L-01–09 and relevant CAP criteria. Include source/config/package checks for forbidden product execution and unauthorized writes, approved inference destinations, sentinel tests across every relevant sink and failure path, platform equivalents and actual-target evidence. Fix failures through reviewed owning scope, not broad opportunistic changes.

T25 obtains the exact approved G01–G11 definitions from the preserved verification/criteria records, not summaries. Early authorized baseline evidence after T01 is useful but cannot close T25. Execute every required variant on qualifying build after T05/T18/T22 and affected UI changes; repeat affected checks. Record actual observations, safe screenshots/diagnostics and platform/profile/build. All G01–G11 remain UNVERIFIED until qualifying evidence exists. T27 verifies coverage; automated tests do not replace required manual GUI checks.

Before functioning CI, follow Master Plan §10 and Cards §2: `backend/.venv/bin/python` is not a root-level test command to assume; from `backend/` use `.venv/bin/python -m pytest -q`; from `vscode-extension/` use `npm run typecheck` and `npm test`; from repository root use `python3 -B -m unittest discover -s harness/tests -v` and the applicable current checksum verification from `harness/`. Verify actual paths/scripts; after accepted Harness replacement reconcile the governing command references with the team. Record exact SHA, cwd/command, runtime/OS/profile/build, actual exit code, pass/fail/skip counts and reasons, warnings, observation method, safe artifacts and limitations. Do not claim prior counts as fresh or omit required unrun evidence.

### O08 — Deployment, rollback and operational acceptance

T26 documents approved environment/topology, compatible extension/backend/model profile, exact identity/digest/licence/configuration, installation/start/stop, health/readiness and incident diagnosis, permitted log access/retention, workload/capacity limits, upgrade and rollback. Reuse actual T23 GX10 evidence; distinguish deployment runbook from developer onboarding. A second person must reproduce setup and rollback in the approved environment, restore the previous working extension/backend and demonstrate working chat. Capture exact snapshots, safe artifacts, commands and observations. No unapproved production operations or automatic promotion.

T27 requires accepted T02/T24/T25/T26, actual-target GO within required scope, all applicable capability/security/quality/diagnostic/GUI evidence, compatible versions and recorded gates (G-REMOTE, G-AGENT, G-WRITE, G-MULTIUSER; G-PERSIST deferred). Record exact accepted snapshot, evidence index, unresolved blockers, approved residual risks and pilot conditions. Final independent review and team/applicable RISE authority acceptance required. No silent Critical/High waiver. Actual-target tool NO-GO blocks T23 and unchanged first release; only approved capable target, bounded remediation/retest or explicit scope amendment can resolve it. T29/T30 remain later and separately gated.

## 5. Delivery traceability

| Card | Domain responsibility | Principal capability references (non-exhaustive) |
|---|---|---|
| T01, T02 | Shared contracts/decision readiness, repository preparation, CI and evidence | CAP-47, CAP-53, CAP-55, CAP-56 |
| T03a, T03b | Safe backend/adapter and client diagnostics | CAP-51, CAP-57, CAP-61 |
| T06, T10 | Provider regression, readiness and bounded admission | CAP-39, CAP-40, CAP-07, CAP-08 |
| T11a, T11b | Target discovery and approved adapter integration | CAP-42, CAP-44, CAP-49, CAP-53 |
| T14a, T14b | Evaluation protocol, measured capability and limits | CAP-37, CAP-45, CAP-46 |
| T23 | Actual RISE model, isolation and GX10 capacity evidence | CAP-45, CAP-46, CAP-48, CAP-63 |
| T24, T25 | Integrated regression and exact manual GUI acceptance | CAP-54, CAP-55, CAP-61 |
| T26 | Runbook, deployment rehearsal and rollback | CAP-46, CAP-58, CAP-59, CAP-60 |
| T27 | First release/pilot acceptance and evidence audit | CAP-53, CAP-54, CAP-55, CAP-59, CAP-60, CAP-63 |

The Cards matrix remains authoritative: T02 follows T01 and D-18; T03b acceptance also needs T03a/T05. T10 follows T03a/b/T06; T14a follows T06, T14b follows T06/T14a. T11b requires T06/T09/T10/T11a and approved access. T23 requires full applicable policy/history, T10/T11b/T17/T18 and remote gates. T24 requires its full integration prerequisites; final T25 requires T05/T18/T22; T26 requires T09/T11b/T23; T27 requires T02/T24/T25/T26. No independent schedule or authorization is created here.

## 6. Verification and acceptance

| Verification focus | Expected evidence |
|---|---|
| O01/O02 — build and integration | Clean checkout, exact dependencies, normalized text review, safe artifacts, audit dispositions, passing and deliberately failing CI, protected MR and separate human reviewer |
| O03 — diagnostics | All applicable L-01–09 scenarios, controlled delay/fault localization, correct correlation and measurements, zero prohibited disclosure with synthetic sentinels, bounded sink failure behavior |
| O04/O05 — availability and reliability | Distinct liveness/readiness/busy, invalid configuration refusal, concurrent reservation/limit tests, cleanup at every exit, stable terminal state and separate real upstream-stop evidence |
| O06 — actual model/capacity | Approved protocol/profile, raw scored results and observed GX10 measurements, cross-principal/project/session/run tests, recorded scoped decisions and applicable gates |
| O07 — integrated regression/GUI | QG-01–08 and SI-01–SI-10 plus isolation, exact frozen contracts, all required CAP and G01–G11 variants, supported-platform evidence and justified skip reasons |
| O08 — operations/release | Second-person deployment and rollback rehearsal with previous working chat, compatible versions, approved runbook, exact accepted snapshot and reviewed release decision or explicit NO-GO |

Use the common Definition of Done and exact card-specific/appendix criteria; this table is a design-to-evidence map, not a substitute. Record actual commands, environment, outcomes, review and decision authority. Required absent/unrun checks remain UNVERIFIED and block affected acceptance. Existing recorded evidence retains its original scope. No test, build, deployment or approval is claimed by this document.

## 7. Decisions and review constraints

- D-01/D-02/D-04/D-05/D-16/D-21: actual model/runtime, topology, secure hops, classification, hardware/workers and conditional adapter choice remain subject to approved discovery and verification.
- D-03/D-13: credential lifecycle and safe operational/audit fields, persistence, content policy, access, retention, rotation and deletion require applicable decisions. T07a resolves lifecycle/concurrency; T01 owns skew/replay. No persistence or content logging enabled here.
- D-10/D-11: scoring/fallback and evaluated finite limits remain governed by T14 and approved profiles. D-15 queue target provisional; initial fail-fast preserved. D-14/G-PERSIST deferred.
- D-17/D-18/D-19/D-23: platform support, runner/migration/artifact access, planned MIT licence and supported VS Code/accessibility need relevant evidence and approval. D-20 runtime model picker and CAP-62 monitoring infrastructure remain deferred.
- D-22/D-24: bounded team implementation authorization and external developer-AI confidentiality permissions are distinct; current effective controls stay until accepted replacement. No disclosure, remote use, pilot or deployment permission granted by this document.

**Design decision:** ADOPT existing Python/TypeScript tests, approved GitLab CI, one structured diagnostics contract, bounded admission and rehearsed rollback as specified by the governing documents. Benefit: reproducible evidence, fault isolation and controlled releases without another operational platform. Trade-off: target-dependent measurements, privacy constraints and platform differences require explicit access and verification; simple instrumentation may leave some timings unknown. EVALUATE queueing, additional runtime instrumentation and optional infrastructure only when measured need and reviewed decisions justify them. AVOID speculative monitoring stacks, durable source queues, automatic deployment and duplicated status or evidence systems. AI Engineering Playbook and Technology Catalog principles support evaluation, safe observability, governance and rollback without adding product dependencies.

**Review status:** Newly authored from the three specified planning revisions, following Domain 01–08 format without using the superseded Domain 09 as design authority. No product changes, tests, builds, inference, fresh repository audit or independent acceptance were performed. Canonical paths, T01 acceptance, outstanding decisions, replacement Harness, exact GUI criteria and target access remain subject to reconciliation and verification. The three governing documents are unchanged.
