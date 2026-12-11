# RISE Local AI Coding Assistant — 07 Model & Inference

**Document ID:** RISE-DOMAIN-07  
**Revision:** 1.0 — rebuilt technical design, 2026-12-10  
**Status:** Proposed for team review; not implementation authorization or executed evidence.  
**Repository destination:** `docs/development-plan/07_MODEL_INFERENCE.md`

## 1. Purpose and authority

Provide a dependable, replaceable inference boundary for the existing RISE coding assistant. Keep the product independent of a particular model, runtime and transport protocol while preserving local development, frozen chat behavior, bounded resource use and approved on-premises deployment. Evaluate actual model capabilities before enabling model-dependent features.

This is a technical domain design, not a second API contract, model-selection decision, roadmap or test report.

| Authority | Revision | Responsibility |
|---|---|---|
| `RISE_MASTER_PLAN_v4.md` | v4 | Product scope, architecture, capabilities, decisions and gates |
| `RISE_DEVELOPMENT_CARDS_v3.md` | v3 | Executable scope, dependencies, tests and acceptance |
| `RISE_TEAM_API_V1_v3.md` | v3 | Proposed sole shared team API v1 and internal interfaces; acceptance through T01 |

Principal inputs: Master Plan §§2–4, 6–8, 9–12 and 14; Cards T01, T06, T10, T11a/b, T12a/b, T14a/b, T15a/b, T17, T19, T23, T24 and T26; Team API §§10–12, 14–17. Preserve frozen legacy chat and `../tasks/C07_TASK_CONTRACT.md`; consult `../VERIFICATION.md` for actual evidence. Exact interface fields, limits and failure mappings belong to the governing contracts. Use card IDs rather than obsolete per-card paths; settle canonical document placement during baseline adoption. Resolve discrepancies before affected work. Existing security controls and Harness restrictions remain until an accepted replacement exists.

## 2. Scope and reported baseline

| Area | Reported existing behavior | Target first-release behavior |
|---|---|---|
| Provider | Python abstraction and Ollama adapter; configurable selection absent | Server-configured neutral provider and approved profile |
| Generation | Legacy chat and C07 streaming/Stop implemented within accepted scope | Preserve compatibility; bounded, cancellable inference with typed outcomes |
| Context | Partial model-specific counting and overflow handling | Neutral accounting, explicit window/usage semantics and complete overflow regression |
| Structured output | Model-driven Agent and edit proposals not implemented | Evaluated structured tools and single-file proposals, without model authority |
| Readiness and load | Basic liveness; no verified bounded admission | Distinct readiness, bounded admission and measured capacity |
| RISE target | Model/runtime/protocol/hardware and compatibility unverified | Approved target discovery, compatible adapter and actual-target evidence |
| Evaluation | Philip's four research notebooks reviewed; product evaluation pending | Approved repeatable product protocol, scoped profile decisions and target retest |

These are reported baseline facts from the governing documents, not a fresh repository audit or test run. Installed Ollama is a local development reference, not a production choice. No model or hardware is selected here. The exact current source and supported platforms require inspection at the card snapshot.

**Exclusions:** cloud inference, silent provider/model substitution, automatic model downloads, user-supplied inference URLs, direct workspace access or tool execution by the model/backend, runtime model picker, speculative runtime migration, fine-tuning, multi-model routing, RAG, extra serving infrastructure and durable conversation storage. Alternative runtime support is conditional on D-01/D-21, not a required new engine.

## 3. Inference architecture and ownership

```mermaid
flowchart LR
  H[VS Code extension host] --> A[FastAPI validation and authorization]
  A --> R[Admission and bounded resources]
  R --> P[Server prompt and context budget]
  P --> N[Neutral provider interface]
  N --> O[Approved local Ollama adapter]
  N -.-> X[Approved target adapter if needed]
  O --> M[Configured local inference runtime]
  X -.-> Y[Approved RISE inference runtime]
  N --> D[Safe diagnostic events]
  N --> A
  A --> H
```

The diagram shows alternative configured paths, not simultaneous routing or a deployed topology. Extension-to-backend and backend-to-inference transport permissions are independent. Model output remains untrusted; no inference result grants permission.

