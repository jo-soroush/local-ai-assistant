# RISE Local AI Coding Assistant — Section 07: Model & Inference

**Document type:** Development plan and architecture baseline\
**Status:** Supporting plan under the owner-adopted Master Plan; no RISE ownership or approval\
**Version:** 1.0\
**Date:** 2026-11-16\
**Scope:** Section 07 of the nine-section RISE architecture\
**Target file:** `docs/development-plan/07_MODEL_INFERENCE.md`

> This document describes proposed requirements and implementation milestones. It is **not** a claim that the target features have been built or tested. The current-state statements below are drawn from the team's November 2026 read-only Claude Code audit; runtime behavior and performance need verification against the checked-out source and actual deployment.

---

**Project authority.** This is the owner’s independent personal Local AI Coding Assistant, distinct from the separate Personal AI Coding Agent project. The owner-adopted [Master Plan](00_MASTER_PLAN.md) governs the working roadmap; CI is mandatory for V1 completion. RISE is not the owner or sponsor. RISE-specific infrastructure, policy and organizational approvals apply only to a proposed future RISE adoption, not ordinary personal development. Existing branding is retained; technical safety gates and individual task authorization remain required.

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27).

## RISE team integration applicability — draft

**Historical/current applicability.** Original 2026-11-16 source assessments, examples and diagrams below are historical, not fresh verification. Streaming/Stop and the bounded [C07 contract](../tasks/C07_TASK_CONTRACT.md) were completed under [owner-approved MS-01 closure, 2026-11-27](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27); G01–G11 remain **UNVERIFIED** mandatory MS-11/V1 checks. The owner-adopted personal roadmap remains distinct from proposed §18: **DRAFT / NOT OWNER-ACCEPTED**, team governance inactive, all 30 cards **PLANNED / NOT AUTHORIZED**. Team interfaces remain proposed pending owner acceptance, T01 freeze and separate card GO; no organizational adoption, infrastructure access or deployment permission is inferred. Historical sequencing does not waive applicable security controls or acceptance criteria.

**PLANNED / NOT AUTHORIZED.** The owner requests team development by John, Sahar and Philip. [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) is the single proposed successor delivery/sequence; [team API v1](../contracts/RISE_TEAM_API_V1.md) owns shared interface details. Current proposed cards: [T06](../tasks/team/RISE-T06.md) · [T11a](../tasks/team/RISE-T11a.md) · [T11b](../tasks/team/RISE-T11b.md) · [T14](../tasks/team/RISE-T14.md) · [T15](../tasks/team/RISE-T15.md) · [T23](../tasks/team/RISE-T23.md).

Final runtime/model unknown. Configurable supported adapter selection and neutral capabilities/counting/readiness/structured turns; protocol-specific code remains in adapters. Local Ollama is development baseline, not assumed RISE target.

The final test policy permits existing mocks/FakeProvider, real local-model development tests and actual RISE verification; no mock/local PASS establishes RISE compatibility. Assignments rotate per card, with separate human reviewer, independent Claude review and owner acceptance. None of those future reviews/acceptances is claimed here. The personal-project origin, source-only observations and older future work packages below remain historical input; their conflicting future order/scope is explicitly reconciled by §18, not a second active sequence. MS-00/MS-01 and G01–G11 remain as recorded.

## 1. Executive summary

The owner is independently developing a personal VS Code coding assistant with a separate Python/FastAPI backend and a local language model. **Model & Inference** owns the reliable, efficient, governed execution of approved models. The primary goal is to supply useful code-related responses without sending source code to external AI providers.

**Historical baseline (2026-11-16):** a provider interface and Ollama adapter exist; the reported default model is `qwen2.5-coder:7b`; the present chat endpoint returns a complete response rather than a token stream. The prototype is loopback-only. Model switching, model-driven tool calling, measured latency budgets, and remote inference deployment are not yet verified/implemented.

**Original recommended direction (2026-11-16):** retain the small provider abstraction, improve observable streaming and cancellation first, benchmark the actual model against representative coding tasks, and make multi-model or multi-user serving a conditional decision based on RISE infrastructure and evidence.

### 1.1 Decisions at a glance

| Decision | Classification | Reason |
|---|---|---|
| Keep the existing provider abstraction | **ADOPT** | Separates application logic from Ollama-specific behavior |
| Add streaming and cancellation | **ADOPT** | High user value, prerequisite for responsive operation |
| Measure coding and structured-output quality | **ADOPT** | Prevents architecture decisions based on model marketing claims |
| Establish reproducible latency and memory benchmarks | **ADOPT** | Required to size hardware and set practical limits |
| Add runtime model switching | **EVALUATE** | Only if the pilot needs more than one approved model |
| Add a vLLM adapter | **EVALUATE** | Only after hardware, throughput, and concurrency requirements are known |
| Fine-tuning, custom model training, and premature model routing | **AVOID for now** | Unjustified cost and complexity without a measured failure mode |
| Cloud inference endpoints | **AVOID** | Violate the owner’s local/no-cloud-AI requirement |

