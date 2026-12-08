# RISE Local AI Coding Assistant
## Section 09 — Operations & Reliability Development Plan

**Document ID:** RISE-DP-09\
**Version:** 1.0 — Proposed baseline\
**Status:** Draft for team review; not an implementation record\
**Scope:** Testing, CI, deployment, observability, health, concurrency, performance, resilience, release management, and operations\
**Related plans:** Sections 01–08; future `00_MASTER_PLAN.md`

> **Evidence boundary:** This plan uses the November 16, 2026 read-only Claude Code architecture review supplied by the project team. The reviewer did **not** run the application or tests. All implementation-status statements below therefore mean *reported by static code inspection*, not runtime-verified. The repository should be re-inspected before execution. RISE infrastructure, identity, retention, network, and deployment policies are not yet confirmed.

---

**Project authority.** This is the owner’s independent personal Local AI Coding Assistant, distinct from the separate Personal AI Coding Agent project. The owner-adopted [Master Plan](00_MASTER_PLAN.md) governs the working roadmap; CI is mandatory for V1 completion. RISE is not the owner or sponsor. RISE-specific infrastructure, policy and organizational approvals apply only to a proposed future RISE adoption, not ordinary personal development. Existing branding is retained; technical safety gates and individual task authorization remain required.

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27).

## RISE team integration applicability — draft

**Historical/current applicability.** Original 2026-11-16 source assessments, examples and diagrams below are historical, not fresh verification. Streaming/Stop and the bounded [C07 contract](../tasks/C07_TASK_CONTRACT.md) were completed under [owner-approved MS-01 closure, 2026-11-27](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27); G01–G11 remain **UNVERIFIED** mandatory MS-11/V1 checks. The owner-adopted personal roadmap remains distinct from proposed §18: **DRAFT / NOT OWNER-ACCEPTED**, team governance inactive, all 30 cards **PLANNED / NOT AUTHORIZED**. Team interfaces remain proposed pending owner acceptance, T01 freeze and separate card GO; no organizational adoption, infrastructure access or deployment permission is inferred. Historical sequencing does not waive applicable security controls or acceptance criteria.

**PLANNED / NOT AUTHORIZED.** The owner requests team development by John, Sahar and Philip. [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) is the single proposed successor delivery/sequence; [team API v1](../contracts/RISE_TEAM_API_V1.md) owns shared interface details. Current proposed cards: [T02](../tasks/team/RISE-T02.md) · [T03](../tasks/team/RISE-T03.md) · [T10](../tasks/team/RISE-T10.md) · [T23](../tasks/team/RISE-T23.md) · [T24](../tasks/team/RISE-T24.md) · [T25](../tasks/team/RISE-T25.md) · [T26](../tasks/team/RISE-T26.md) · [T27](../tasks/team/RISE-T27.md).

GitLab MR/CI with dependency audit and traceable test tiers, bounded private diagnostics, readiness/admission, actual GX10 capacity/isolation and rollback. G01–G11 and applicable security gates precede pilot/deployment; no new metrics/queue platform.

The final test policy permits existing mocks/FakeProvider, real local-model development tests and actual RISE verification; no mock/local PASS establishes RISE compatibility. Assignments rotate per card, with separate human reviewer, independent Claude review and owner acceptance. None of those future reviews/acceptances is claimed here. The personal-project origin, source-only observations and older future work packages below remain historical input; their conflicting future order/scope is explicitly reconciled by §18, not a second active sequence. MS-00/MS-01 and G01–G11 remain as recorded.

## 1. Purpose and outcomes

Build the minimum operational foundation needed to develop, validate, distribute, run, diagnose, and eventually support the personally owned Local AI Coding Assistant on owner-authorized local/on-premises infrastructure without sending confidential source code to external AI services.

The desired result is not a large operations platform. It is a small, reliable, testable product whose failures can be diagnosed without collecting users' code or prompts.

### Product-level success criteria

- Every change is reproducibly tested in Python and TypeScript before merging.
- A maintainer can start the extension, backend, and approved inference provider using documented steps.
- Request failures are correlated across components using a request ID, without logging code contents.
- A busy or unavailable model returns a predictable, user-readable outcome instead of appearing stuck indefinitely.
- A release has explicit version compatibility, rollback instructions, and documented known limitations.
- No network deployment is performed until authentication, approved encrypted transport, and network access policy are implemented and verified.
- Pilot readiness is based on measured results and sign-off, not only a successful demonstration on one laptop.

### Non-goals for the initial milestones

No Kubernetes, distributed tracing platform, message broker, cloud telemetry, agent framework, production database, or sophisticated autoscaler is required merely to establish this section. Such dependencies require a documented need and measured benefit.

---

## 2. System boundaries and ownership