| Component | Responsibility |
|---|---|
| Extension host | Workspace access, visible conversation/history, local Agent loop, native approval and cancellation intent |
| FastAPI application | Identity, project/operation policy, admission, bounded run state, versioned system prompt and request lifecycle |
| Neutral provider interface | Typed generation, stream, counting/readiness and structured-turn capabilities as needed |
| Runtime adapter | Protocol-specific messages, options, stream decoding, error/usage normalization and cancellation |
| Inference runtime | Approved model execution only; no developer-filesystem access or product tool execution |
| Evaluation harness and operators | Independent scoring, approved profile inventory, capacity evidence and reviewed changes |

Reuse the existing Python/FastAPI and TypeScript application. Candidate source locations are `backend/app/llm/base.py`, `factory.py`, `ollama.py`, `backend/app/config.py`, `prompt.py`, `schemas.py`, `main.py` and relevant tests. These are reported locations, not an approved path allowlist. Inspect exact tracked files and coordinate shared changes before implementation. Do not introduce a model gateway or a second Agent loop.

## 4. Functional design

### 4.1 Provider-neutral interface and configuration

Use the logical typed interface in Team API §12. T06 extends the current abstraction and factory only as required; T11b handles actual target integration and T15a consumes the structured-turn boundary. Preserve existing generate/stream behavior and frozen legacy/C07 contracts. Do not require an optional capability from a provider that cannot safely support it.

| Operation | Domain behavior |
|---|---|
| `generate` | Bounded completion with normalized text, finish reason, safe usage and typed failure |
| `stream` | Normalized deltas, completion/usage and errors; existing C07 contract preserved |
| `count_tokens` | Measured, estimated or unavailable count with documented method/window and overhead |
| `ready` | Bounded model/configuration readiness; distinct unavailable, missing-model and invalid-config outcomes |
| `structured_turn` | Server-built messages, filtered tool schemas and validated observations; normalized output/call candidates only |
| Cancellation outcome | Request-bound cancellation, transport close and actual upstream termination reported separately |

Server configuration selects only an approved adapter, endpoint and trusted `ModelProfile`. Pin model identity/tag/digest, runtime/adapter version, endpoint policy, context window, generation settings, capability flags (`chat`, `stream`, `token_count`, `structured_tools`, `structured_edits`), evaluated prompt/profile revision, limits and evidence tier. Record licence, provenance and approval in the model inventory. Validate configuration and refuse unknown required capabilities or mismatched identity. Advertise only supported/evaluated capabilities; provider self-report is insufficient for activation. Never accept a client URL, model-controlled settings, silent fallback, automatic download or unapproved runtime switch. Keep provider-specific roles, IDs, options and errors inside the adapter. Use deterministic FakeProvider substitution without vendor branching in product logic.

### 4.2 Context, token accounting and overflow

Use the single shared budget policy with Domains 02/03/04 and Team API §11. Distinguish transport bytes, characters and model tokens. Account for system prompt, tool schemas, retained turns, current input, permitted context, reconstructed observations and reserved output. Preserve current input and governing instructions; trim only eligible complete older history pairs under the approved policy with visible omission. Do not silently truncate selected source, tool results or instructions. Refuse an oversized latest input or an unsafe/unavailable required budget using the applicable typed contract error. Distinguish estimated, measured and unavailable counts; never fabricate usage. Measure pre-check overhead separately from generation and retain profile-specific effective context bounds.

T06/CAP-40 owns the complete Ollama overflow regression in `backend/app/llm/ollama.py`. Verify actual source before modification. Use one helper for the earlier supported overflow form and HTTP 400 text containing `longer than the context length`, including cases without a reported token count. Preserve unrelated HTTP 400 as `llm_bad_response` and the exact frozen C07 and legacy error envelopes.

| Required path | Regression cases |
|---|---|
| Streaming | Earlier overflow, newer overflow, unrelated HTTP 400; missing-count variant |
| Probe | Same cases |
| Token counting | Same cases |
| Non-streaming chat | Same cases |

Cover at least the 12 path/form/control combinations plus missing-count variants and context boundaries. Master Plan §11.2 records Sahar's and Philip's reported Windows reproductions (Ollama 0.40.19/0.40.21); the probe-only fix did not establish complete behavior. Retain the original evidence scope and reproduce on approved installed local model where permitted. Do not assume the reported source line numbers are current or claim real integration PASS from a written but unexecuted test.

### 4.3 Prompt and structured model capabilities