---

## 2. Purpose, ownership, and boundaries

### 2.1 Responsibilities

This section is responsible for:

1. Selecting and evaluating coding-capable models.
2. Accessing approved local/on-premises inference engines.
3. Defining stable provider contracts for generation, streaming, errors, and cancellation.
4. Enforcing prompt/context and output limits at the inference boundary.
5. Measuring latency, throughput, and hardware utilization.
6. Managing approved model configuration and lifecycle.
7. Evaluating structured output and model-requested tool calls.
8. Handling inference failure, timeouts, and recovery without data loss.
9. Enforcing local-only routing, model provenance, and operational controls.

### 2.2 Explicit non-responsibilities

- **Section 01 — User Interface:** presentation of tokens, Stop button, model UI.
- **Section 02 — Workspace & Context:** selecting and authorizing file content.
- **Section 03 — Conversation & Memory:** transcript retention and history selection.
- **Section 04 — API & Communication:** public endpoint format, HTTP/SSE lifecycle, API authentication.
- **Section 05 — Agent Orchestration:** agent loop and tool-selection policy.
- **Section 06 — Tools & Code Editing:** file reads/writes, diffs, approval, apply.
- **Section 08 — Security & Governance:** organization-wide identity, policy, retention, and approvals.
- **Section 09 — Operations & Reliability:** deployment, monitoring, CI, service capacity and incident response.

These boundaries describe *responsibility*, not separate microservices. Most inference adapter code remains inside the existing FastAPI backend.

### 2.3 Non-negotiable constraints

- Model execution and source-code processing remain on owner-authorized local/on-premises infrastructure.
- No prompts, code, tool results, or generated responses are sent to cloud AI services.
- The backend may leave loopback **only after** owner-approved network, authentication and TLS gates pass. RISE hosting is an additional conditional future adoption requiring organizational sign-off.
- The backend must not open developer workspace paths supplied by a client.
- The model cannot directly write files, run arbitrary shell commands, or bypass user approval.
- Defaults must fail closed when endpoints, configuration, or model identity are unknown.

---

## 3. Historical planning baseline and verification needs

**Historical pre-streaming source findings:** the `generate()`-only/`stream:false`/timeout-only entries below describe the November 16 review, not current C07. The implemented adapter foundation now includes `generate`, `stream` and `model_info`; Streaming/Stop completion and remaining inference/GUI limits are in [verification §11](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27). The recorded P02 token-preflight latency sample below retains its original scope and limitations; no measurement is rerun here.

The November 2026 static review of the prototype described the following. **Verify file names, signatures, and behavior before implementation**, because the review was read-only and did not run tests.

| Area | Reported current state | Evidence to recheck | Status |
|---|---|---|---|
| Provider interface | Protocol exposes `generate()` | `backend/app/llm/base.py` | Implemented baseline |
| Provider factory | Selects/caches provider | `backend/app/llm/factory.py` | Implemented baseline |
| Ollama integration | Calls local Ollama chat API | `backend/app/llm/ollama.py` | Implemented baseline |
| Default coding model | `qwen2.5-coder:7b` | environment/config and `/v1/model-info` | Configured; operational verification needed |
| Model endpoint policy | Loopback HTTP restriction | `backend/app/config.py` | Implemented local security constraint |
| Context/window discovery | Ollama-specific checks and token pre-check | `backend/app/llm/ollama.py` | Partial; cost unmeasured at the historical source-only review. Token pre-check overhead was measured in P02, with a mean of 0.066717 seconds under the tested conditions (see docs/VERIFICATION.md §5.4). This sampled local measurement is not a performance guarantee or a RISE GX10 result. |
| Streaming | `stream:false` and buffered client response | `ollama.py`, `client.ts` | Missing |
| Cancellation | Client timeout only; upstream cancel unverified | `client.ts`, adapter | Missing/unverified |
| Structured edits/tool calls | Model tool API has not been evaluated | `docs/LIMITATIONS.md`, schemas | Missing |
| Performance metrics | No measured first-token, throughput, or GPU baseline | logs/tests | Missing |
| Runtime model switching | Provider factory cached | `factory.py` | Missing |
| vLLM production adapter | Not present in audited source | `backend/app/llm/` | Missing |

**Important:** `tool_results` in the current API is not evidence of model-driven tool calling. User-selected attachment results and model tool invocations are distinct capabilities.

### 3.1 Initial architecture (as reported)