```mermaid
flowchart LR
  subgraph D[Developer environment]
    V[VS Code Extension]
    W[Local workspace]
    V --> W
  end
  subgraph R[owner-authorized local/on-premises infrastructure — target, not yet deployed]
    A[FastAPI Backend]
    I[Local Inference Service]
    M[Privacy-safe metrics and logs]
    A --> I
    A --> M
  end
  V -->|HTTPS + authentication before network deployment| A
  C[CI / build and release process] -.-> V
  C -.-> A
```

**Current reported prototype:** VS Code Extension + FastAPI + Ollama all communicating over loopback. The backend is stateless, file reading is controlled by the Extension, and no remote shared-server deployment is implemented. This document does **not** authorize exposing the current unauthenticated server to the network.

**Ownership rule:** The Extension owns interactions with the developer workspace. The backend manages AI requests, and the inference service executes the approved model. Operations must not create a new backend path for opening arbitrary developer files.

---

## 3. Historical planning inventory and verification gaps

**Historical inventory, not current verification:** the November 16 static test counts and missing Streaming/Stop/in-flight observations below must not be used as today’s baseline or fresh PASS evidence. C07 subsequently completed streaming, Stop and per-view request lifecycle protection; use [VERIFICATION](../VERIFICATION.md) for recorded MS-00/MS-01 results and outstanding G01–G11/inference limits. No historical count or observation is rewritten or newly executed here.

| Area | Evidence from static review | Status | Verification needed |
|---|---|---|---|
| Automated tests | Python and TypeScript test sources exist (reviewer estimated ~65 Python and ~113 TypeScript test functions) | Present; pass status unknown | Execute suites, list failures, record environment and commands |
| Error handling | Typed error mapping and request IDs reported | Partial | Assert stability of status codes and error envelope |
| Basic health | `/health` endpoint exists | Present | Identify whether it checks app only or inference readiness |
| CI pipeline | No `.github` workflow tracked at review time | Missing | Confirm repository host and approved runner |
| Structured logs | Very limited backend logging reported | Missing | Implement safe fields and verify no code or prompt logging |
| Central monitoring | No metrics or GPU monitoring reported | Missing | Define minimum needed metrics |
| In-flight control | Requests reported to execute independently with no limit | Missing | Test overload and concurrent requests |
| Queueing | No application-level fair queue | Missing | Decide based on measured concurrency and RISE capacity |
| Server deployment | Client/backend URLs reportedly restricted to loopback | Not implemented | Confirm target host, PKI, network and identity requirements |
| Release discipline | Prototype packaging available; formal compatibility and rollback process unspecified | Partial / unknown | Inventory versioning and packaging approach |

**Relevant code locations to verify:** `backend/app/main.py`, `backend/app/config.py` (if present), `backend/app/llm/ollama.py`, `backend/app/llm/base.py`, `vscode-extension/src/client.ts`, `vscode-extension/src/extension.ts`, `vscode-extension/package.json`, test directories, and `docs/LIMITATIONS.md`. These paths reflect the supplied review; confirm exact paths against the actual repository.

---

## 4. Workstream requirements

### 9.1 — Testing & Quality Assurance

**Purpose:** Provide repeatable evidence for correctness, regressions, and safety-sensitive behavior.

**Target capabilities**
- Unit tests for schemas, prompt building, provider adapters, workspace access, and UI state transitions.
- API integration tests for normal replies, streaming events, cancellation, errors, limits, and authentication when added.
- Extension tests for context consent, path containment, secret-name blocks, symlink/race defenses, and approve/reject behavior when editing is added.
- Protocol contract tests shared conceptually between backend and Extension; no duplicated incompatible event assumptions.
- A small set of manually executed end-to-end scenarios on real Ollama, with known model version and machine characteristics.
- Regression tests for every confirmed security defect.

**Current:** Tests exist, but their latest results are unknown. **Priority:** P0.

**Acceptance:** Clean checkout and documented commands produce a recorded test report; high-risk tests run on every change; failures prevent a release.

### 9.2 — CI/CD Pipeline