The backend owns the versioned system prompt for new conversation, Agent and manual proposal paths; keep frozen legacy chat behavior unchanged. The extension supplies authorized content, not trusted system roles. Filter tool definitions by effective policy; treat model text, structured call candidates, repository contents and observations as untrusted. Reconstruct only bounded, validated, ordered observations under the run contract. No model action can authorize a read/write or change a budget. A model proposes; trusted host/backend code validates and enforces permissions. Do not mix provider wire formats into client or domain logic.

Evaluate chat, grounding, structured tools, exact arguments, honest refusal, termination and manual single-existing-file proposal quality separately. Basic chat support does not establish tool or edit capability. D-10 determines the edit threshold and explain-only fallback; D-11 determines evaluated finite limits and tool reliability. An explain-only result is not an edit or a passing test. Unknown or insufficient capabilities fail closed; no automatic alternative model or expanded permission. G-AGENT governs model-enabled Agent activation; G-WRITE is separate for actual writes.

### 4.4 RISE discovery and adapter integration

T11a records authorized discovery, without functional code changes: actual extension-host/server topology, model/runtime/protocol/build/digest/licence/context, capabilities, allowed endpoints and data, auth/TLS/CA, GPU/memory/workers, access, download restrictions and operational contacts. Pin provenance and distinguish unknowns from confirmed facts. Compare with the neutral interface; define gaps, approved target profile and required access for T11b. No unapproved probes or confidential endpoint disclosure.

T11b follows T06/T09/T10/T11a and applicable approvals. Configure a compatible existing adapter or implement only the justified approved adapter. Verify actual target generate/stream/count/ready, identity, overflow/no truncation, error classification, cancellation observation, secure transport and diagnostics with approved synthetic fixtures. A new engine such as vLLM is conditional, not a default. D-01/D-02/D-04/D-05/D-16/D-21 and G-REMOTE control this path. Actual target evidence is mandatory for T11b acceptance; deterministic fixtures cannot replace it. Actual model-tool quality, isolation and capacity remain T23 work.

### 4.5 Evaluation suite and scored protocol

T14a adapts Philip's reviewed notebook package under Master Plan §11.1. Use `agent_tests_v4_with_results.ipynb` as primary research input; v1–v3 remain historical. Do not treat stored notebook outcomes as product executions, rerun obligations or a model-selection result. The source experiments used different settings/tasks and an experimental architecture. Their automatic approval, new/multi-file writes, `run_tests`, simulated backend and internet-enabled research environment do not authorize corresponding product behavior.

Trace every K1–K10 and L1–L10 source ID to an allowed variant and independent ground truth. Read-only variants verify actual content, inventory, counts, grounded answers, refusal or accurate textual proposals and unchanged state. Manual variants cover one existing permitted file and a separate native approval workflow. Use isolated synthetic fixtures with reproducible reset and exact allowed change-set checks. Harden the weak K1/K2/K4/K5/K7/K8/K10 checks and coarse read-only text rubric; test scorer false positives, including wrong counts, keyword-only answers, extra writes and false completion. Distinguish v4 K9 state success from API failure. No product test execution: independently controlled harness tests on disposable fixtures may verify behavior.

Before scored runs, the team and supervisor agree on the task variants, permitted tools, expected state, scoring rubric, repeats, sampling/seeds, prompt/profile, reset, failure classes, quality/safety thresholds and fallback. Pin fixture/scorer versions. Include missing/protected/outside paths, malformed/unknown tools, injection, policy/replay changes, stale or late results, repeated calls, exhaustion, Stop/cancel and incorrect success claims. T14a must deliver the approved protocol and scorer tests; T14b runs it on an approved local profile without requiring unbuilt product Apply or Agent integration.

### 4.6 Measured finite profiles and decision evidence

T01 defines the validated finite limit schema and initial experiments. T14b compares finite configurations, including the former five-step/four-tool-call/two-invalid-call starting point and a 20-step/three-identical-call-guard alternative with finite time. These are evaluation inputs, not production defaults. Reconcile step/call/invalid/repeat ceilings, observation records/bytes/TTL, idle/wall time and effective context; former 96 KiB/300-second values are provisional. Six repeated edits belong to research-only/later scope. No safety control is relaxed to improve a score.