```mermaid
flowchart TD
    A[VS Code Extension] -->|HTTP JSON, loopback| B[FastAPI Backend]
    B --> C[Prompt Builder]
    C --> D[LLM Provider Interface]
    D --> E[Ollama Adapter]
    E -->|Local Ollama API| F[Approved Coding Model]
    F --> E --> B --> A
```

### 3.2 Target architecture (incremental, not a rebuild)

```mermaid
flowchart TD
    UI[VS Code Extension] -->|Existing chat API / new SSE stream| API[FastAPI API Layer]
    API --> PB[Prompt + Token Budget]
    PB --> PI[LLM Provider Contract]
    PI --> OA[Ollama Adapter - adopt first]
    PI -.-> VA[Optional vLLM Adapter - evaluate]
    OA --> O[Owner-approved Local Model]
    VA -.-> V[Owner-approved Server Model]
    PI -->|token / done / error, cancellation| API
    API --> UI
    OBS[Safe Timing + Error Metrics] -.-> PI
    POL[Approved Endpoint + Model Policy] -.-> PI
```

The **provider contract** is a logical Python interface; it does not imply a gateway, proxy, or extra service.

---

## 4. Subsystem definitions

### 7.1 Model Selection & Evaluation

**Purpose:** choose models based on measured coding usefulness, reliability, available resources, and acceptable licenses.

**Required capabilities**
- Maintain a short approved model inventory: name, exact tag/digest, license, origin, quantization, intended tasks, context setting, and hardware requirements.
- Evaluate realistic prompts: explanation, bug localization, concise code generation, edit proposals, long-context questions, and tool-call decisions where applicable.
- Separate functional correctness from fluency and presentation.
- Include both simple and difficult cases; measure failure and refusal behavior.
- Record test data, model settings, execution environment, and results for reproducibility.

**Initial approach**
- Use the current Qwen coding model as a **baseline**, not as a predetermined winner.
- Compare only a small number of owner-approved alternatives after hardware capabilities are known.
- Never select a model solely from published leaderboard claims or parameter count.

**Acceptance criteria**
- A documented benchmark suite can be rerun with the same prompts and settings.
- Each candidate has explicit pass/fail results, resource usage, and a license check.
- The chosen model is justified against the owner-selected tasks it must support.

### 7.2 Inference Engine Management

**Purpose:** run the chosen model using an approved on-premises engine with predictable availability.

**Required capabilities**
- Validate that the target engine is reachable and serves the expected model.
- Distinguish inference-engine failure from model-not-installed and capacity errors.
- Expose readiness separately from mere FastAPI liveness.
- Support operator-controlled restarts and version upgrades.
- Keep engine URLs under a strict approved-host policy; do not accept arbitrary URLs in user prompts.

**Initial approach:** keep Ollama for the prototype; evaluate vLLM only if model compatibility, GPU platform, batching, or multi-user throughput warrants it.

**Acceptance criteria:** wrong/missing models produce actionable errors, and a degraded inference engine does not masquerade as a healthy AI service.

### 7.3 Model Provider Abstraction