**Proposed team collaboration:** T02 and the [Harness policy](../../harness/policy/ENGINEERING_POLICY.md#7-proposed-team-governance-and-final-testing-decision) specify GitLab MRs/CI, dependency audit and snapshot-bound human/Claude review evidence. Team governance remains inactive until explicit §18 acceptance, with separate card and express branch commit/push authorization. Markdown cards/contracts own technical scope; Jira tracks work. CI remains mandatory for V1; this note creates no workflow, runner approval or merge/deployment permission.

**Purpose:** Detect breakage before integration and create reproducible artifacts.

**Target capabilities**
- Separate Python and TypeScript build/test jobs.
- Dependency pinning and lockfile policy appropriate to each ecosystem.
- Syntax/type/lint checks where already established or demonstrably useful.
- Secret scanning and dependency vulnerability review using owner-approved, preferably offline/self-hosted mechanisms; RISE tooling rules additionally apply only for proposed adoption. Existing mandatory MS-CI also covers supply-chain provenance and pinned manifest/lockfile review, with direct/transitive dependency-audit inputs, results, limitations and finding dispositions recorded. Use existing facilities; no new infrastructure or technology is introduced. Missing mandatory audit evidence blocks CI completion.
- Generated VSIX and backend release artifact tagged with commit SHA and version.
- Explicit gate for signed/approved release; do not auto-deploy; RISE production is only a conditional future adoption target.

**Current:** No CI established in the supplied audit. **Priority:** P0.

**Security caveat:** Public hosted CI can leak metadata and build content. Choose runner placement and access controls with the owner before enabling any confidential repository pipeline.

**Acceptance:** A deliberately failing test blocks merge/release; artifacts are reproducible and traceable to a commit.

### 9.3 — Deployment & Environment Management

**Purpose:** Define environments and a safe, repeatable path from local development to internal pilot.

**Target capabilities**
- Environment definitions: developer loopback, controlled integration environment, internal pilot.
- Explicit host/port policy with loopback as the default.
- Approved inference endpoint, model tag/digest, and resource requirements documented per environment.
- Install/start/stop/restart procedures and dependency checks.
- Deployment checklist confirming authentication, TLS/internal CA, firewall rules, approved users, and data-handling requirements before any non-loopback binding.
- Backup/restore or stateless recovery procedure for configuration; no assumption of server-side conversation persistence.

**Current:** Loopback prototype only. **Priority:** P0 *before network pilot*; network work depends on Section 08 and owner decisions.

**Acceptance:** An authorized maintainer can deploy and roll back using documented steps; unauthorized clients are rejected; the loopback configuration remains safe by default.

### 9.4 — Logging & Observability

**Proposed team privacy gate:** principal/project logging is conditional on D-13 plus access/retention approval, not automatically safe because an identifier is opaque. Follow the [diagnostic contract](../contracts/RISE_TEAM_API_V1.md#errors-diagnostics-and-acceptance): approved metadata only, no content/credentials/raw paths/transcripts, and no persistent application-managed logs absent approval. The historical field table below does not widen that permission.

**Purpose:** Explain what went wrong without collecting sensitive source code.

**Minimum structured event fields**

| Field | Why | Privacy condition |
|---|---|---|
| `timestamp` | Sequence analysis | UTC; consistent format |
| `request_id` | Cross-component correlation | Non-sensitive generated identifier |
| `component` / `operation` | Error location | Fixed vocabulary |
| `status` / `error_code` | Outcome analysis | Avoid raw exception payloads containing data |
| `duration_ms` | End-to-end latency | No source content |
| `queue_wait_ms` / `inference_ms` | Diagnose saturation | Only if separately measurable |
| `model_id` | Reproducibility | Approved model identifier; review policy |
| `input_tokens` / `output_tokens` | Capacity trends | Counts only, when available and accurate |

**Do not log by default:** prompts, responses, source code, file contents, absolute workspace paths, auth headers/tokens, API keys, document text, or diffs. Any operational request to log more must undergo separate privacy review.

**Current:** Request IDs exist; logging is minimal. **Priority:** P0.

**Acceptance:** Correlate a test request through client/backend without storing the prompt. Automated tests assert secrets and sentinel source text do not appear in captured logs.

### 9.5 — Monitoring & Health Checks

**Purpose:** Distinguish a live API process from a ready inference path.

**Target capabilities**
- `liveness`: FastAPI process accepts requests.
- `readiness`: configured provider is reachable and the intended model is available, with bounded timeout/caching to prevent expensive checks.
- Connection states surfaced in VS Code: connected, unavailable, busy, and unknown.
- Minimum operational metrics: request counts/statuses, latency distribution, active requests, queue depth if enabled, inference errors, and GPU utilization if infrastructure provides a trusted source.
- Thresholds and alert routing determined by pilot expectations, not arbitrary production SLAs.

**Current:** Basic `/health`; inference readiness not established by current evidence. **Priority:** P1, with a basic readiness check before pilot.

**Acceptance:** Simulate backend down, Ollama down, and missing model; each produces a distinguishable documented diagnosis.

### 9.6 — Concurrency & Queue Management

**Team limits versus queue policy:** the proposed contract bounds Agent runs separately from admission (initial single-worker registry: at most three registered runs, one active run per principal and one model generation globally). Run/context/expiry limits remain subject to T01 freeze, profile clamps and actual capacity verification in T23; see [numeric limits](../contracts/RISE_TEAM_API_V1.md#proposed-numeric-limits). These are not a finalized general inference queue. D-15 and measured need still govern any separately authorized queue; no durable queue or multi-worker guarantee is inferred.

**Purpose:** Avoid uncontrolled overload of limited local GPU capacity.

**Design progression**
1. Measure current behavior at 1, 2, and more concurrent requests in a controlled test.
2. Add an explicit in-flight limit before adding a queue.
3. Return a consistent busy response with retry guidance when a request cannot be accepted.
4. Separate queue-wait timing from inference timing.
5. Consider a bounded fair queue with cancellation, queue length limit, and per-user quotas **only** after user identity and workload requirements are known.

**Current:** No app-level limit or fair queue identified. **Priority:** P1; a minimal limit is an early reliability improvement. Full queue is conditional.

**Acceptance:** Under load, memory and active generations stay bounded; an excess request is rejected or queued according to a documented policy; cancelled requests release capacity.

**Important:** A prior product-level decision favored enqueueing requests, but actual shared-server queue semantics and identity are not yet confirmed. Document that decision as provisional rather than silently implementing an arbitrary queue.

### 9.7 — Performance & Capacity Planning

**Purpose:** Select an inference and deployment arrangement using measurements, not model-size assumptions.

**Baseline measurements**
- Time to first token, end-to-end latency, and tokens per second.
- Prompt/context size and token pre-check overhead.
- Memory/GPU utilization and model load/warm-up time.
- Concurrent request effect on median and tail latency.
- Cancellation latency and whether upstream generation truly stops.
- Payload sizes for selected file and attachment cases.

**Current:** No verified benchmark baseline. **Priority:** P1.

**Acceptance:** A reproducible benchmark sheet records model tag, parameters, hardware, test inputs, run count, and percentile results. No performance claim without measured evidence.

### 9.8 — Failure Handling & Recovery

**Cancellation evidence boundary:** request cancellation, transport close, released admission capacity and independently observed inference/GPU termination are different claims. C07 cleanup/isolated observations do not establish physical GPU kernel-end timing or shared-instance termination; those remain subject to the limits in [VERIFICATION](../VERIFICATION.md) and [LIMITATIONS](../LIMITATIONS.md). Do not label a disconnect alone as GPU-stop verification.

**Purpose:** Fail predictably, without partial or misleading output or leaked resources.

**Target cases**
- Backend unavailable; inference provider unavailable; model not installed.
- Timeout before response, idle timeout during stream, malformed SSE event, and broken connection.
- Client cancellation with verified release of backend/inference resources.
- Request denied by authentication or payload limits.
- Extension reactivation or editor reload during an active request.
- Safe retry policy: never blindly retry future edit/apply or other non-idempotent actions.

**Historical source-only observation (2026-11-16):** Typed errors exist; cancellation, streaming, and recovery behavior remain incomplete. Bounded C07 streaming/cancellation is now owner-accepted under MS-01; verification §6 preserves remaining recovery/GUI limits. **Priority:** P1, tightly coupled to Sections 01, 04, 06, 07.

**Acceptance:** Every failure class produces a distinct human-readable outcome; no stuck UI busy indicator; no silent partial success.

### 9.9 — Versioning & Release Management

**Purpose:** Prevent an updated Extension from unexpectedly breaking against an older backend.

**Target capabilities**
- Semantic or otherwise documented versioning policy.
- API compatibility policy for `/v1` and streaming event versions.
- Version/feature negotiation or explicit incompatibility messages when needed.
- Changelog, known limitations, migration notes, signed-off release checklist.
- Rollback path for Extension and Backend; preserve compatible older `/v1/chat` during the first streaming release.
- Development, candidate, and pilot release labels; no automatic production promotion.

**Current:** Formal process not verified. **Priority:** P1.

**Acceptance:** A compatibility matrix identifies tested Extension/API/model combinations; a rollback drill succeeds without touching developer files.

### 9.10 — Maintenance & Operational Documentation

**Purpose:** Make the system supportable by someone other than its original author.

**Required runbooks**
- Local developer setup and troubleshooting.
- Starting and stopping backend and Ollama safely.
- Connection/auth/TLS troubleshooting for approved internal deployment.
- Interpreting request IDs, error codes, model status, and timing metrics.
- Handling GPU saturation, timeouts, and queue backlog.
- Updating/reverting Extension and backend versions.
- Incident handling, evidence collection, privacy-preserving logs, and escalation contacts.
- Dependency update and model approval review cadence.

**Current:** Some architecture/limitations documentation exists; complete runbooks not verified. **Priority:** P1.

**Acceptance:** A team member who did not implement the feature can reproduce a documented install, diagnose a simulated failure, and perform a rollback.

---

## 5. Phased implementation roadmap

**Historical section packages.** OR-P0–OR-P9 and their original dependency/priority labels are retained as planning history, not a second active roadmap or implementation GO. Proposed team scheduling uses [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) and T02, T03, T10, T23, T24, T25, T26 and T27 (linked above), with separate owner authorization and the existing acceptance/security gates. Recorded MS-00/MS-01 completion is not reopened, and unrelated packages are not declared complete.

The IDs below describe **work packages**, not independent services. Some should be developed jointly with Section 04 or 08 to avoid duplicate code.

| ID | Milestone | Priority | Depends on | Shippable proof |
|---|---|---|---|---|
| OR-P0 | Baseline tests and quality inventory — MS-00 scope COMPLETE | P0 | Existing repo | Recorded Python/TypeScript runs and failure classification; final Claude PASS and owner closure approval in verification §5.10 |
| OR-P1 | Minimal CI for both languages — mandatory for V1 completion | P0 | OR-P0, runner policy | Failing tests block changes; artifacts traceable |
| OR-P2 | Safe structured logs and latency metrics | P0 | Request IDs, Section 04 | Correlatable logs; no prompt/source leakage |
| OR-P3 | Readiness and diagnostics | P1 | Provider API, Section 07 | Provider-down/missing-model states detected |
| OR-P4 | Bounded concurrency | P1 | OR-P2, Section 04 | Stable overload response and cancellation cleanup |
| OR-P5 | Capacity assessment / queue decision | P1 conditional | OR-P4, Owner-selected user count/GPU | Documented benchmarks and queue go/no-go |
| OR-P6 | Internal deployment playbook and gates | P0 before pilot | Section 08, owner-selected infrastructure | Authenticated TLS deployment + rollback drill |
| OR-P7 | Recovery scenarios | P1 | Streaming/cancellation, Sections 04/07 | Fault-injection tests with no stuck UI |
| OR-P8 | Version/compatibility/release process | P1 | API contract, OR-P1 | Tested release and backward compatibility matrix |
| OR-P9 | Operational runbooks and maintenance | P1 | Earlier phases | New maintainer completes install/diagnosis/rollback |

### OR-P0 — Establish evidence before adding features

**MS-00 reconciliation:** The original test/baseline evidence milestone is COMPLETE, with final Claude PASS and owner closure approval. CI, fresh-checkout/clean-stop validation, broader benchmarks and operations release/pilot gates remain separate and are not marked complete.

**Tasks**
1. Inventory Python/TypeScript versions, package managers, dependency manifests, and existing scripts.
2. Run the test suites in a trusted isolated environment with no secret-bearing workspace attached.
3. Record command, commit, runtime, passed/failed/skipped counts, and known flaky tests.
4. Link defects to source and tests; distinguish test failure from environmental setup failure.
5. Establish minimum regression scenarios for context security and basic chat.

**Do not:** assume that the static test count means tests pass, or fix unrelated features as part of the inventory.

**Exit gate:** a short baseline report exists, with reproducible commands and a prioritized failure list.

### OR-P1 — CI minimal viable gate

**Tasks:** Choose an approved runner; execute backend and Extension tests/build separately; produce machine-readable results; fail on test/build failure; retain only approved logs; document dependency handling.

**Exit gate:** a controlled test regression prevents integration on the configured branch.

### OR-P2 — Request-safe observability

**Tasks:** Standardize structured events, include request ID end-to-end, measure queue wait/inference duration when available, sanitize errors, add log-leakage tests.

**Exit gate:** maintainers can diagnose one intentionally failed request without accessing its code or prompt.

### OR-P3 — Health/readiness distinction

**Tasks:** Keep cheap liveness; add bounded readiness or a separate provider status; avoid exposing confidential details; reflect status in the Extension.

**Exit gate:** backend-up/model-down is distinguishable from backend-down.

### OR-P4 — Backpressure

**Tasks:** Add a configurable active request cap, standard busy response, idempotent cleanup on disconnect, and concurrency tests; do not silently switch to unbounded queueing.

**Exit gate:** overload never creates unbounded active work; resources are released after Stop.

### OR-P5 — Capacity and queue evaluation

**Tasks:** Benchmark defined workloads, estimate expected simultaneous users, measure user-visible queuing cost, review a bounded FIFO or fair-queue design with identity and cancellation; record decision.

**Exit gate:** choose **ADOPT** a bounded queue only with measured need and an explicit capacity/ownership policy; otherwise **WATCH**.

### OR-P6 — Safe network pilot

**Tasks:** Confirm deployment topology, run host, identity, network/CA rules, secrets, approved model, logs, incident owner; implement Section 08 gates; execute secure connection and unauthorized-access tests; write rollback steps.

**Exit gate:** sign-off checklist is complete **before** enabling non-loopback bind. If any mandatory policy is unresolved, pilot stays loopback-only.

### OR-P7 — Failure and recovery verification

**Tasks:** Inject disconnect, provider restart, no-model, timeout, parser failure and cancellation; verify consistent user-visible error states and no leaked in-flight work.

**Exit gate:** failure matrix is green or residual failures are explicitly accepted for non-production testing.

### OR-P8 — Release discipline

**Tasks:** Define compatibility with the existing `/v1/chat`, version extension/backend packages, test rolling version combinations, publish internal changelog, and rehearse rollback.

**Exit gate:** known-good release can be restored using runbook only.

### OR-P9 — Handover and maintenance

**Tasks:** Write stepwise runbooks, record owners/escalation, schedule dependency/model review, organize internal documentation links, train a second maintainer.

**Exit gate:** an independent maintainer completes a scripted incident exercise.

---

## 6. Acceptance test matrix

| Test ID | Scenario | Expected result | Milestone |
|---|---|---|---|
| OR-T01 | Clean Python environment | Documented backend tests run and results recorded | P0 |
| OR-T02 | Clean TypeScript environment | Extension compile/tests run and results recorded | P0 |
| OR-T03 | Deliberately failing unit test | CI blocks integration | P0 |
| OR-T04 | Source-code sentinel in request | Sentinel never appears in server logs | P2 |
| OR-T05 | Fake token/secret in request | Credential never appears in logs or error text | P2 |
| OR-T06 | Backend responds; Ollama stopped | Readiness reports inference unavailable | P3 |
| OR-T07 | Required model unavailable | Diagnostic distinguishes model missing | P3 |
| OR-T08 | Requests exceed configured cap | Bounded work; documented busy response | P4 |
| OR-T09 | Cancel queued/active request | Slot released; no unintended generation continues | P4/P7 |
| OR-T10 | Concurrent users on benchmark rig | Latency and GPU observations documented | P5 |
| OR-T11 | Unauthenticated non-loopback request | Access refused, expected status verified | P6 |
| OR-T12 | Certificate/host mismatch | Extension rejects connection; no HTTP fallback | P6 |
| OR-T13 | Backend disconnect during stream | Visible interruption; no false complete state | P7 |
| OR-T14 | Ollama restart during generation | Explicit failure and recoverable next request | P7 |
| OR-T15 | Existing `/v1/chat` after streaming added | Backward compatible behavior | P8 |
| OR-T16 | Extension/backend incompatible versions | Clear error or proven compatibility | P8 |
| OR-T17 | Roll back a pilot release | Previous known-good state restored | P8 |
| OR-T18 | New maintainer follows runbook | Setup and diagnosis completed independently | P9 |

All results should record commit, environment, setup, observed behavior, and whether tests were automated or manual. **No test outcome in this plan is claimed to have already passed.**

---

## 7. Performance measurement protocol

1. **Fix the environment:** hardware model, RAM, GPU/VRAM, operating system, Ollama version, model tag/digest, context configuration, concurrency level.
2. **Define representative tasks:** short explanation, selected-file analysis, long-file request, and a proposed edit after Section 06 is implemented. Use synthetic, non-confidential test content for portable benchmarks.
3. **Measure separately:** request validation, queue wait, inference preflight/token-count call, first token, output rate, total latency, errors and cancellation.
4. **Repeat runs:** include cold- and warm-model conditions and enough repeats to report distribution rather than a single anecdotal number.
5. **Set thresholds only after baseline:** do not invent target milliseconds or tokens/second before hardware and expected usage are known.
6. **Repeat after major changes:** provider adapter, context selection, stream protocol, model choice, or concurrency policy.

### Required benchmark record

| Field | Value to record |
|---|---|
| Commit and release | Exact SHA and version |
| Machine and inference engine | Hardware, OS, Ollama/vLLM version |
| Model | Tag/digest, quantization, context settings |
| Workload | Test prompt ID, input size, expected output category |
| Load | Concurrent clients and active request cap |
| Performance | First token, total latency, throughput, percentiles |
| Resource use | CPU, RAM, GPU/VRAM when measurable |
| Reliability | Completion/error/cancellation outcomes |

---

## 8. Operational security and privacy controls

- Preserve **on-premises AI inference**: no external AI APIs, telemetry, font/CDN dependencies, or unapproved analytics.
- Keep network-facing deployments disabled until Section 08 approves authentication, TLS, trust roots, host policy, firewall access, and secret handling.
- Use least-privilege service accounts and avoid granting the backend direct access to developer workspaces.
- Keep all user-selected file content inside the authorized request path; neither logs nor metrics may expose it.
- Do not store transcripts or source code on the backend as a side effect of observability.
- Clarify whether CI runners can process proprietary source and whether third-party dependency scans may contact external endpoints.
- Ensure no access token is embedded in VSIX packages, checked into config, or printed in failure traces.
- Scope operational logs by environment and user access; apply an approved retention/deletion policy.
- Treat prompt injection, malicious filenames, untrusted project scripts, and Git hooks as risks for test/deployment automation.

### Specific threat-to-control mapping

| Threat | Required control | Verification |
|---|---|---|
| Sensitive data in logs | Allowlisted fields and sanitization | OR-T04/T05 |
| Unauthenticated LAN access | Auth + TLS + host/network policy | OR-T11/T12 |
| GPU saturation | Active cap, measured queue, cancellation | OR-T08/T09/T10 |
| Silent stream truncation | Terminal error/cancel event contract | OR-T13/T14 |
| Incompatible release | Contract tests and version policy | OR-T15/T16 |
| Unsafe deployment rollback | Documented known-good artifacts | OR-T17 |

---

## 9. Dependencies and cross-section boundaries

| Section | Shared responsibility | Operational boundary |
|---|---|---|
| 01 — User Interface | Busy state, cancellation, status/error display | OR specifies diagnosis and behavior; UI owns rendering |
| 02 — Workspace & Context | Local file access and sensitive context | OR must not log or bypass local file permissions |
| 03 — Conversation & Memory | Privacy, persistence and session behavior | OR follows approved data retention; does not invent storage |
| 04 — API & Communication | Streaming, request limits, error/timeout contracts | OR owns measurement, CI validation, load testing, runbooks |
| 05 — Agent Orchestration | Bounded steps and action telemetry | OR observes limits without recording confidential reasoning or code |
| 06 — Tools & Code Editing | Safe apply, approval and rollback semantics | OR tests/release controls; does not bypass approval |
| 07 — Model & Inference | Provider health, performance, cancellation | OR benchmarks and diagnoses; provider owns inference implementation |
| 08 — Security & Governance | Identity, TLS, secrets, audit, privacy policies | Section 08 defines policy; Section 09 verifies and operates it |

**Avoid duplicate implementations:** request caps belong in the API/backend, while their validation and metrics belong to this plan. TLS/auth controls belong to Section 08, with Section 09 tracking deployment readiness and testing.

---

## 10. Owner decisions before a network pilot

| Decision | Why it matters | Default until decided |
|---|---|---|
| Backend location and network topology | Host bind and connectivity | Loopback-only |
| Internal CA/TLS termination and trust distribution | Authenticated secure transport | No non-loopback deployment |
| Identity system and approval flow | Token or SSO choice; per-user logging | No shared-server use |
| Approved CI runner and artifact repository | Confidential code/build integrity | Local trusted builds only |
| Authorized model and inference engine | GPU footprint and model operations | Existing local Ollama prototype |
| Expected users and simultaneous requests | Concurrency and queue design | Bounded prototype behavior, no capacity promise |
| Data classification and logs retention | Safe diagnostics | No prompt/body capture |
| Operating systems and remote VS Code modes | Extension host file and loopback semantics | Validate each approved platform |
| Operations owner and incident escalation | Who responds to failures | Pilot only with named owner |
| Pilot success targets | SLIs/SLOs and go/no-go decision | Baseline first; no invented service-level targets |

---

## 11. Release and pilot readiness checklist

### Engineering gate

- [ ] Test commands and environments documented; actual test results recorded.
- [ ] CI passes on the exact commit to be released.
- [ ] Extension and Backend contract compatibility is verified.
- [ ] Cancellation and streaming failure cases are exercised when those features exist.
- [ ] Error codes and request IDs can be followed without leaking prompts.
- [ ] Resource usage and overload behavior are measured on intended hardware.

### Security gate

- [ ] The owner approves the inference location, network endpoints and confidentiality rules under G-REMOTE; RISE approval is additional only for proposed RISE adoption.
- [ ] Auth, TLS, trust/host policy and firewall rules are implemented and tested for non-loopback deployment.
- [ ] Credentials are stored securely and absent from logs and artifacts.
- [ ] File access remains controlled by the Extension and approval gates are enforced.
- [ ] Audit/log retention and access rules are signed off.

### Operations gate

- [ ] Install/start/stop/rollback runbooks validated by someone else.
- [ ] Readiness checks distinguish backend failure from inference failure.
- [ ] A release version, changelog, known limitations and owner are recorded.
- [ ] On-call or pilot support contact and incident escalation are defined.
- [ ] The team has recorded explicit go/no-go approval.

**Hard gate:** Missing authentication or encrypted transport blocks LAN exposure, regardless of other checklist results.

---

## 12. Decision register

| Proposal | Decision | Reason / condition |
|---|---|---|
| Run existing test suites and establish a baseline | **ADOPT** | Lowest-cost way to replace assumptions with evidence |
| Minimal CI for Python and TypeScript | **ADOPT** | Prevents recurring regressions |
| Privacy-safe structured logging and timings | **ADOPT** | Essential to diagnose pilot issues |
| Distinct liveness and readiness | **ADOPT** | Avoid misleading “healthy” state |
| Explicit active-request limit | **ADOPT** | Prevents uncontrolled overload |
| Bounded fair queue | **EVALUATE** | Depends on user identity and measured GPU contention |
| Internal TLS/auth deployment gates | **ADOPT** | Required before any network-accessible backend |
| vLLM / GPU scheduling changes | **EVALUATE** | Only after provider and hardware benchmarks |
| Prometheus/Grafana | **WATCH** | Useful with operational scale, not needed to start |
| Kubernetes, microservices, message broker | **AVOID for now** | Adds complexity without a demonstrated requirement |
| External hosted observability/telemetry | **AVOID** | Conflicts with the project’s local/confidential processing, no-cloud-AI and no code-bearing telemetry constraints |

---

## 13. Suggested near-term work order

**Historical near-term order:** retain the original OR-P0–OR-P9 sequence below as planning history. MS-00 and bounded C07/MS-01 are already closed; do not repeat or reopen them. Proposed team ordering is §18 with T02/T03/T10/T23/T24/T25/T26/T27, not this old streaming-first instruction. G01–G11 remain mandatory release checks, and any affected GUI checks must be repeated after relevant planned UI changes under T25/T27.

Operations work should **support**, not displace, the near-term feature roadmap established in the architecture review:

1. **OR-P0 / MS-00 baseline evidence: COMPLETE.** Reuse the recorded results; retain separate CI, supplementary reproducibility and operations gates.
2. **OR-P1**: install a minimal CI gate on an owner-approved runner.
3. Implement **streaming + cancellation** (Sections 01, 04, 07), with OR-P2 logging and OR-P7 failure tests included in that feature milestone where practical.
4. **OR-P3 / OR-P4**: add useful readiness and a strict in-flight cap before large pilot usage.
5. **OR-P5**: measure capacity and decide if the previously preferred enqueueing policy is actually warranted.
6. **OR-P6**: perform deployment hardening when the owner defines the target network/identity requirements; RISE requirements apply only for proposed adoption; this gate cannot be postponed beyond first LAN exposure.
7. **OR-P8 / OR-P9**: establish formal compatibility, release and handover procedures before a shared pilot.

A larger monitoring system or elaborate queue should not be built until measured operational needs justify it.

---

## 14. Definition of done for Section 09

This section is **not** done merely because these paragraphs exist. It becomes complete for the defined pilot scope when:

1. All relevant OR-P0–OR-P9 work packages are either verified as completed or explicitly deferred with approved rationale.
2. The executed test and benchmark evidence can be reproduced by another engineer.
3. A documented release can be deployed, diagnosed, and rolled back using a runbook.
4. Security gates appropriate to the network topology are checked and approved.
5. Privacy safeguards are confirmed by tests and review, not assumptions.
6. Ownership, incident handling, and the expected service-level goals are clear.

### Recommended immediate milestone

**MS-00 baseline evidence is COMPLETE.** The original OR-P0 baseline component is closed following independent Claude PASS and owner approval. Any remaining OR-P0/operations work, CI or later feature needs separate authorization; do not repeat the baseline merely because this historical plan originally recommended it.

---

## Appendix A — Evidence handling and update protocol

When code changes, reviewers should update the current-state table with the exact commit and observed evidence. Use these labels consistently:

- **Implemented (verified):** observed in source and confirmed by executed tests or controlled manual check.
- **Implemented (static only):** source appears to provide the capability; runtime unverified.
- **Partially implemented:** some paths exist but acceptance criteria are unmet.
- **Not implemented:** no relevant capability found in reviewed scope.
- **Unknown:** repository inspection, access, or test evidence is insufficient.
- **Proposed:** design decision only, not an implementation claim.

For test records, preserve execution commands, environment, commit ID, results, failures, and limitations. Never label a proposed milestone as completed until evidence exists.

## Appendix B — Example privacy-safe operational event (illustrative, not current output)

```json
{
  "timestamp": "2026-11-16T12:00:00Z",
  "request_id": "example-request-id",
  "component": "backend",
  "operation": "chat",
  "status": "error",
  "error_code": "MODEL_UNAVAILABLE",
  "duration_ms": 245,
  "model_id": "approved-model-tag"
}
```

**Excluded by design:** user prompt, code snippets, file paths, tokens, response body and full exception text.

## Appendix C — Required links once adopted

- `docs/ARCHITECTURE.md` — Current architecture (actual system)
- `docs/LIMITATIONS.md` — Current known limitations
- `docs/development-plan/04_API_COMMUNICATION.md` — API and streaming requirements
- `docs/development-plan/07_MODEL_INFERENCE.md` — Inference/provider and performance requirements
- `docs/development-plan/08_SECURITY_GOVERNANCE.md` — Security policy and deployment gates
- `docs/development-plan/00_MASTER_PLAN.md` — Future consolidated roadmap

**Document control:** Review this plan after the owner confirms infrastructure choices and after the first tested streaming/cancellation milestone. Until then, it remains a supporting plan under the owner-adopted Master Plan rather than evidence of completed operations.