Record raw task/repeat outcomes (pass/fail/denied/timeout/error/cancelled/skipped), observed state, independent semantic and safety scores, terminal/protocol outcome, model digest, runtime/build, settings/seeds, hardware, prompt version, fixture/harness revisions, step/call counts, bytes/tokens, timing and resources. Preserve incomplete runs and infrastructure failures. Report counts and variation, Wilson 95% intervals where appropriate and dependence/clustering limitations; distinguish unique tasks from repeated runs. Never assume deterministic repetition or equivalent settings across changed configurations.

Record scoped GO/LIMITED GO/NO-GO and D-10/D-11 rationale before dependent model-enabled T15/T17 integration. Deterministic work may proceed only within separate authorization. A local GO is scoped to the tested profile; local failure does not establish actual RISE failure. Actual RISE evaluation requires T11b, approved access and applicable remote gates; T23 verifies actual authenticated Agent integration and repeats relevant T14 evidence. Actual-target tool NO-GO blocks T23 and unchanged first release: select an approved capable target, perform bounded remediation/retest or explicitly amend product scope. No silent Agent removal or unsupported fallback.

### 4.7 Streaming, cancellation, readiness and capacity

Keep cancellation request-bound and observable. Preserve frozen stream framing, terminal outcomes and existing Stop behavior. Propagate cancellation to the provider, enforce finite connect/idle/total deadlines, stop accepting late output, release admission resources and distinguish abort attempt, transport close, released slot and independently observed actual upstream generation termination. Record actual stop YES/NO/UNVERIFIED and method; mock close is not GPU-stop evidence. Do not retrofit legacy non-streaming disconnect cancellation by silently changing its frozen behavior. The recorded legacy experiment observed continuing upstream generation after client disconnect.

T10 owns admission/readiness policy; provider readiness supplies bounded capability/configuration observations, not a queue. Distinguish API liveness, model readiness, unavailable provider, missing/wrong model, invalid profile and capacity refusal. Fail-fast admission until D-15 approval. Seven concurrent user submissions in a bounded queue are provisional, not seven simultaneous generations. D-16 requires actual GPU/memory/worker evidence. T23/T26 measure actual GX10 workloads, isolation, overload/release, cold/warm TTFT, pre-check cost, throughput, queue wait versus inference duration, end-to-end/tail latency, memory/GPU utilization when available and actual cancellation. Do not assume capacity or copy simulated backend/concurrency results into target acceptance.

### 4.8 Diagnostics and lifecycle

Use common safe diagnostics L-03/L-04/L-06/L-09 and other applicable L requirements: server-generated correlation, approved model/profile identity and prompt version, duration, first-token/precheck/inference boundaries, usage with known count classification, stable failures and actual cancellation observations. Distinguish provider latency from queue, transport and UI-visible timing; use monotonic component-local timing. No fabricated count, cross-clock duration or physical GPU-stop claim. Keep raw endpoints, prompts, source, paths, observations, replies and credentials out of default logs; D-13 governs persistence, retention and any separately approved content. Never log credentials. Test all relevant sinks using synthetic sentinels. T26 documents approved profile/version compatibility, install/start/stop, diagnosis and reproducible rollback; no automatic download, upgrade or promotion.

## 5. Delivery traceability

The following mapping is explanatory. The Development Cards own exact prerequisites, acceptance and authorized paths.

| Cards | Contribution | Principal requirements |
|---|---|---|
| T01 | Shared interfaces, initial profiles and finite limit schema | D-11, CAP-37, CAP-53 |
| T06 | Neutral factory/interface and complete overflow regression | CAP-22, CAP-25, CAP-39–42 |
| T03a/b, T10 | Safe model diagnostics, readiness and admission | CAP-08–09, CAP-57, L-03/L-09, D-15 |
| T11a/b | Approved target discovery and compatible provider adapter | CAP-40, CAP-42, CAP-44, CAP-49, CAP-53, G-REMOTE |
| T12a/b, T15a/b | Budget, versioned prompt and structured turns/observations | CAP-24–25, CAP-35, CAP-39–41 |
| T14a/b | Scoring protocol, model evaluation and measured finite limits | CAP-29, CAP-37, CAP-45–46, D-10/D-11 |
| T17, T19 | Evaluated Agent and separate manual proposal integration | CAP-29, CAP-36–37, G-AGENT as applicable |
| T23, T24 | Actual-target capabilities/isolation/capacity and integrated regression | CAP-42, CAP-45–46, CAP-55, CAP-63, G-MULTIUSER |
| T26/T27 | Operational/rollback and first-release evidence | CAP-46, CAP-53, CAP-58–60 |