**Proposed team interface owner:** [T06](../tasks/team/RISE-T06.md) defines the minimal provider-neutral capability, readiness, counting/token-budget and structured-turn contracts under the [provider boundary](../contracts/RISE_TEAM_API_V1.md#provider-boundary-and-capability-profile), preserving existing generate/stream compatibility. The conceptual signature below is historical, not a second frozen interface. Local Ollama is the development baseline only; actual RISE model/runtime/protocol are unknown, with isolated adapters for protocol differences.

**Purpose:** prevent API, prompts, and UI from depending on Ollama-specific response formats.

**Proposed conceptual contract (not implementation code):**

```text
LLMProvider
  generate(messages, options, cancellation) -> completion
  stream(messages, options, cancellation) -> async events
  model_info() -> approved model metadata
  [optional] count_tokens(messages) -> estimate/count
```

**Contract rules**
- Use typed request/response and error categories.
- Preserve the existing non-streaming route during migration.
- Define consistent `token`, `done`, and `error` event semantics for Section 04.
- Make cancellation cooperative and observable; never assume disconnect stops inference without a test.
- Keep Ollama `num_ctx`, streaming chunks, and token-probe behavior inside its adapter.
- Do not make every future provider implement optional features it cannot safely support.

**Acceptance criteria:** tests can substitute a fake provider without importing Ollama transport details into endpoint logic.

### 7.4 Context Window & Token Management

**Purpose:** avoid silent truncation and predictable context-overflow failures.

**Required capabilities**
- Discover or configure the effective context limit of each approved model.
- Budget for system instructions, user text, permitted context, history, tool results, and generated output.
- Return a clear error or explicit trimming report if the budget cannot be satisfied.
- Ensure the system and security instructions are never silently removed.
- Coordinate with Section 03 on oldest-history trimming and Section 02 on selecting code context.

**Avoid**
- Assuming that the model's advertised maximum equals the reliable context setting on installed hardware.
- Counting tokens with an additional full generation call indefinitely without measuring its latency cost.
- Dropping workspace context or attachments without notifying the user.

**Acceptance criteria:** boundary tests cover small and oversized requests, Unicode, multi-turn conversations, and different configured context limits.

### 7.5 Inference Performance Optimization

**Purpose:** make speed/capacity decisions using evidence, not guesswork.

**Metrics to collect**
- Time to first visible token (TTFT).
- End-to-end latency and tokens generated.
- Generation throughput (tokens/s) and prompt-processing latency where available.
- Cancellation-to-stop time.
- Peak RAM/VRAM and model load/warm-up time.
- Latency at one and multiple concurrent users, once capacity is defined.
- Frequency and cost of token-count preflight calls.

**Experiment controls**
- Record hardware, OS, Ollama version, exact model digest, quantization, prompt sizes, context settings, and concurrency.
- Run warm and cold measurements separately.
- Use representative coding tasks, not only trivial greetings.
- Report sample sizes and variability; never advertise a single best-case measurement as typical.

**Acceptance criteria:** a benchmark report provides baseline measurements and identifies at least one actual bottleneck before optimization work is accepted.

### 7.6 Model Configuration & Lifecycle

**Purpose:** control which models and configurations are used in an auditable, predictable manner.

**Required capabilities**
- Environment-/server-controlled model selection with an approved allowlist.
- Exact configured model identity visible in diagnostics.
- Explicit behavior on model missing, mismatch, or unsupported capabilities.
- Configuration schema validation at startup.
- A planned reload strategy; no requirement for live switching until approved by the owner.
- Versioned configuration and rollback instructions.

**Acceptance criteria:** unsupported model configurations fail with clear errors and cannot silently switch to external endpoints.

### 7.7 Structured Output & Tool Calling

**Evidence/decision boundary:** separately authorized model-independent implementation and deterministic mocks/FakeProvider need not wait for RISE access; actual local-model integration is a distinct tier. Mandatory RISE tool-calling acceptance needs actual target evidence through T11a/T11b/T14/T15/T23. A mock/local PASS cannot satisfy it. The [NO-GO gate](../contracts/RISE_TEAM_API_V1.md#mandatory-rise-tool-calling-decision-gate) requires an explicit owner target/remediation/reviewed-scope decision if the required target is incompatible; no silent Agent removal or runtime adoption.

**Purpose:** assess whether the model can produce dependable machine-readable outputs before Agent Orchestration relies on them.

**Required capabilities**
- Evaluate constrained JSON/edit proposal outputs separately from conversational answers.
- Evaluate read-only tool selection and argument validity with a controlled set of scenarios.
- Reject malformed or unauthorized tool requests before execution.
- Keep tool execution in the Extension or another trusted, permissioned executor; the model only proposes.
- Define a pass threshold before building an agent loop.

**Initial benchmark**
- Begin with 20–30 representative tool-choice prompts spanning valid, ambiguous, malicious, and no-tool situations.
- Measure correct tool choice, correct arguments, schema validity, and unauthorized-path attempts.
- Include repeated runs to expose nondeterminism.
- Set the go/no-go threshold **before** examining results; threshold remains a team decision.

**Acceptance criteria:** written evidence supports an explicit `GO`, `LIMITED GO`, or `NO-GO` decision for model-driven tool calling.

### 7.8 Inference Reliability & Error Handling

**Purpose:** maintain accurate request state under failures, disconnects, and slow inference.

**Required capabilities**
- Typed errors for model missing, engine unreachable, timeout, context overflow, invalid output, overload, and cancelled request.
- Idle timeout during streaming, with an explicit terminal event on errors.
- Cancellation propagation through client, API, provider, and inference engine.
- No infinite automatic retries of expensive generations.
- Limit in-flight requests and avoid presenting queue wait as model-generation timeout.
- Ensure old `/v1/chat` behavior remains compatible during streaming rollout.

**Acceptance criteria:** automated tests cover normal completion, interrupted stream, malformed chunks, idle timeout, client disconnect, and cancelled generation. Real Ollama cancellation is verified manually.

### 7.9 Model Security & Governance

**Purpose:** ensure model use complies with the owner’s confidentiality, licensing and deployment rules; additional RISE rules apply only to proposed organizational adoption.

**Required capabilities**
- Explicit model download/provenance procedure approved by the owner.
- License and permitted-use assessment before deployment.
- Restricted egress/network access for inference workloads, with documented exceptions for approved installation/update activities.
- No cloud fallback, telemetry leakage, or external font/assets from application UI.
- Minimal logs: identifiers, timings, safe status codes; no raw prompts, code, attachments, credentials, or full completions by default.
- Separate policy for model artifacts and data retention, including audit requirements.
- Treat model responses as untrusted input; validate all machine-readable actions.

**Acceptance criteria:** local-only data-flow review and deployment configuration can demonstrate where model requests go; disallowed endpoints are rejected.

---

## 5. End-to-end workflows

### 5.1 Standard chat, existing behavior

1. User explicitly selects applicable workspace context.
2. Extension validates and sends approved data to FastAPI.
3. Backend builds the request and calls the provider.
4. Ollama returns a complete response.
5. Backend replies with text or a typed error.

### 5.2 Streaming chat, target Phase MI-P1

1. Extension requests a stream and records a request identifier.
2. Backend creates a cancellable provider request.
3. Provider yields validated text deltas in order.
4. API converts deltas to versioned stream events.
5. Extension renders incremental text and can issue Stop.
6. Completion, cancellation, and error states terminate distinctly.
7. Server releases resources and verifies that upstream inference ended.

```mermaid
sequenceDiagram
    participant V as VS Code Extension
    participant A as FastAPI
    participant P as Provider Adapter
    participant O as Ollama
    V->>A: POST /v1/chat/stream
    A->>P: stream(messages, options)
    P->>O: /api/chat (stream=true)
    loop Each generated delta
        O-->>P: chunk
        P-->>A: token event
        A-->>V: SSE token
    end
    alt User presses Stop
        V--xA: Abort request
        A--xP: Cancel provider stream
        P--xO: Close upstream transport
    else Completed
        O-->>P: done
        P-->>A: done
        A-->>V: SSE done
    end
```

The diagram shows **intended behavior**; in particular, cancellation stopping Ollama compute needs real runtime verification.

### 5.3 Structured edit proposal, future target

1. Section 06 supplies an explicitly selected file/content target.
2. Backend asks the model for a constrained edit proposal.
3. The provider validates output syntax, not permission to apply it.
4. Section 06 verifies path, original content hash, and edit shape.
5. Extension displays a native diff and waits for explicit approval.
6. Only the Extension applies the approved change to the local workspace.

**The model does not obtain filesystem write privileges.**

---

## 6. Incremental development roadmap

**Historical section packages.** MI-P0–MI-P9 and their original dependency/priority labels are retained as planning history, not a second active roadmap or implementation GO. Proposed team scheduling uses [Master Plan §18](00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) and T06, T11a, T11b, T14, T15 and T23 (linked above), with separate owner authorization and the existing acceptance/security gates. Recorded MS-00/MS-01 completion is not reopened, and unrelated packages are not declared complete.

The numbering below identifies **work packages**, not an instruction to build everything immediately. Coordinate shared work with Sections 04, 05, 08 and 09 to avoid duplicate implementations.

### MI-P0 — Provider baseline and contract verification

**MS-00 reconciliation:** Original provider behavior, disconnect observations and sampled preflight overhead are recorded and the baseline milestone is COMPLETE. The bounded C07 stream contract and implementation are now owner-accepted under MS-01 (verification §6). Later token/tool contracts and representative quality/cold/TTFT/performance evaluation retain their own scope and verification requirements.

- **Priority:** P0 — **ADOPT**.
- **Goal:** confirm actual interface, configuration, errors, tests, and non-streaming behavior.
- **Tasks:** inspect current source; document model capabilities; add focused characterization tests if gaps are found; preserve `/v1/chat` compatibility.
- **Likely files:** `backend/app/llm/base.py`, `factory.py`, `ollama.py`, current API/provider tests.
- **Exit criteria:** provider responsibilities and error semantics are documented; existing tests pass and results are recorded.
- **Out of scope:** refactor for hypothetical providers.

### MI-P1 — Streaming and cancellation

- **Priority:** P0 — **ADOPT**.
- **Goal:** incremental tokens and working Stop behavior.
- **Tasks:** add provider streaming; coordinate SSE event protocol with Section 04; propagate abort; define mid-stream error/done states; add parser and disconnect tests.
- **Likely files:** `base.py`, `ollama.py`, `main.py`, `schemas.py`, extension client/host/webview, tests.
- **Exit criteria:** visible incremental output, one active request per view, explicit cancelled state, existing route unchanged, and verified upstream stop.
- **Risk:** closing the HTTP connection may not release Ollama resources as expected.

### MI-P2 — Model evaluation baseline

- **Priority:** P0 — **ADOPT**.
- **Goal:** evidence-based model choice.
- **Tasks:** define representative tasks, scoring rubric, fixed generation settings, reproducible prompts and model metadata.
- **Deliverable:** benchmark specification and results for the current model; comparison candidates only after the owner approves.
- **Exit criteria:** results contain correctness, failure cases, latency, model identity and license status.
- **Risk:** uncontrolled benchmark prompts and subjective scoring.

### MI-P3 — Context and token-budget improvements

- **Priority:** P1 — **ADOPT**.
- **Goal:** predictable long-context behavior.
- **Tasks:** separate token estimation from generation, enforce prompt/output budgets, expose explicit trimming reasons, coordinate with Section 03.
- **Exit criteria:** no silent truncation; tested boundaries and no dropped system instructions.
- **Risk:** differing tokenizers/provider token-count reports.

### MI-P4 — Latency, throughput and GPU measurements

- **Priority:** P1 — **ADOPT**.
- **Goal:** identify performance limits and capacity needs.
- **Tasks:** measure TTFT, tokens/s, memory, warm-up, pre-check overhead, cancellation, prompt-size sensitivity.
- **Deliverable:** benchmark report with environment and variability.
- **Exit criteria:** one quantified optimization decision; no unsupported speed claims.
- **Risk:** using developer-laptop results to size the future RISE server.

### MI-P5 — Model configuration and lifecycle

- **Priority:** P1 — **EVALUATE**.
- **Goal:** safe, operator-controlled model configuration.
- **Tasks:** approved model registry/allowlist, exact identity in diagnostics, startup validation, documented model replacement and rollback.
- **Exit criteria:** missing/mismatched model fails clearly; no unauthorized endpoint accepted.
- **Out of scope:** arbitrary end-user model downloads and unapproved runtime switching.

### MI-P6 — Structured output and tool-calling evaluation

- **Priority:** P0 gate for Section 05 — **EVALUATE**.
- **Goal:** determine whether the chosen model supports a bounded agent reliably.
- **Tasks:** evaluate JSON schema adherence, tool choice and arguments, adversarial text, repeated trials, read-only tool set.
- **Exit criteria:** scored report and explicit go/no-go; no Agent Loop until gate passes.
- **Risk:** apparently valid JSON can still propose unsafe or incorrect actions.

### MI-P7 — Reliability, timeout and recovery hardening

- **Priority:** P1 — **ADOPT**.
- **Goal:** predictable errors and resource cleanup.
- **Tasks:** model/engine errors, timeouts, disconnect, cancellation cleanup, overload classification, health integration.
- **Exit criteria:** automated fault-injection tests and no silent partial-success state.

### MI-P8 — Alternative engine evaluation (vLLM or other)

- **Priority:** P2 — **EVALUATE only if needed**.
- **Goal:** test whether a different engine materially improves approved use cases.
- **Prerequisites:** Owner-selected hardware, candidate model compatibility, concurrency needs, measured Ollama baseline.
- **Tasks:** build a small adapter spike; compare correctness, first-token latency, throughput, memory, deployment effort and security.
- **Exit criteria:** documented adopt/reject decision and rollback path.
- **Avoid:** adding a model gateway solely to support a second engine that is not deployed.

### MI-P9 — Model governance and on-premises deployment controls

- **Priority:** P0 before organizational deployment — **ADOPT**.
- **Goal:** approved inference endpoints, model provenance and handling rules.
- **Tasks:** Owner sign-off on licenses, download process, egress restrictions, endpoint allowlist, logging/retention policy, access controls via Sections 08/09.
- **Exit criteria:** approved deployment checklist and verified local-only traffic paths.
- **Hard gate:** no shared-network deployment before authentication and transport security are complete.

### 6.1 Suggested implementation order

1. **MI-P0 + MI-P1** together with Section 04 streaming/cancellation.
2. **MI-P2 + MI-P4** to obtain quality and performance baselines (may run while UI work continues).
3. **MI-P3 + MI-P7** to strengthen context handling and failure behavior.
4. **MI-P6** as a controlled evaluation before Agent Orchestration.
5. **MI-P5 + MI-P9** aligned with owner deployment decisions; RISE decisions apply only to proposed adoption; **MI-P9 is a mandatory gate for organizational deployment** and can move earlier.
6. **MI-P8 only if a measured capacity/model gap justifies it**.

---

## 7. Cross-section dependencies

| Section | Dependency and ownership rule |
|---|---|
| 01 — User Interface | Renders stream, Stop state, errors, model identity; never handles inference protocol details directly |
| 02 — Workspace & Context | Owns permitted workspace content; provider does not open local files |
| 03 — Conversation & Memory | Owns transcript lifecycle; inference receives an explicitly constructed message list |
| 04 — API & Communication | Owns SSE wire contract, timeouts, request IDs, auth at network boundary |
| 05 — Agent Orchestration | Consumes model decisions only after tool-call benchmark gate; owns loop and step limits |
| 06 — Tools & Code Editing | Owns validation/approval/apply; model output is never trusted as an instruction to write |
| 08 — Security & Governance | Sets policy for approved models, credentials, transport, log retention and audits |
| 09 — Operations & Reliability | Runs engine, metrics, health checks, CI and capacity management |

### 7.1 Avoid implementation duplication

- Only **one** canonical streaming event contract (Section 04).
- Only **one** provider protocol (Section 07).
- Only **one** token-budget policy, coordinated with Sections 02/03.
- No separate queue implementation inside both API and adapter.
- No second permission policy in the model layer that conflicts with the Extension's file controls.

---

## 8. Verification and test strategy

### 8.1 Provider unit tests (mock transport)

| Case | Expected result |
|---|---|
| Normal non-streaming completion | Preserves existing typed response |
| Normal streaming completion | Ordered deltas followed by exactly one terminal `done` event |
| Chunk split across transport reads | Parser reconstructs events without losing text |
| Early disconnect / user Stop | Cancellation propagates; resources close; UI identifies cancellation |
| Mid-stream engine error | Explicit `error`, never a false success |
| Idle timeout | Deterministic timeout and cleanup |
| Model not installed | Typed actionable error; no external fallback |
| Context too large | Controlled error or documented trimming, no silent data loss |
| Invalid structured output | Rejected; no tool execution or file change |
| Unknown/disallowed inference URL | Refused before sending a prompt |

### 8.2 Integration tests

- FastAPI endpoint with fake provider to verify stream ordering and headers.
- Provider integration against a designated local Ollama test instance.
- Old `/v1/chat` route regression test.
- Concurrency and backpressure test coordinated with Section 04/09.
- Explicit check that prompt/code text does not appear in logs.

### 8.3 Manual pilot checks

- Measure cold and warm TTFT with a fixed prompt and model digest.
- Press Stop mid-generation; verify upstream work actually stops, not just the UI rendering.
- Disconnect the extension while streaming; verify cleanup.
- Test a long context, missing model, restarted Ollama process and unavailable GPU.
- Inspect outbound network destinations in a controlled test environment.

**Reporting rule:** record real commands, versions, test counts and observed results. Never mark an unexecuted test as passed.

---

## 9. Security and failure scenarios

| Scenario | Control | Acceptance evidence |
|---|---|---|
| Unapproved cloud/remote endpoint configured | Explicit allowlist and fail-closed validation | Invalid endpoint rejected before request |
| Prompt contains credentials or sensitive code | Client permissions + no body logging + approved retention | Tests and log inspection |
| Model proposes dangerous tool path | Tool authorization outside model | Invalid request rejected without action |
| Model returns malformed JSON for edit | Strict schema and safe failure | No file written |
| User cancels during generation | Full cancellation propagation | Upstream compute release observed |
| Ollama dies mid-stream | Typed error and cleanup | Fault-injection test |
| Excess context reaches engine | Budget validation | Explicit overflow/trim signal |
| Multiple users overload GPU | Admission control at service boundary | Load test when user count is known |
| Model version changes silently | Exact identity + deployment approval | Provenance/config report |
| Logs accidentally capture source code | Redaction policy and logging tests | No code or prompts in captured logs |

**Security observation:** a local model is not automatically a secure system. Host exposure, network policy, file access, prompts, logs and model outputs still require independent controls.

---

## 10. Metrics and release gates

### 10.1 Initial metrics

| Metric | Definition | Target status |
|---|---|---|
| TTFT | Time from submit to first displayed text | Baseline first; numeric SLO pending owner-selected hardware |
| Total response latency | Submit to terminal success/error | Baseline first |
| Throughput | Generated tokens per second | Baseline first |
| Cancel latency | Stop click until upstream inference terminates | Verify manually and automate where possible |
| Error rate | Failed / total inference requests | Baseline first |
| Context overflow | Count and cause of over-budget requests | Measure and classify |
| Model quality | Scored coding/task success rate | Benchmark rubric required |
| Tool schema validity | Valid structured calls / attempted calls | Gate threshold to be set before trials |
| Resource usage | RAM/VRAM and model-load time | Target-server benchmark required only before a shared deployment |

Avoid inventing numeric SLOs before the owner selects hardware and expected concurrency. The next milestone should measure them and propose defensible thresholds.

### 10.2 Release gate for first streaming pilot

- [ ] No regression in existing non-streaming chat API.
- [ ] Incremental streaming visible in VS Code.
- [ ] Stop button works and upstream cancellation is demonstrated.
- [ ] Errors and incomplete streams are displayed distinctly.
- [ ] No new external model endpoints or leaked code in logs.
- [ ] Streaming and disconnect tests pass; test evidence attached.
- [ ] Provider contract remains simple and documented.

### 10.3 Conditional release gate for future shared RISE adoption

This subsection applies only if the owner proposes this personal project for RISE adoption; it is not a prerequisite for ordinary personal development. The project’s existing technical safety gates remain mandatory.

- [ ] RISE approves inference engine, model and license.
- [ ] RISE confirms network topology, certificate trust and identity mechanism.
- [ ] Backend authentication and secure transport verified.
- [ ] Resource/capacity and concurrent-user assumptions documented.
- [ ] Endpoint allowlist and network egress policy verified.
- [ ] Observability without prompt logging is operational.
- [ ] Rollback and incident ownership documented.

---

## 11. Risks and trade-offs

| Risk | Likelihood/impact | Mitigation |
|---|---|---|
| Streaming added without correct cancellation | Medium / High | Provider-level and real Ollama abort tests |
| Large local model too slow on target hardware | Unknown / High | Compare measured TTFT/throughput, quantization and hardware |
| Small model unreliable for structured edits/tools | Medium / High | Separate quality evaluation before agent implementation |
| Over-generalized provider abstraction | Medium / Medium | Add only proven, shared methods and optional capability checks |
| Dynamic switching complicates debugging | Medium / Medium | Retain fixed approved model for first pilot |
| Queue waits counted as model timeouts | Medium / Medium | Explicit admission/queue metrics in Sections 04/09 |
| Sensitive code leaves the authorized local environment via misconfiguration | Low under current loopback / Critical after network expansion | Fail-closed endpoint policy, TLS/auth, egress tests |
| Unexpected model upgrade changes output | Medium / High | Pin identity/digest and rerun evaluation suite |
| Unnecessary vLLM gateway/stack | Medium / Medium | Require measured benefit before adoption |

---

## 12. Owner decisions and conditional RISE adoption questions

1. **Approved inference engine:** Ollama, vLLM, or another internal platform?
2. **Hardware:** GPU model/count/VRAM, CPU/RAM, OS and available serving capacity?
3. **Deployment topology:** same host as backend or separate inference host? Remote-SSH/dev containers?
4. **Network boundary:** is internal network access permitted, and are air-gapped environments required?
5. **Models:** exact approved coding models, model licenses and artifact acquisition process?
6. **User scale:** expected concurrent users, acceptable wait times, service uptime objectives?
7. **Security:** approved model-endpoint allowlist, TLS/internal CA, authentication, logging and retention?
8. **Performance targets:** acceptable TTFT and response latency on owner-selected target hardware (RISE hardware only for proposed adoption)?
9. **Lifecycle:** who authorizes new models and who owns inference-engine upgrades/rollbacks?

These are genuine architecture inputs, not blockers to documenting or locally testing streaming and model evaluation.

---

## 13. MS-01 disposition and later authorization

**Current disposition:** bounded MI-P1 streaming/cancellation work in C07/MS-01 is CLOSED — Owner-approved, 2026-11-27, following owner-reported final independent Claude PASS under C07-REV-GUI-01; verification §11 supersedes earlier BLOCKED assessments. G01–G11 remain UNVERIFIED mandatory MS-11/V1 checks. MS-00 closure is preserved. This does not complete all inference work or authorize later milestones.

**Historical MI-P1 proposal (2026-11-16):** the rationale, scope and original completion requirements below are retained, not asserted as newly verified results.

**Why first:** visible responsiveness improves immediately; the event and cancellation contract will be reused by later conversation, edit and agent capabilities.

**In scope:** provider stream, cancellable Ollama request, SSE transport, incremental VS Code display, Stop state, regression tests and actual cancellation verification.

**Out of scope:** conversation history, edits, agent loop, tool calling, new inference engine, runtime model switching, queueing, remote deployment, authentication changes, RAG and fine-tuning.

**Done means:** first tokens appear before full completion, Stop terminates upstream work, partial/error states are accurate, and the current non-streaming endpoint still works.

---

## 14. Final architecture decision record

| Item | Decision | Notes |
|---|---|---|
| Core architecture | **ADOPT** | Keep VS Code Extension → FastAPI → provider → local model |
| Provider boundary | **ADOPT** | Extend current adapter rather than replace application architecture |
| Ollama | **ADOPT for prototype** | Operational validation required |
| Streaming/cancellation | **ADOPT** | First incremental feature |
| Benchmark suite | **ADOPT** | Measure quality and performance |
| Structured output / tool calling | **EVALUATE** | Gate before agent execution |
| vLLM | **WATCH / EVALUATE** | Need server/hardware/concurrency evidence |
| Model selection at runtime | **WATCH** | No requirement yet |
| Fine-tuning or vector retrieval | **AVOID for this section** | No established need |
| External cloud AI | **AVOID** | Conflicts with project constraint |

**Document outcome:** a complete planning baseline for Section 07; it does not approve production deployment, change the repository, or assert tested model performance.