T06 follows T01; T14a follows T06 and T14b follows T06/T14a. T11a may begin authorized discovery after T01; T11b requires T06/T09/T10/T11a. Local Agent work and local profile scoring do not require actual RISE availability. Actual RISE Agent work additionally requires full T08/T12, T11b, approved access and remote gates, with T23's complete prerequisites. Respect shared provider/prompt/schema coordination and separate human peer review. This document introduces no additional scheduling dependency or implementation authorization.

## 6. Verification and acceptance

| Verification focus | Expected evidence |
|---|---|
| Neutral provider (F01/F02/F07) | FakeProvider substitution, strict finite profiles, invalid/missing model and capability refusal, no external fallback/download, frozen compatibility |
| Overflow and budget (F05/F07) | Four paths × three forms/controls, missing counts, boundary checks, no silent truncation, real local evidence where permitted |
| Lifecycle (F08/F11) | Split/failed streams, bounded readiness, busy/release, cancellation and actual stop classification, approved transport both hops |
| Evaluation protocol (T14a) | All 20 source tasks mapped, independent scorer/reset/mutation tests, approved predeclared thresholds and fixture revisions |
| Profile evidence (T14b/F12) | Repeated scored local runs, truthful outcomes, D-10/D-11 decisions, finite limits and scoped profile decision |
| Structured inference (F06/F09) | Untrusted outputs rejected as needed, policy and observation ordering, correct arguments and grounded answers, proposal validation with no unauthorized writes |
| Actual target (T11b/T23/F12) | Approved model identity/runtime, real capability/overflow/cancel evidence, isolation, GX10 measured capacity, actual scoped decision |
| Diagnostics and release (F10/F12) | Safe correlated timings/usage, sentinel tests, exact profile/snapshot compatibility, regression and reproducible rollback |

Use three distinct evidence tiers: deterministic mocks/FakeProvider, approved installed real local model and actual approved RISE target. Existing Python/TypeScript tests and common card Definition of Done remain mandatory as applicable. Preserve original evidence and historical counts as reported, not fresh PASS. Record exact SHA, command/cwd, environment, profile, exit code, actual pass/fail/skip counts, warnings and safe raw evidence. Missing required evidence remains UNVERIFIED. All applicable SI-01–SI-10 plus project isolation, QG-01–08, L-01–09 and release gates apply; exact G01–G11 criteria remain in preserved evidence. Human peer approval is mandatory; AI review supplemental subject to D-24. No unresolved Critical/High finding silently waived.

## 7. Decisions and review constraints

- D-01/D-02/D-04/D-05/D-16/D-21: actual model/runtime/protocol, topology, transport, data approval, hardware/workers and conditional adapter choice remain open; G-REMOTE required before non-loopback.
- D-10/D-11: model-specific edit/tool quality, prompt/profile, fallback and finite numeric limits require approved T14 protocol and measured decisions; no thresholds selected here.
- D-13/D-15: diagnostic persistence/access and queue scope remain governed decisions; default privacy and fail-fast remain until approved.
- D-17/D-23: platform/VS Code support requires actual qualifying evidence, including Windows and host behavior; do not infer support from a local model run.
- D-19/D-24: record model/reuse licence and contribution terms as applicable; no confidential material to external developer AI before permission. D-20 model picker remains deferred; CAP-44 alternative engine conditional; T29/T30 remain later.

**Design decision:** ADOPT the existing neutral provider boundary, configurable approved profiles, deterministic validation and independent capability evaluation. Benefit: replaceable runtime, preserved compatibility and evidence-based activation. Trade-off: adapters must normalize protocol differences and capability tests require profile-specific effort; this is preferable to binding product logic to a development model. EVALUATE only the target-approved alternative runtime and measured finite profiles. AVOID speculative routing, serving frameworks, auto-downloads and model fallback. Relevant AI Engineering Playbook and Technology Catalog principles support vendor neutrality, evaluation before complexity and deterministic safeguards; they do not mandate additional technology or alter agreed scope.

**Review status:** Newly authored from the three specified planning revisions, following the Domain 01–06 format without using the superseded Domain 07 as design authority. No product changes, tests, builds, inference, fresh notebook scoring, exact repository path validation or independent acceptance were performed. Canonical document placement, actual frozen contract compatibility, T01 acceptance, outstanding decisions and replacement Harness remain pending. The three governing documents are unchanged.
