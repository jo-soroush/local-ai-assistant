# RISE Local AI Coding Assistant — Master Development Plan

**Document ID:** RISE-MASTER-00
**Version:** 1.0 (planning baseline)
**Date:** 2026-11-16
**Status:** Existing owner-adopted baseline retained. Independent Claude review is complete and returned **PASS**, as reported by the owner. Master Plan §18 and the proposed team-development baseline remain **DRAFT / NOT OWNER-ACCEPTED**; team governance is inactive, and all new cards remain **PLANNED / NOT AUTHORIZED**. Documentation work only; no future card is authorized.
**Consolidates:** `01_USER_INTERFACE.md` … `09_OPERATIONS_RELIABILITY.md` (this directory)
**Original planning pass (2026-11-16), prepared by:** Claude Code, read-only analysis. No source file was modified, no dependency installed, no test or application run, no network request made. The only file written is this one.
**Origin and adopted baseline — historical owner decision.** This is an independently developed, personally owned Local AI Coding Assistant, not an official RISE project, product, sponsored initiative or organizationally approved development effort. It is distinct from the separate Personal AI Coding Agent project. The owner has final roadmap authority and adopts this Master Plan as the working development roadmap, subject to the existing card contracts, tests, independent review and safety gates. Adoption is planning authority, not blanket implementation authorization. **CI/MS-CI is mandatory for V1 completion**, although its runner decision and implementation authorization remain separate and it is not started here. No RISE infrastructure or policy has been adopted for personal development. RISE-specific organizational requirements below apply only if future RISE adoption/deployment is proposed, in addition to the project’s unchanged technical gates. Existing RISE-branded titles, paths, package/UI names and identifiers are retained pending a separate owner naming decision.

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27).
**Current planning authority — RISE team transition.** The owner’s “RISE Team Development Plan Integration” request authorizes documentation-only preparation for John, Sahar and Philip. This evolves the same repository; it is not the separate Personal AI Coding Agent project. [Section 18](#18-rise-team-delivery-revision--draft) is the integrated proposed first RISE release/backlog, not a second Master Plan. The original owner-adopted roadmap, historical personal-project statements, source-only observations and milestone IDs are retained below. Where older future scope/order conflicts, §18 explicitly identifies the proposed successor; it does not retroactively alter approved evidence or authorize implementation. Actual organizational/data/infrastructure approval and ownership/IP decisions are not inferred. No code, tests, CI workflow or runtime configuration changes accompany this planning draft.

### How to read the evidence labels

| Label | Meaning |
|---|---|
| **[V]** | Verified by reading the current source in this pass (static reading; the code was not executed). Cited as `path:line`. |
| **[S]** | Stated by a section plan; not independently verified here. |
| **[P]** | Proposal or design decision made by this master plan. Not implemented. |
| **[A]** | Assumption. Needs owner confirmation; RISE confirmation only for proposed organizational adoption. |
| **[U]** | Unverified. Needs a measurement or a manual check. |

**Historical evidence boundary of the nine plans.** Their initial 2026-11-16 tables came from a source-only review with no runtime tests. This master plan re-checked those claims against source (Section 4) and found six incorrect/incomplete claims (Section 8.3). Original static estimates remain historical; the executed MS-00 evidence is recorded separately in `docs/VERIFICATION.md`. Current status notes record MS-00 closure and the owner’s 2026-11-27 MS-01 closure under C07-REV-GUI-01 (verification §11); historical source-only labels and test results are not upgraded. Verification §6 preserves the earlier criteria conflicts; G01–G11 remain UNVERIFIED mandatory MS-11/V1 checks.

**Not audited in the original planning pass:** `README.md`, `docs/VERIFICATION.md`, `RISE_ASSISTANT_LEARNING_GUIDE.md`, and the bodies of the test files.

---

## 1. Executive Summary

**Historical source-only summary (2026-11-16).** A working, single-user prototype observed listening on loopback (backend binding is not enforced by application code) (cards C01–C06 of `RISE_LOCAL_AI_ASSISTANT_6_CARDS.md`). A VS Code chat view sends one question, plus optional editor text and one attached file, to a stateless FastAPI backend. The backend asks a local Ollama model and returns one complete reply. The read-side file controls are strong **[V]**. Everything else the nine plans propose (streaming, cancellation, history, edits, diff, approval, model-callable tools, agent, authentication, TLS, multi-user, CI, logging) is **absent** from the source **[V]** (no `WorkspaceEdit`, `vscode.diff`, `child_process`, `SecretStorage` or file-write call exists in `vscode-extension/src`; no tool or subprocess code exists in `backend/app`).

**What the nine plans agree on.** Keep the architecture (extension → FastAPI → local model). The extension is the only component that touches workspace files. The backend stays stateless. Streaming and cancellation come first. Writes need a native diff and explicit, hash-bound approval. Agent features wait for a measured model evaluation. Authentication and TLS are hard gates before any non-loopback exposure.

**What this master plan changes.**

| Finding | Count |
|---|---|
| Unified capabilities (single primary owner each) | **62** |
| Duplicate clusters consolidated (work packages that described the same deliverable) | **20 clusters, 33 redundant work packages** (of 78 proposed) |
| Contradictions between documents | **12** |
| Other issues: missing dependencies / ordering problems / unnecessary complexity / security conflicts / plan-vs-code discrepancies | 14 / 8 / 10 / 8 / 6 |
| Milestones | **25**: V1 = 12 (MS-00…MS-11) + 1 parallel CI track; V2 = 5 (MS-12…MS-16); Enterprise = 7 (MS-E0…MS-E6) |
| Owner decisions; conditional organizational questions | 9 historical requirements and 23 decision entries; adopted portions, open particulars and affected stages are distinguished in §15 |

**Code facts the plans missed or got wrong (all [V]):**

1. The backend's "loopback only" bind is a default and a README convention, **not enforced in code**: `DEFAULT_HOST` is used only in `__main__` (`backend/app/main.py:17,148-151`), and the documented launch is `uvicorn … --host 127.0.0.1` (`README.md:92-94`). Only the Ollama URL (`config.py:35`) and the extension URL (`client.ts:48`) are enforced.
2. **Editor context is sent by default.** The checkbox is `checked` (`webview.ts:28`) and is re-read on every send (`extension.ts:188-196`). The plans call it "opt-in".
3. **Buffer versus disk mismatch.** Editor context uses the in-memory buffer (`context.ts:132-140`), attachments read from disk (`workspace.ts:189-205`), and the error text says "saved workspace file" (`context.ts:97`). An edit feature needs one decided answer.
4. **Request limits are sized for one turn.** `MAX_MESSAGE_CHARS = 4000` (`schemas.py:6`), `tool_results` max 1 (`schemas.py:96`), and a 256 KiB body cap justified for "message plus 16k plus 16k" (`main.py:19-21`). A 2048-token assistant reply (`config.py:9`) can plausibly exceed 4000 characters **[A]**, so reusing the current message validator for history would reject valid assistant turns. No plan reconciles these limits.
5. **The transcript lives only in the webview DOM** (`webview.ts:72-77`). The host does not hold it, and a re-resolved view starts blank (`extension.ts:235-267`).
6. **No plan covers edits to "execution-adjacent" files** (`.vscode/tasks.json`, `package.json` scripts, CI workflows, git hooks). An approved diff to such a file is a delayed code-execution path.
7. No Host-header check, authentication, CORS policy or log-leak test exists (`main.py`, `backend/tests`).

**Release strategy.** V1 is a useful local assistant: chat, secure context, streaming, history, structured edits, native diff, approved apply. V2 is a controlled agent, built only if a measured evaluation says go. Enterprise deployment is a separate track whose security items are gates, not polish.

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27).

---

## 2. Project Goals and Non-Goals

### Goals

| ID | Goal |
|---|---|
| G1 | A secure, fully on-premises AI coding assistant inside VS Code, with Codex-like usefulness (chat, context, edits with review). |
| G2 | Extend the existing system incrementally. No rebuild, no replacement project. |
| G3 | Every claim backed by evidence: executed tests, recorded measurements, cited code. |
| G4 | A backend that can later run on an owner-authorized local/on-premises server, only after authentication, TLS and policy gates pass. RISE hosting is conditional on separately proposed adoption. |
| G5 | Small, independently testable, independently reviewable milestones (one card each). |

### Non-goals (all releases unless a later decision reverses them)

- Cloud inference or any external AI service. Telemetry that carries code.
- Model-controlled shell or terminal execution. Server-side access to developer file paths. Auto-apply of edits.
- RAG, embeddings, vector database, fine-tuning, a new agent framework (LangChain-style), message broker, Kubernetes, a database for conversations.
- Multi-file or new-file edits in V1. Persisted or shared conversations. Dynamic model switching.
- Claiming production readiness, RISE approval, or legal compliance.

---

## 3. Confirmed Architecture and Constraints

### 3.1 Confirmed requirements

| ID | Requirement | Source |
|---|---|---|
| C-01 | AI inference stays on RISE-controlled infrastructure. No cloud AI. | Owner architecture brief (2026-11-16); `AGENTS.md`; cards doc §1 |
| C-02 | Source code and confidential data are never sent to external AI services. | Owner brief; `AGENTS.md` |
| C-03 | The VS Code extension and the backend stay independent (HTTP only). The backend must be deployable on a separate internal server. | Owner brief |
| C-04 | Developers' workspace files stay on their own computers unless explicitly shared. | Owner brief |
| C-05 | The model gets no unrestricted filesystem or shell access. | Owner brief; `AGENTS.md` |
| C-06 | Any file modification needs explicit user approval. | Owner brief; `AGENTS.md` |
| C-07 | Extend the existing Python/FastAPI and TypeScript stack. Keep it simple, maintainable, testable. | Owner brief; `AGENTS.md` |
| C-08 | Workflow: **Codex implements and tests; Claude Code independently reviews code, security, and architecture read-only; the owner gives final approval and makes milestone decisions for each card; stop after each card.** Each MS-xx milestone requires separate, explicit project-owner authorization before implementation. Approval of a C01–C06 card does not authorize an MS-xx milestone, and vice versa. | `AGENTS.md`; `CLAUDE.md` |
| C-09 | The prototype constraints in the cards doc (loopback only, no authentication platform, no streaming/queues) stay in force until the owner approves the Enterprise track. | Cards doc §1, §5 |

**C-08 governance applicability:** The original C-08 row remains verbatim historical/current baseline authority. The team governance revision in §18 is proposed and becomes effective only after explicit owner acceptance of §18, followed by separate card authorizations; it does not retroactively change completed-card governance.

**C-01 historical wording and current applicability:** The C-01 row and its 2026-11-16 provenance are retained verbatim. The owner’s subsequent personal-ownership clarification establishes owner-authorized local/on-premises inference for personal development; RISE-controlled infrastructure is a conditional future adoption requirement. The no-cloud-AI constraint is unchanged. This applicability note does not rewrite the original historical requirement.

**Recorded bounded C-09 authorization:** The [C07 contract](../tasks/C07_TASK_CONTRACT.md) records the owner’s exception only for V1 streaming/cancellation. The original C-09 requirement above is preserved; other constraints and the Enterprise gates remain unchanged.

Current tracking at inspected HEAD `7a6c0aa6c280f279dfeb192b247992f3c1761e02`: `CLAUDE.md`, `AGENTS.md`, `RISE_LOCAL_AI_ASSISTANT_6_CARDS.md` and `harness/` are tracked, as they were at the earlier `15a4509` inspection. Ignore patterns do not override tracked status. The owner-authorized FA-13 configuration correction removes the obsolete governance ignore patterns and retains ignores for generated/private/local files; no files are staged. The separate `RISE_V1_DEVELOPMENT_CARDS_DRAFT.md` remains untracked and is protected by private recovery copies; no tracking change is made here.

### 3.2 Architecture rules adopted by this plan [P]

| ID | Rule |
|---|---|
| A-01 | Keep **VS Code Extension → FastAPI → provider → local model**. No new service. |
| A-02 | The extension is the only reader and writer of workspace files. The backend receives content, never paths to open. |
| A-03 | The backend stays stateless. Conversation state lives in the extension, in memory. |
| A-04 | **One** streaming event contract, **one** provider protocol, **one** token-budget policy, **one** copy of the file-safety policy. |
| A-05 | API changes are additive. `/v1/chat` keeps working. New behavior gets a new route or an optional field. |
| A-06 | Model output is untrusted data. No path, command or tool name from the model is ever used without extension-side validation. |
| A-07 | Defaults fail closed: loopback, no writes, no tools. Anything broader needs an explicit, tested, owner-approved switch. |
| A-08 | No new framework, database, queue or dependency without a measured need recorded in a decision. |

### 3.3 Target architecture (V1, after MS-11) [P]

```mermaid
flowchart LR
  subgraph Dev["Developer machine, extension host"]
    WV["Webview: render only"] <--> EH["Extension host"]
    EH --> TS["In-memory transcript store"]
    EH --> CTX["Context and read policy, existing"]
    EH --> SC["SSE client with AbortController"]
    EH --> PV["Edit validator, native diff, native approval"]
    CTX --> FS[("Workspace files")]
    PV -->|"only after user approval, hash checked"| ED["Editor buffer via WorkspaceEdit"]
  end
  subgraph BE["Backend, loopback in V1"]
    MW["Middleware: request id, size cap, Host check, admission cap, safe logs"] --> RT["/v1/chat, /v1/chat/stream, edit route, /health, /v1/ready"]
    RT --> PB["prompt.py: multi-turn"] --> LP["LLMProvider: generate, stream, count, ready"]
  end
  SC -->|"HTTP loopback"| MW
  LP --> OL["Ollama, loopback"]
```

---

## 4. Historical Implementation Baseline (2026-11-16)

Everything in this table was read in this pass **[V]** unless marked otherwise. Audited source baseline: commit `97a3bf6` (`97a3bf6e773509375cfb5f07f9a23128fd0d30fb`). Line numbers refer to that source baseline. The MS-00 reference audit/corrections are complete (`docs/VERIFICATION.md` §5.9); final Claude PASS and owner closure approval are recorded in §5.10. Re-verify affected references when later source changes.

### 4.1 Current architecture

```mermaid
flowchart LR
  subgraph Dev["Developer machine"]
    WV["webview.ts"] <-->|postMessage| EH["extension.ts"]
    EH --> CX["context.ts: editor buffer"]
    EH --> WK["workspace.ts: search and read, user initiated"]
    EH --> CL["client.ts: fetch, loopback, redirect refused"]
  end
  subgraph BE["FastAPI, 127.0.0.1:8765 by convention"]
    MW["RequestContextMiddleware: id, 256 KiB cap"] --> R["GET /health, GET /v1/model-info, POST /v1/chat"]
    R --> SC["schemas.py"] --> PR["prompt.py"] --> OA["llm/ollama.py"]
  end
  CL -->|"HTTP JSON, no auth, no TLS"| MW
  OA -->|"HTTP, loopback enforced"| OL["Ollama + qwen2.5-coder:7b"]
```

### 4.2 Verified facts

| Area | Fact | Evidence | Status |
|---|---|---|---|
| Routes | `GET /health` (static `{"status":"ok"}`, touches nothing), `GET /v1/model-info`, `POST /v1/chat`. Whole-response JSON. | `main.py:128-145` | Implemented |
| Request schema | `message` ≤ 4000 chars; one optional `context` (text ≤ 16,000); `tool_results` ≤ 1 (`read_file` only); unknown fields rejected. | `schemas.py:6-8,33,66,70,92-96` | Implemented |
| Body cap | 256 KiB on bytes actually received, sized for one turn. | `main.py:19-21,55-99` | Implemented |
| Request ID | Server-generated per request. Clients cannot supply one. Returned in header, body and errors. | `main.py:69-70,42-48,145` | Implemented |
| Errors | Typed envelope `{error:{code,message}, request_id}`. LLM errors map to 422/502/503/504. | `main.py:102-125`; `llm/base.py:29-62` | Implemented |
| Prompt | System + one user message. Code placed in fenced "data" blocks under a system note. | `prompt.py:6-10,24-40` | Implemented |
| Provider protocol | `generate()` and `model_info()` only. Roles: system, user, assistant. No `stream`, cancel, tool role, token count or readiness. | `llm/base.py:7,19-26` | Partial |
| Provider selection | One cached provider. Model change needs a restart. | `llm/factory.py:9-18` | Implemented |
| Ollama adapter | `stream:false`. New `httpx` client per request. One 120 s timeout around the whole exchange. Per provider instance: `/api/show` window result cached after any non-404 response (configured-window fallback when metadata is unavailable); overflow probe cached only after verified rejection. Per chat: a `num_predict=1` token-count call, then the real call. | `ollama.py:51-63,77,97-177`; `config.py:7` | Implemented |
| Overflow safety | `truncate:false`, `shift:false`, verified rejection probe, exact server-side token count. | `ollama.py:73-81,122-155` | Implemented (static) |
| Loopback guards | Ollama URL: enforced. Extension URL: enforced. **Backend bind: observed on loopback; default only, not enforced by application code.** | `config.py:10,26-39`; `client.ts:5,37-57`; `main.py:17,148-151`; `README.md:92-94` | Mixed |
| Auth / TLS / CORS / Host check | None. | `main.py` (no such middleware) | Missing |
| Logging | One log call (LLM errors, code and request id only). No log-leak test. | `main.py:119`; `backend/tests` (no `caplog`/`logging`) | Partial |
| Concurrency | No cap, no queue. | `main.py:140-145`; `ollama.py:55` | Missing |
| HTTP client | `fetch`, `redirect:"error"`, timeout-only abort, whole body read before parsing. Request ID appended to structured backend errors when supplied, not every locally generated client error. | `client.ts:59-129,83,70,95,118` | Implemented |
| Chat UI | Send has no in-flight guard. Reply appended whole as `textContent`. | `webview.ts:78-91,75` | Implemented |
| Transcript | Exists only in the webview DOM, not in the host. | `webview.ts:72-77`; `extension.ts:235-267` | Partial |
| Editor context | Editor context **enabled by default** (checkbox checked). Context re-read on every send. Text comes from the **buffer**. | `webview.ts:28`; `extension.ts:188-196`; `context.ts:132-140` | Implemented |
| Attachments | One file, read from **disk**, re-read at send. | `workspace.ts:189-205,304-313`; `extension.ts:201-215` | Implemented |
| "What was sent" note | A note is already posted on each send. | `extension.ts:195,211-214`; `webview.ts:93` | Partial |
| Read controls | Relative paths only, realpath containment, secret-name and private-key refusal, `.git`/`.aws` blocked, binary/UTF-8/size checks, `O_NOFOLLOW`, device+inode checks, special files refused. | `workspace.ts:51-250`; `context.ts:44-61` | Implemented (static) |
| Search | File names only. 500 candidates, 50 results. | `extension.ts:69`; `workspace.ts:10,257-287` | Implemented |
| Portability | `O_NOFOLLOW` / `O_NONBLOCK` fall back to `0` where undefined (likely Windows **[A]**). | `workspace.ts:110` | Unverified |
| Webview security | Nonce CSP, `default-src 'none'`, no external assets, `localResourceRoots: []`. Webview message handler accepts three types and ignores others. | `webview.ts:6`; `extension.ts:172-182,247` | Implemented |
| Hidden view | Outbox with coalescing. `retainContextWhenHidden`. | `view.ts:38-115`; `extension.ts:284` | Implemented |
| Absent | Streaming, cancellation, history, edit, diff, apply, model-callable tools, agent, auth, TLS, secrets storage, queue, CI. User-initiated extension search/read tools already exist. | grep: no `WorkspaceEdit`, `vscode.diff`, `child_process`, `SecretStorage`, `fs.write*` in non-test extension sources | Missing |
| Tests | **122 Python tests passed; 121 TypeScript tests passed**, canonical commands executed for MS-00 on 2026-11-16. No CI (`.github` absent). Remote is `github.com`. | `docs/VERIFICATION.md` §5.1; local Git inspection | Automated suites verified; MS-00 COMPLETE (Claude PASS, owner approved) |
| Disconnect | Client disconnect does not automatically stop current Ollama generation. D01 retained an upstream connection after disconnect; D02 completed 256 output tokens 12.31 s later in an isolated reproduction. Not a general GPU cancellation latency measurement. | `docs/VERIFICATION.md` §5.3 | Observed limitation |

---

## 5. Nine Architectural Sections

| # | Section | Plan | Owns (primary) | Subareas / work packages | The plan's own "next action" |
|---|---|---|---|---|---|
| 01 | User Interface | `01_USER_INTERFACE.md` | Chat UI, webview security, accessibility, status and settings display, agent activity UI | 7 / 7 | UI-P0 then UI-P1 |
| 02 | Workspace & Context | `02_WORKSPACE_CONTEXT.md` | Secure reads, editor context, search, context manifest, secret detection | 8 / 7 | WC-P0 baseline |
| 03 | Conversation & Memory | `03_CONVERSATION_MEMORY.md` | Host transcript, multi-turn schema, history trimming, history transparency | 8 / 8 | CM-P0 contract (after the streaming plan) |
| 04 | API & Communication | `04_API_COMMUNICATION.md` | API contract, SSE, cancellation, request lifecycle, timeouts, health, transport policy, admission | 8 / 8 | AC-P0 → P1 → P2 |
| 05 | Agent Orchestration | `05_AGENT_ORCHESTRATION.md` | Agent lifecycle, bounded loop, planning | 9 / 9 | AO-P1 evaluation (after streaming) |
| 06 | Tools & Code Editing | `06_TOOLS_CODE_EDITING.md` | Edit proposal, patch validation, diff, approval and apply, tool registry | 9 / 9 | Sign off edit contract (TE-P0) |
| 07 | Model & Inference | `07_MODEL_INFERENCE.md` | Provider abstraction, Ollama adapter, token interface, model config, evaluation harness, benchmarks | 9 / 10 | MI-P1 streaming |
| 08 | Security & Governance | `08_SECURITY_GOVERNANCE.md` | Threat model, auth, credentials, privacy policy, audit, governance, security test suite | 10 / 10 | SG-P0 |
| 09 | Operations & Reliability | `09_OPERATIONS_RELIABILITY.md` | Test baseline, CI, structured logging, deployment playbook, release management, runbooks | 10 / 10 | OR-P0 baseline |

**Totals:** 78 subareas, 78 work packages. Nine different "immediate next" recommendations (see CONF-11).

**Shared by all nine** (and kept): the extension owns workspace access; the backend is stateless; model output is untrusted; no shell, no auto-apply, no cloud; evidence discipline ("never report an unrun test as passed"); and the "sections are responsibilities, not services" rule.

**Editorial defects, not counted as contradictions:** `05` uses "5.1" for both *Agent Lifecycle* and *Task identity*. `06` places its "6.x" subsections under heading 4. `01` mixes "stopped", "cancelled" and "canceled". This plan uses unique IDs (CAP-nn, MS-nn). The user-visible label is **Stopped**; the internal state is `cancelled`.

---

## 6. Unified Capability Inventory

**Method.** Every one of the 78 subareas was mapped to one or more capabilities (Appendix A). Where two or more sections described the same deliverable, one section was made the **primary owner** and the others became *related* sections. A capability has one primary responsible section, but its implementation, extension and verification facets may span the explicitly named milestones (Section 12). Do not equate a source baseline status with completed acceptance evidence. Status uses the labels in Section 4.2. Priority: P0 (needed for V1 or a hard gate), P1, P2, P3 (watch). "Release": V1, V1.x (optional after V1), V2, ENT (Enterprise), Deferred, Not planned.

### 6.1 Historical source-only inventory (2026-11-16)

**Applicable mapping correction (B-8; owner-approved C07-REV-GUI-01):** Historical source observations below remain historical; the delivery/verification milestone cells distinguish current applicable facets. The original CAP-12 mapping was `MS-01 (basics), MS-11`; it is preserved here as historical provenance and superseded for all outstanding accessibility verification by **MS-11/G10 only**. G01–G11 no longer constitute outstanding MS-01 manual closure requirements. Their full scope remains mandatory at MS-11, not passed or waived.

| ID | Capability | Owner | Related | Historical baseline status | Pri | Release | Depends on | Applicable delivery/verification milestone(s) |
|---|---|---|---|---|---|---|---|---|
| CAP-01 | Versioned chat API and `/v1/chat` compatibility | 04 | 03, 06, 09 | Implemented (static) | P0 | V1 | none | preserved throughout |
| CAP-02 | SSE streaming (provider `stream`, route, client parser) | 04 | 01, 07 | Missing | P0 | V1 | CAP-01, CAP-39, CAP-05 | MS-01 implementation/automated transport; MS-11 G01/G02/G08 manual GUI |
| CAP-03 | User cancellation with verified upstream abort | 04 | 01, 07, 09 | Missing | P0 | V1 | CAP-02, CAP-04 | MS-01 cancellation implementation and scoped upstream observation; MS-11 G03/G06 GUI |
| CAP-04 | Request lifecycle state machine and in-flight guard (host) | 04 | 01, 03, 05 | Missing | P0 | V1 | none | MS-01 lifecycle implementation/automated checks; MS-11 G03–G07/G09 GUI |
| CAP-05 | Connection policy and timeouts (connect, idle, total; URL policy) | 04 | 07, 08 | Partial | P0 | V1 | none | MS-01 transport/timeouts; MS-11 G06/G11 manual observations |
| CAP-06 | Typed errors, request IDs, safe error text (incl. busy, idle timeout) | 04 | 01, 07, 09 | Implemented (static) | P0 | V1 | none | MS-01 protocol errors; MS-02 diagnostics/readiness/busy; MS-11 G06/G07 GUI |
| CAP-07 | Liveness and readiness | 04 | 07, 09, 01 | Partial (liveness only, static) | P1 | V1 | CAP-39 | MS-02 |
| CAP-08 | Admission control (active-request cap, busy response) | 04 | 09, 07 | Missing | P1 | V1 | CAP-06, CAP-57 | MS-02 |
| CAP-09 | Bounded fair queue | 04 | 09, 08 | Missing | P3 | ENT (evaluate) | CAP-08, CAP-48, CAP-46 | MS-E3 |
| CAP-10 | Chat UI: composer, incremental render, Stop, status labels | 01 | 03, 04 | Partial | P0 | V1 | CAP-02, CAP-03, CAP-04 | MS-01 Streaming/Stop UI; MS-04 history UI; MS-11 G01–G09 manual GUI |
| CAP-11 | Webview security: CSP, safe text, host-side message validation | 01 | 08 | Implemented (static) | P0 | V1 | none | preserved; extended per milestone |
| CAP-12 | Accessibility, themes, narrow layout | 01 | none | Unverified | P1 | V1 | CAP-10 | MS-11 G10 — all outstanding accessibility verification; no remaining MS-01 manual closure requirement |
| CAP-13 | Model and connection status, settings display | 01 | 04, 07, 08 | Partial | P1 | V1 | CAP-07 | MS-02 |
| CAP-14 | Agent activity and permission UI | 01 | 05, 06, 08 | Missing | P2 | V2 | CAP-35, CAP-37 | MS-15 |
| CAP-15 | Secure workspace file read | 02 | 06, 08 | Implemented (static) | P0 | V1 (preserve) | none | regression in MS-03 |
| CAP-16 | Editor context and dirty-buffer policy | 02 | 06, 08, 01 | Partial | P0 | V1 | D-06, D-07 | MS-03 |
| CAP-17 | File-name search and multi-root discovery | 02 | 01, 06 | Partial | P1 | V1 | CAP-15 | MS-03 (tests) |
| CAP-18 | Bounded content search | 02 | 06, 05 | Missing | P2 | V1.x | CAP-15, CAP-17 | backlog B-1 |
| CAP-19 | Context manifest (host-internal) and pre-send summary | 02 | 01, 03 | Partial | P1 | V1 | CAP-16, CAP-15 | MS-03 |
| CAP-20 | Context ranking and suggestions | 02 | 01 | Missing | P3 | Deferred (watch) | CAP-18 | none |
| CAP-21 | Content-based secret detection | 02 | 08, 06 | Partial (names + private-key marker) | P1 | decision in V1; ENT gate | D-12 | MS-03 (decision) |
| CAP-22 | Request-size and character budget table (client and API) | 02 | 03, 04, 07 | Partial | P1 | V1 | CAP-41 | MS-03 |
| CAP-23 | Session and host-owned transcript (New Chat, stale-event suppression) | 03 | 01, 04, 05 | Missing | P0 | V1 | CAP-04 | MS-04 |
| CAP-24 | Multi-turn request schema and prompt build | 03 | 04, 07 | Missing | P0 | V1 | CAP-23, CAP-01 | MS-05 |
| CAP-25 | History token budget and deterministic trimming | 03 | 02, 07 | Missing | P0 | V1 | CAP-24, CAP-41 | MS-05 |
| CAP-26 | History transparency (included, omitted, stopped) | 03 | 01 | Missing | P1 | V1 | CAP-23, CAP-25 | MS-04, MS-05 |
| CAP-27 | Opt-in conversation persistence | 03 | 08 | Missing | P3 | Deferred (evaluate) | D-14 | none |
| CAP-28 | Semantic or long-term memory | 03 | none | Missing | n/a | Not planned (avoid) | none | none |
| CAP-29 | Edit-proposal contract and prompt | 06 | 04, 07 | Missing | P0 | V1 | CAP-45, CAP-16 | MS-07 |
| CAP-30 | Patch validation and in-memory candidate computation | 06 | 02 | Missing | P0 | V1 | CAP-29 | MS-07 |
| CAP-31 | Native diff preview | 06 | 01 | Missing | P0 | V1 | CAP-30 | MS-08 |
| CAP-32 | Approval and guarded apply | 06 | 01, 08, 05 | Missing | P0 | V1 | CAP-31, CAP-33, CAP-54 | MS-10 |
| CAP-33 | Write-target policy (write-side path and file rules) | 06 | 02, 08 | Missing | P0 | V1 | CAP-15, D-08 | MS-09 (spec), MS-10 |
| CAP-34 | Post-apply verification, undo, recovery | 06 | 01 | Missing | P1 | V1 | CAP-32 | MS-10 |
| CAP-35 | Tool registry, schemas and read-only routing | 06 | 05, 02, 08 | Missing | P2 | V2 (gated) | CAP-45 go, CAP-15 | MS-13 |
| CAP-36 | Agent lifecycle and state | 05 | 01, 03, 04 | Missing | P2 | V2 (gated) | CAP-35 | MS-14 |
| CAP-37 | Bounded agent loop, limits, recovery | 05 | 04, 09 | Missing | P2 | V2 (gated) | CAP-36, CAP-03 | MS-14 |
| CAP-38 | Task planning | 05 | 01 | Missing | P3 | Deferred (watch) | CAP-37 | none |
| CAP-39 | Provider abstraction (generate, stream, count tokens, ready) | 07 | 04 | Partial | P0 | V1 | none | MS-01 stream interface; MS-02 readiness interface; MS-05 token/history interface |
| CAP-40 | Ollama adapter and context-overflow safety | 07 | 03 | Implemented (static) | P0 | V1 (preserve) | none | preserved |
| CAP-41 | Provider token counting and window interface | 07 | 02, 03, 04 | Partial | P0 | V1 | CAP-40 | MS-05 |
| CAP-42 | Model configuration, allowlist, identity pinning | 07 | 08 | Partial (env config) | P1 | ENT gate | D-01 | MS-E1 |
| CAP-43 | Runtime model switching and model list | 07 | 01 | Missing | P3 | Deferred (watch) | CAP-42, D-20 | none |
| CAP-44 | Alternative inference engine adapter (vLLM etc.) | 07 | 09 | Missing | P3 | Deferred (evaluate) | D-01, CAP-39, CAP-46 | none |
| CAP-45 | Model evaluation harness (chat, edit, tool suites) | 07 | 05, 06, 09 | Missing | P0 | V1 (edit suite), V2 (tool suite) | CAP-40 | MS-06, MS-12 |
| CAP-46 | Performance and capacity benchmarking | 07 | 09 | Missing | P1 | V1 baseline; ENT capacity | CAP-45 | MS-06 representative performance; MS-E3 capacity; MS-11 G11 transferred GUI TTFT comparison |
| CAP-47 | Threat model and security baseline | 08 | all | Missing | P0 | V1 (write path); ENT (full) | none | MS-09, MS-E0 |
| CAP-48 | Authentication and authorization | 08 | 04, 09 | Missing | P0 gate | ENT | D-03, CAP-49 | MS-E1 |
| CAP-49 | Secure transport and non-loopback gate (TLS, host allowlist, redirects, config) | 04 | 08, 07, 09 | Missing | P0 gate | ENT | D-04 | MS-E1 |
| CAP-50 | Credential storage (SecretStorage) and secrets hygiene | 08 | 01, 04 | Missing | P0 gate | ENT | CAP-48 | MS-E1 |
| CAP-51 | Privacy, retention and logging policy | 08 | 03, 02, 04, 09 | Missing (policy) | P0 | V1 (defaults); ENT | D-13 | MS-02 (defaults), MS-E0 |
| CAP-52 | Audit trail (metadata only) | 08 | 04, 06, 09 | Missing | P1 | ENT | CAP-48, CAP-51 | MS-E4 |
| CAP-53 | Governance: model inventory, licences, approvals, exceptions | 08 | 07, 09 | Missing | P1 | ENT | D-01, D-19 | MS-E0, MS-E5 |
| CAP-54 | Security regression and adversarial test suite | 08 | 02, 05, 06 | Partial (read-path tests exist, static) | P0 | V1 (read, write); V2 (agent); ENT | CAP-47 | MS-03, MS-09, MS-16, MS-E6 |
| CAP-55 | Test baseline and QA practice | 09 | all | MS-00 baseline COMPLETE; ongoing regression practice retained | P0 | V1 | none | MS-00 |
| CAP-56 | CI pipeline | 09 | 04 | Missing | P0 | V1 (parallel) | D-18 | MS-CI implementation/audit evidence, mandatory for V1; MS-11 completion dependency |
| CAP-57 | Structured, content-free logging and latency metrics | 09 | 04, 08 | Missing | P0 | V1 | CAP-51 defaults | MS-02 |
| CAP-58 | Deployment and environment playbook, rollback | 09 | 08 | Missing | P0 gate | ENT | CAP-49, CAP-48 | MS-E2 |
| CAP-59 | Release and compatibility management | 09 | 04 | Missing | P1 | V1 (matrix); ENT | CAP-01 | MS-11, MS-E5 |
| CAP-60 | Runbooks and maintenance docs | 09 | all | Partial (`ARCHITECTURE.md`, `LIMITATIONS.md`) | P1 | V1, ENT | none | MS-11, MS-E5 |
| CAP-61 | Failure-handling and recovery verification | 09 | 04, 07 | Missing | P1 | V1 | CAP-02, CAP-03 | MS-01 automated/compiled-client faults; MS-02 expanded diagnostics/faults; MS-11 G03–G09 manual lifecycle/fault matrix |
| CAP-62 | Monitoring infrastructure (metrics stack, alerts, GPU) | 09 | 07 | Missing | P3 | Deferred (watch) | CAP-57 | none |

**Counts by owner:** 01 = 5, 02 = 8, 03 = 6, 04 = 10, 05 = 3, 06 = 7, 07 = 8, 08 = 7, 09 = 8. Total 62.

### 6.2 Acceptance criteria and security requirements per capability

| ID | Acceptance criteria (summary) | Security requirement |
|---|---|---|
| CAP-01 | Legacy payload and response unchanged; contract documented. | Typed errors leak no code or credentials. |
| CAP-02 | Text visible before completion; exactly one terminal event; split-chunk and Unicode safe. | Stream text rendered as text only; in-band error after first byte. |
| CAP-03 | Stop gives a visible Stopped state; upstream generation observed to end (or recorded as a limitation); repeated Stop harmless. | Cancel never leaves a half-applied state; no data in logs. |
| CAP-04 | One active request per view; every exit path clears busy; stale events ignored. | Late replies cannot reach a newer session. |
| CAP-05 | Connect, idle and total limits are separate and tested. | Redirects refused; no proxy routing; no credentials in URLs. |
| CAP-06 | Each failure class gives a distinct message; request ID in diagnostics only. | Error text never echoes prompt or code. |
| CAP-07 | Backend up with Ollama down reports "live, not ready"; missing model reported separately. | No internal addresses or secrets in the response. |
| CAP-08 | Active work stays bounded; excess is rejected with a busy code; slots freed on every exit path. | Cap values validated; no unbounded memory. |
| CAP-09 | Only built if measured need and owner-approved policy; cancellation frees the slot. | Queue holds no source text beyond the request; per-user isolation. |
| CAP-10 | Incremental text, Stop only while active, Send disabled while busy, Stopped/Failed partials labelled. | `textContent` only; CSP unchanged. |
| CAP-11 | Unknown or malformed webview messages ignored; no external assets. | Webview message is never authorization; approval not taken from webview (see GAP-08). |
| CAP-12 | Keyboard operation, visible focus, themes, narrow width checked manually. | No modal browser APIs for core flows. |
| CAP-13 | Ready, unavailable, model missing and busy states shown. | No tokens or internal URLs in the webview. |
| CAP-14 | Every step visible with real counters; Stop works; separate approval for writes. | Approval is never inferred from chat text. |
| CAP-15 | All existing negative cases still refused (traversal, symlink, special, secret names, private key, binary, oversize, race seams). | Single policy path, reused for any new read or write. |
| CAP-16 | Source (buffer or disk) is stated and consistent per D-07; summary matches payload. | No broader scope than shown to the user. |
| CAP-17 | Two roots with the same file name stay distinct; results stay inside roots. | No content sent during name search. |
| CAP-18 | Matches carry path and line; capped files, bytes, time; results never auto-attached. | Same denylist as reads; no scanning of protected files. |
| CAP-19 | UI summary derived from the serialized payload and contract-tested. | No file content in the summary. |
| CAP-20 | Only on demonstrated need; suggestions never auto-included. | No silent widening. |
| CAP-21 | Policy decided and documented; known false-positive and false-negative behaviour stated. | Never claimed to catch all secrets. |
| CAP-22 | One written limits table; every request class stays inside body and window limits. | Caps enforced server-side, not only in the UI. |
| CAP-23 | Transcript survives view re-resolve; New Chat clears; late events ignored. | Memory only; nothing written to disk by default. |
| CAP-24 | Empty history behaves exactly as today; `system` role rejected; sizes enforced. | History treated as untrusted data. |
| CAP-25 | System prompt and current message never dropped; oldest complete turns dropped first, deterministically; user told. | No silent clipping of selected code. |
| CAP-26 | User can tell what history was sent or omitted. | No hidden content shown in the UI. |
| CAP-27 | Off by default; opt-in, deletable. | Retention and disk protection under owner-approved policy; RISE rules are additional only for proposed adoption. |
| CAP-28 | Not built. | Not applicable. |
| CAP-29 | Schema versioned; model never supplies a path; malformed output gives a typed error and plain-text fallback. | Proposal text is untrusted. |
| CAP-30 | Every `original` matches exactly once; overlaps, empties, oversize refused; candidate equals base with edits applied. | Fail closed; never overwrite the whole file on a mismatch. |
| CAP-31 | The diff shows the whole change from a snapshot; Reject or close writes nothing. | Virtual read-only documents; nothing truncated. |
| CAP-32 | No write without explicit native approval; approval bound to target, base hash, document version, candidate hash, proposal ID; stale means refuse. | Default deny; no `auto_apply`; no shell; no server-issued approval token in V1. |
| CAP-33 | Policy matrix of allowed and denied targets, tested. | Includes execution-adjacent files (GAP-07). |
| CAP-34 | Post-apply text equals candidate; Undo restores the base; failures reported truthfully. | No silent rollback that overwrites user work. |
| CAP-35 | Unknown tools and extra arguments rejected; per-turn budgets. | Reuses CAP-15; model never obtains a general capability. |
| CAP-36 | State machine tests including late and duplicate events. | Task ID is not authorization. |
| CAP-37 | Finite termination in every failure mode; step and invalid-call limits. | No retry of mutating actions. |
| CAP-38 | Not built unless evidence demands it. | Plans are suggestions, not actions. |
| CAP-39 | Fake provider can replace Ollama in tests; only methods a milestone needs are added. | Provider never opens client paths. |
| CAP-40 | Existing provider tests unchanged and passing. | No silent truncation; proxies ignored. |
| CAP-41 | Count method and overhead documented; boundary tests. | Exact count preferred; estimates labelled as such. |
| CAP-42 | Wrong or missing model fails clearly; no silent switch or external fallback. | Endpoint and model allowlist fails closed. |
| CAP-43 | Not built. | n/a |
| CAP-44 | Only after a measured benefit. | Same endpoint policy as Ollama. |
| CAP-45 | Reproducible runs with model digest, settings, hardware, raw counts and variance. | Synthetic fixtures only; no real code or secrets. |
| CAP-46 | Cold and warm TTFT, throughput, cancel latency, pre-check overhead recorded. | No performance claim without data. |
| CAP-47 | Threat model signed off by the owner. | Covers assets, boundaries, owners, residual risk. |
| CAP-48 | Unauthenticated calls refused; insufficient privilege refused. | Not shared credentials as the default. |
| CAP-49 | Non-loopback start refused without authentication, TLS and allowlist; invalid cert refused; no HTTP fallback. | Loopback default unchanged. |
| CAP-50 | Token stored in `SecretStorage`; absent from webview, logs, errors, VSIX. | Rotation and revocation procedure exists. |
| CAP-51 | Defaults documented: no bodies, no paths, no transcripts logged or stored. | Retention approved by the owner before any change; RISE approval is additional only for proposed adoption. |
| CAP-52 | An administrator can tell who approved what, and when, without reading code. | Separate from operational logs; access-controlled. |
| CAP-53 | Named owners; model inventory with digest and licence. | No unapproved model or endpoint. |
| CAP-54 | Every protected class has a regression test, and the tests are executed. | Adversarial fixtures use fake secrets only. |
| CAP-55 | Recorded run: command, commit, environment, pass/fail/skip counts. | Run in an isolated environment with no secret-bearing workspace. |
| CAP-56 | A deliberately failing test blocks integration; artifacts traceable to a SHA. | Runner placement approved (D-18); no secrets in CI. |
| CAP-57 | Sentinel text and fake tokens never appear in captured logs on any path. | Allowlisted fields only. |
| CAP-58 | A second person can deploy, diagnose and roll back from the runbook. | Non-loopback only after the remote gate. |
| CAP-59 | Compatibility matrix and clear mismatch error. | No automatic production promotion. |
| CAP-60 | Docs match the implementation at a pinned commit. | No secrets in docs. |
| CAP-61 | Fault-injection cases each end in exactly one visible terminal state. | No partial output shown as complete. |
| CAP-62 | Only when scale justifies it. | No external hosted telemetry. |

---

## 7. Cross-Section Dependencies

**Team applicability:** This section preserves the previous allocation and detailed technical requirements. The proposed first RISE release, split-card dependencies and changed allocations are in [§18](#18-rise-team-delivery-revision--draft). Original V1/V2/Enterprise labels are not erased; they are not competing current team delivery sequences. Unchanged security/acceptance obligations still apply.

### 7.1 Milestone dependency graph

```mermaid
flowchart TD
  MS00["MS-00 Baseline evidence — COMPLETE"] --> MS01["MS-01 Streaming and cancellation — OWNER-ACCEPTED 2026-11-27"]
  MS00 --> MS03["MS-03 Context policy"]
  MS00 --> MS06["MS-06 Evaluation harness"]
  MS00 --> CI["MS-CI CI gate, parallel — mandatory for V1"]
  MS01 --> MS02["MS-02 Logging, readiness, admission cap"]
  MS01 --> MS04["MS-04 Host transcript"]
  MS04 --> MS05["MS-05 History and trimming"]
  MS03 --> MS05
  MS02 --> MS07["MS-07 Edit proposal and validation"]
  MS03 --> MS07
  MS04 --> MS07
  MS06 --> MS07
  MS07 --> MS08["MS-08 Native diff"]
  MS08 --> MS09["MS-09 Write-path security gate"]
  MS09 --> MS10["MS-10 Approval and guarded apply"]
  MS02 --> MS11["MS-11 V1 release candidate"]
  MS05 --> MS11
  MS10 --> MS11
  CI --> MS11
  MS06 --> MS12["MS-12 Tool-calling go or no-go"]
  MS12 -->|GO| MS13["MS-13 Tool registry, read-only"]
  MS11 --> MS13
  MS13 --> MS14["MS-14 Bounded agent loop"]
  MS01 --> MS14
  MS14 --> MS15["MS-15 Agent activity UI"]
  MS10 --> MS15
  MS15 --> MS16["MS-16 Agent security and V2 gate"]
  ME0["MS-E0 Decisions and threat model"] --> ME1["MS-E1 Remote access gate"]
  MS02 --> ME1
  MS01 --> ME1
  ME1 --> ME2["MS-E2 Deployment playbook"]
  ME1 --> ME3["MS-E3 Capacity and queue"]
  ME1 --> ME4["MS-E4 Multi-user and audit"]
  ME3 --> ME4
  ME2 --> ME5["MS-E5 Operations"]
  ME3 --> ME5
  ME4 --> ME5
  ME5 --> ME6["MS-E6 Enterprise acceptance"]
```

MS-E0 is a decisions-and-paperwork track. It can start on day one and does not wait for any code milestone.

### 7.2 Key cross-section edges

| Edge | Why it exists | Source plans |
|---|---|---|
| 04 SSE contract → 03 trimming notice, 06 proposals, 05 `tool_call` events | One versioned envelope, extended later | 03 §5.3, 04 §4.1.4, 05 §5.4 |
| 07 provider interface → 04 stream, 03 token count, 05 tool role | One protocol, changed only as each milestone needs | 07 §7.3, §7.1 (avoid duplication) |
| 02 read policy → 06 write policy → 05 tool routing | Same policy code reused, never copied | 02 WC-2, 06 §6.9, 05 §5.8 |
| 06 approval → 08 write gate (MS-09) | Writes only after security tests exist | 06 TE-P7, 08 §7 |
| 07 evaluation → 05 go/no-go | Measure the model before building the loop | 05 AO-P1, 07 MI-P6 |
| 08 + 04 → every non-loopback step | Hard gate | 04 §9.1, 08 §7, 09 §11 |
| 09 logging tests → every milestone adding code-carrying routes | No code in logs | 04 §11, 09 §9.4 |

### 7.3 Critical path

The edit path joins `MS-01 → MS-02` and `MS-01 → MS-04` with `MS-00 → MS-03` and `MS-00 → MS-06` at MS-07, then proceeds through MS-08 → MS-09 → MS-10. MS-04 does not depend on MS-02. History MS-05 depends on both MS-04 and MS-03. MS-11 depends on MS-02, MS-05, MS-10 and mandatory MS-CI. MS-12 evaluation depends on MS-06 and D-01/D-11, not MS-11; MS-13 implementation still requires MS-11 and MS-12 GO. These are dependency relationships, not measured duration/critical-path claims or authorization to execute work.

---

## 8. Contradictions and Resolutions

### 8.1 Contradictions between documents (12)

| ID | Conflict | Documents | Resolution |
|---|---|---|---|
| CONF-01 | Active-request cap: **EVALUATE** (P1, "if measured load requires it") versus **ADOPT** (P1). | 04 AC-P4 vs 09 OR-P4, §12 | **ADOPT** a fail-fast cap (small, no queue). **EVALUATE** the queue only. (MS-02, MS-E3) |
| CONF-02 | Content search: **ADOPT P1** versus "EVALUATE before making it a release gate". | 02 WC-P2 vs 06 TE-P1 | Not a V1 gate. V1.x optional backlog (B-1), built only on demonstrated need. |
| CONF-03 | Model/endpoint allowlist: **EVALUATE** versus **ADOPT P0**. | 07 MI-P5 vs MI-P9 and §7.6 | The allowlist and startup validation are an Enterprise **gate** (MS-E1). Only *dynamic switching* stays WATCH. |
| CONF-04 | Tool-call pass thresholds: numbers proposed (≥95 %, ≥85 %) versus "do not invent thresholds; set before testing". | 05 AO-P1 vs 07 §7.7, 09 §7 | The owner sets thresholds (D-11) before any run. The 05 numbers are discussion starting points, not requirements. |
| CONF-05 | Is streaming a prerequisite for edits? "Not a hard blocker" versus streaming first. | 06 TE-P2 vs 01 diagram, 06 §10 | Sequence unchanged (streaming first). The edit route is decided in MS-07; proposals need the complete JSON, so they need no token stream. |
| CONF-06 | Who creates identifiers: client-supplied `request_id`, `conversation_id`, `proposal_id`, task/step IDs versus a server-allocated request ID. The code assigns the ID server-side and rejects unknown fields (`main.py:69-70`, `schemas.py:92`). | 03 §3.3, 06 §5.1, 05 §5.1 vs 04 §5.2 | The **server request ID is authoritative** for logs and errors. An optional, validated `client_request_id` may be added for UI correlation. **No `conversation_id` on the wire in V1** (the backend is stateless). Task and step IDs exist only in V2, in the extension. |
| CONF-07 | Approval artifacts: "two users cannot reuse an approval artifact" (SEC-14) versus "no server-issued approval token in V1; approval is local". | 08 §4 8.2, §8 vs 06 §3.2, 05 AO-P5 | V1 approvals are extension-local, so SEC-14 does not apply. It moves to MS-E4 (multi-user), where it covers queued requests and any server-side state. |
| CONF-08 | File paths in logs: audit events carry "target identifier or minimized path metadata" versus "do not log paths". | 08 §8.8 vs 04 §11.2, 05 §10, 09 §9.4 | Operational logs: **no paths, no content**. Audit events (separate, access-controlled, MS-E4): path form decided by the owner (D-13). |
| CONF-09 | Secret scanning: SG-P4 is P0 with acceptance "known secret fixtures never appear in prompts", yet the same plan's decision register says EVALUATE. | 08 §6 SG-P4 vs 08 §11; 02 WC-P4; 06 §8 | V1 keeps the verified name and private-key rules. Content scanning is decided in MS-03 (D-12) and gated for Enterprise. SG-P4's acceptance is restated as "fixtures covered by the implemented rules". |
| CONF-10 | "Pilot" means a local streaming pilot (07, 05) or a shared network pilot (09, 08). | 07 §10.2, 05 vs 09 §10–11, 08 §7 | Defined terms: **V1 local release**, **V2 local release**, **Enterprise pilot**. "Pilot" alone is not used. |
| CONF-11 | Nine different "immediate next" actions. | all nine | Original recommendation: **MS-01**; now owner-accepted on 2026-11-27 (verification §6). Later work retains separate authorization (Section 16). |
| CONF-12 | Resolved role conflict: the local workflow documents previously reversed implementation and independent review. | 06 §10 vs `AGENTS.md`, `CLAUDE.md` | Codex implements and tests; Claude Code independently reviews code, security, and architecture read-only; the project owner gives final approval and makes milestone decisions (C-08). The 06 sentence is consistent with this workflow. |

### 8.2 Overlapping responsibilities (20 clusters, 33 redundant work packages)

`*` marks the retained owner. Other entries are absorbed into it.

| ID | Deliverable | Entries | Absorbed | Resolution |
|---|---|---|---|---|
| DUP-01 | Baseline evidence | OR-P0*, UI-P0, WC-P0, MI-P0, AC-P0 (baseline part) | 4 | One milestone, **MS-00 — COMPLETE** (original baseline scope only). |
| DUP-02 | Streaming and cancellation | AC-P1*, AC-P2, UI-P1, MI-P1 | 3 | One milestone, **MS-01**. |
| DUP-03 | Safe structured logging | OR-P2*, AC-P7 | 1 | **MS-02**. |
| DUP-04 | Liveness and readiness | AC-P6*, OR-P3 | 1 | **MS-02**. |
| DUP-05 | Active-request cap | OR-P4*, AC-P4 | 1 | **MS-02**. |
| DUP-06 | Remote access security | AC-P5*, SG-P2, SG-P3 | 2 | **MS-E1**. 04 writes the code, 08 owns policy and acceptance tests. |
| DUP-07 | Token budget | CM-P3*, WC-P3, MI-P3 | 2 | **MS-05**. 03 owns the policy, 07 supplies the count interface. |
| DUP-08 | Performance and capacity measurement | MI-P4*, OR-P5 | 1 | **MS-06** (baseline), **MS-E3** (capacity). |
| DUP-09 | Evaluation harness | MI-P6*, AO-P1, MI-P2 | 2 | One harness, three suites (**MS-06**, **MS-12**). |
| DUP-10 | Diff, approval, apply | TE-P3* and TE-P4*, UI-P4, AO-P5, SG-P5 | 3 | **MS-08**, **MS-10**. 06 owns the logic, 01 only the surface. |
| DUP-11 | Write and agent security verification | SG-P8*, TE-P7, AO-P7 | 2 | **MS-09**, **MS-16**, **MS-E6**. |
| DUP-12 | Agent activity UI | UI-P6*, AO-P6 | 1 | **MS-15**. |
| DUP-13 | Tool registry and read-only routing | TE-P6*, AO-P2, WC-P6 | 2 | **MS-13**. |
| DUP-14 | Context transparency | WC-P1*, UI-P2 | 1 | **MS-03**. |
| DUP-15 | Conversation session UX | CM-P1*, CM-P4, UI-P3 | 2 | **MS-04**, **MS-05**. |
| DUP-16 | Content search | WC-P2*, TE-P1 | 1 | Backlog **B-1**. |
| DUP-17 | Secret detection | WC-P4*, SG-P4 (scan part) | 1 | **MS-03** (decision). |
| DUP-18 | Privacy and retention review | SG-P6*, CM-P5 | 1 | **MS-02** (defaults), **MS-E4**. |
| DUP-19 | Model governance | SG-P9*, MI-P9 | 1 | **MS-E0**, **MS-E5**. |
| DUP-20 | Reliability and failure handling | AC-P3*, MI-P7 | 1 | **MS-01**, **MS-02**. |

Total absorbed: 4+3+1+1+1+2+2+1+2+3+2+1+2+1+2+1+1+1+1+1 = **33**.

### 8.3 Plan statements the code does not support (6)

| ID | Plan statement | What the code shows |
|---|---|---|
| PVC-1 | "Backend and Ollama addresses constrained to loopback" (04 §2.1, 08 §2). | Backend bind is **only a default** (`main.py:17,148-151`) and a README convention (`README.md:92-94`). `uvicorn --host 0.0.0.0` would start with no refusal. Ollama URL and extension URL are enforced (`config.py:35`, `client.ts:48`). |
| PVC-2 | "Deny non-loopback startup unless authentication is configured" (08 SG-P2). | A target, not current behaviour. Nothing prevents it today. |
| PVC-3 | `/health` may or may not check inference (09 §3). | Static `{"status":"ok"}` (`main.py:128-130`). |
| PVC-4 | Show request IDs "in diagnostic details, not as noise" (01 UI-6). | The client appends the ID to every backend error (`client.ts:118`). |
| PVC-5 | Editor context is an "opt-in checkbox" (01 §2). | Checked by default (`webview.ts:28`). |
| PVC-6 | Context comes from a "saved workspace file" (error text, `context.ts:97`). | Text comes from the live buffer (`context.ts:132-140`). |

### 8.4 Missing dependencies and gaps (14)

| ID | Gap | Owner milestone |
|---|---|---|
| GAP-01 | No single limits table. `MAX_BODY_BYTES` (`main.py:19-21`), `MAX_MESSAGE_CHARS` (`schemas.py:6`), 2048-token replies (`config.py:9`), 16k context, `tool_results` ≤ 1 (`schemas.py:96`) versus plural attachments in 01/02. | MS-03 (table), MS-05, MS-07 |
| GAP-02 | Nobody decides whether code context from turn N stays in later turns. Default editor context is re-read each turn (`extension.ts:188-196`). | MS-05 (default in Section 12) |
| GAP-03 | Buffer versus disk policy (see PVC-6). Blocks the edit base snapshot. | MS-03 (D-07) |
| GAP-04 | The host does not own the transcript (`webview.ts:72-77`). | MS-04 |
| GAP-05 | Edit target source undefined: the current attach flow is search-by-name, edits need the active editor. | MS-07 |
| GAP-06 | The extra token-count call (`ollama.py:62,136-155`) measured 0.058723–0.079146 s in three warm MS-00 samples; representative performance and backend first-token timing remain unverified (`docs/VERIFICATION.md` §5.4). | MS-00 (baseline COMPLETE), MS-06 |
| GAP-07 | **Execution-adjacent files** (`.vscode/*`, `package.json` scripts, CI workflows, git hooks, lockfiles) are not in any plan's write policy. | MS-09 (D-08) |
| GAP-08 | Approval surface is not specified. A webview button can be mimicked by model-controlled content; approval must use a **native** VS Code surface. | MS-08, MS-10 |
| GAP-09 | Backend bind is not enforced (PVC-1). | MS-E1 |
| GAP-10 | No Host-header check (DNS-rebinding exposure from a browser to a local unauthenticated port **[A]**). | MS-02 |
| GAP-11 | Three planned provider-protocol changes (stream, count, tool role) with no sequencing. | Each milestone adds only what it needs (CAP-39). |
| GAP-12 | No extension/backend version check. `FastAPI(version="0.1.0")` (`main.py:32`) is not exposed to the client. | MS-11 |
| GAP-13 | Current **non-streaming** disconnect does not automatically stop upstream generation: D01 observed a retained upstream socket; isolated D02 completed 256 tokens 12.31 s after disconnect. Shared-service GPU-stop timing remains unverified. The edit route must not assume cancellation. | MS-00 (observation COMPLETE), MS-07 |
| GAP-14 | Windows, Linux and remote-host behaviour is unverified (`workspace.ts:110`). | D-17 |

### 8.5 Features proposed before their prerequisites (8)

| ID | Problem | Resolution |
|---|---|---|
| ORD-01 | 05 AO-P0 (full state machine and contracts) precedes AO-P1 (go/no-go). | Evaluate first (MS-12). Design the contract only on GO (MS-14). |
| ORD-02 | 03 CM-P3 is P0 but needs 07 MI-P3/P4 (P1). | Pull the needed part (count interface and measurement) into MS-05. |
| ORD-03 | Diff UI (06 TE-P3) could be read as unlocking apply. | MS-09 sits between diff and apply and must be opened by the owner in writing. |
| ORD-04 | 02's suggested order puts the context manifest before streaming. | Global order wins. A partial "what was sent" note already exists (`extension.ts:195,211-214`). |
| ORD-05 | 04 lists AC-P5 (remote security) before AC-P6/P7. | It is a gate, not a step: must finish before any non-loopback use (MS-E1). |
| ORD-06 | 09 makes CI P0, but the runner choice (D-18) is not decided anywhere. | CI is a parallel track that need not block individual feature work; owner-adopted MS-CI completion is mandatory before V1 closes. |
| ORD-07 | 01 UI-P5 includes an "unauthorized" UI state before authentication exists. | Moved to MS-E1. |
| ORD-08 | 08 SG-P0 asks for a full threat model first. V1 needs only the write-path model. | Split: write-path model in MS-09, full model in MS-E0. |

### 8.6 Unnecessary complexity (10)

| ID | Proposal | Decision |
|---|---|---|
| CMPLX-01 | Typed `ContextEnvelope` on the wire (02 §4). | Keep it host-internal. The wire stays `context` plus `tool_results`. |
| CMPLX-02 | Benchmarking exact-match edits against range edits (06 §5.2). | Default to exact-match (06 §3.2 already prefers it). Test ranges only if MS-06 shows exact-match failing. |
| CMPLX-03 | Nine-state agent lifecycle and ten agent events before tool calling is proven (05). | Defer to V2. Start with six states and add events only in MS-13. |
| CMPLX-04 | Nine separate "P0 baseline" packages. | One milestone (MS-00). |
| CMPLX-05 | Tool registry in V1 (06 §6.1). | V2 only. V1 has no model-callable tools. |
| CMPLX-06 | Fair queue and per-user quotas (04, 09). | Evaluate only after MS-E3 data and a known identity model. |
| CMPLX-07 | Prometheus or Grafana (09). | Watch. Structured logs and the health route are enough. |
| CMPLX-08 | Dedicated audit schema in V1 (08 SG-P7). | Enterprise only. |
| CMPLX-09 | `conversation_id`, `task_id`, `session_id`, `step_id` on the wire in V1. | Not needed with a stateless backend. |
| CMPLX-10 | Persistence, multiple threads, transcript search, export (01, 03). | Not planned. |

### 8.7 Security design conflicts (8)

| ID | Conflict | Resolution |
|---|---|---|
| SC-01 | The loopback-only invariant versus the Enterprise requirement (three hard-coded checks: `config.py:35`, `client.ts:48`, `main.py:151`). | An explicit, gated "remote mode" in MS-E1. It needs HTTPS, a token and a host allowlist on both sides, fails closed at startup, and leaves loopback the default. Two separate relaxations: extension→backend and backend→inference. |
| SC-02 | "Explicit context, no silent collection" (01, 02) versus default-on editor context (`webview.ts:28`). | Decide D-06. Default off when the backend is not loopback. Keep the visible summary either way. |
| SC-03 | Audit needs versus "no paths in logs". | CONF-08. |
| SC-04 | Approval in a webview versus native UI (GAP-08). | Approval is a native VS Code action only. |
| SC-05 | `/health` and `/v1/model-info` unauthenticated on a network. | `/health` stays minimal and public. `/v1/model-info` and all other routes require authentication. |
| SC-06 | A secret scanner can give false assurance (02 WC-7) versus SG-P4 wording. | CONF-09. Never claim complete detection. |
| SC-07 | Approved edits to execution-adjacent files. | GAP-07, D-08. |
| SC-08 | Hosted CI versus on-premises confidentiality. The remote is `github.com`. | D-18. No confidential code in a hosted runner without owner approval. |

### 8.8 Owner decisions and conditional RISE adoption questions

See Section 15. In short: inference engine and models, topology, identity, TLS, data classification, consent semantics, editable-file policy, retention, concurrency and GPU, supported platforms, CI runner and ownership.

---

## 9. V1 Scope — Useful AI Coding Assistant

**Team applicability:** This section preserves the previous allocation and detailed technical requirements. The proposed first RISE release, split-card dependencies and changed allocations are in [§18](#18-rise-team-delivery-revision--draft). Original V1/V2/Enterprise labels are not erased; they are not competing current team delivery sequences. Unchanged security/acceptance obligations still apply.

**Definition.** A local, single-user assistant that a developer can rely on for chat, follow-up questions and reviewed single-file edits. Personally owned; not an official or sponsored RISE project. Any future RISE adoption needs separate organizational approval.

### 9.1 In scope

| V1 capability (owner's list) | CAP | Milestone |
|---|---|---|
| Local AI chat (existing) | CAP-01, 06, 40 | preserved |
| Secure workspace context | CAP-15, 16, 17, 19, 22 | MS-03 |
| Streaming and cancellation | CAP-02, 03, 04, 05, 10 | MS-01 |
| End-to-end diagnostic logging (§9.5), readiness, admission cap | CAP-07, 08, 13, 57 | MS-02 |
| Conversation history | CAP-23, 24, 25, 26, 41 | MS-04, MS-05 |
| Structured code edit proposals | CAP-29, 30, 45 | MS-06, MS-07 |
| Native VS Code diff | CAP-31 | MS-08 |
| Explicit approval and safe apply | CAP-32, 33, 34, 47, 54 | MS-09, MS-10 |
| Release evidence and documentation | CAP-55, 56, 59, 60, 61 | MS-00, MS-CI, MS-11 |

### 9.2 Out of scope for V1

Model-driven tools, any agent loop, multi-file or new-file edits, content search (backlog B-1), ranking, content secret scanning beyond the decision in MS-03, persistence, runtime model switching, other inference engines, authentication, TLS, multi-user, queue, metrics stack, non-loopback deployment.

### 9.3 V1 exit criteria

1. MS-00…MS-11 **and MS-CI** closed, each with independent Claude review and owner approval (C-08). CI is mandatory for V1 completion; parallel scheduling does not make it optional.
2. Every quality gate in Section 13 passed with recorded evidence.
3. All requirements the owner set for V1 behaved as written when tested against a real local model.
4. `docs/ARCHITECTURE.md` and `docs/LIMITATIONS.md` match the implementation.
5. The release is labelled "independent personal project, local, single-user"; any RISE adoption requires separate organizational approval.
6. End-to-end diagnostic coverage L-01…L-09 (§9.5), including fault localization and confidentiality tests, passes with recorded evidence at MS-11. Implementation alone is insufficient: tests, supporting evidence, independent Claude review and owner approval are mandatory. Missing mandatory evidence blocks V1 closure; no supplementary measurement is silently promoted to a completed result.
7. Owner-approved C07-REV-GUI-01 transfers G01–G11 to mandatory MS-11/V1 verification. Every transferred check needs recorded results before V1 closure, any pilot or organizational deployment; all remain UNVERIFIED until executed. CAP-12 outstanding accessibility verification is MS-11/G10 only.

### 9.4 V1.x optional backlog (not a gate)

**B-1 Bounded content search (CAP-18).** Literal search inside permitted files, with caps on files, bytes, matches and time. Results show path and line, never auto-attach, and open the source in the editor. Same denylist as CAP-15. Build only on demonstrated need (CONF-02).

### 9.5 Mandatory V1 end-to-end diagnostic logging [P]

**Status: proposed / UNVERIFIED.** The following are requirements and planned tests, not executed results or changes to MS-00 evidence. CAP-57 remains owned by Section 09 with its foundation at MS-02; later milestones extend that same format, not a second logging system. Architecture, dependencies and scope gates remain unchanged. This diagnostic refinement grants no implementation authorization; the separate bounded C-09 decision is recorded in the C07 contract. MS-02 requires separate owner authorization and is not started here.

**Format and confidentiality.** Use one versioned structured event format across extension, HTTP client, FastAPI and adapter: `schema_version`, UTC timestamp, component, fixed event/operation name, severity, lifecycle stage/outcome, available correlation IDs, duration with units and stable error classification. Use monotonic clocks for local durations; do not subtract cross-process timestamps to invent stage timings. Fields not applicable or observable must be explicitly unavailable with a safe reason, never fabricated or zero-filled. Record only allowlisted metadata, bounded in size; validate all externally supplied values. Model identity is a safe approved tag/digest, never a raw configured URL/path. Error details use safe codes and fixed explanations, not raw exceptions, stack locals, request bodies or provider error bodies. Distinguish measured counters/timings, labelled estimates with method, and unavailable metrics; record measurement boundary and sample conditions.

Never log source, prompts, full model responses, transcripts, attachments/file contents, diffs, sensitive paths (including relative paths), credentials, secrets, confidential addresses or sensitive configuration values. This applies to application, access, adapter and extension output, error reporting and any diagnostic export; a hashed path/content fingerprint is not a substitute for permission. Product edit-approval hashes remain governed by the existing approval contract and need not be logged. Diagnostic instrumentation must not alter security, approval, cancellation or request outcomes.

**Local access and storage.** MS-02 must document how a developer locates and correlates extension diagnostic output and backend local output using existing facilities, with no logging service or automatic upload. Default to bounded local session diagnostics, no application-managed persistent log files or transcripts. Use explicit byte/event caps and deterministic eviction with a safe dropped-event count; logging failure or a full buffer must not leave a request busy or expose payloads through fallback logging. Test cap exhaustion and access/disposal behavior. Document any host-managed output persistence and its access/clearing limits; do not claim session-only retention if the host persists it. Persistent files, retention duration, rotation settings, access expansion and exports require owner approval under D-13 (and applicable RISE approval only for proposed organizational adoption) before activation; if authorized, verify finite total size, rotation, expiry/deletion and restricted access. Until then persistent logging stays off. No Grafana, Elasticsearch, OpenTelemetry, cloud telemetry, logging server or new dependency is authorized; any demonstrated need requires separate owner approval (A-08). Operational diagnostics do not introduce the Enterprise audit trail (CAP-52).

| ID | Required diagnostic coverage | Measurable acceptance / planned evidence |
|---|---|---|
| L-01 | Request start, stage transitions, completion, failure, timeout and cancellation. | Synthetic success and each terminal failure/cancel case produce ordered stage events and exactly one logical terminal outcome per component that can observe it; correlated records distinguish disconnected/unknown upstream outcome from completion. No duplicate completion or stuck busy state. |
| L-02 | Locate slow/failing extension, HTTP transport, FastAPI, adapter or Ollama boundary. | Inject a distinct failure and controlled delay at each boundary; diagnostic-only investigation identifies the correct stage/error class in every case and reports measured local duration. Attribute time to Ollama processing only where counters support it; otherwise label upstream round-trip/unknown cause. |
| L-03 | Safe model identity, total request, inference and first-token durations, prompt/output token counts, pre-check overhead, model errors/timeouts. | Synthetic provider counters and controlled timings match recorded values within a tolerance fixed in the task contract; real-model samples record model, hardware, settings, count and conditions. TTFT states its boundary (adapter token receipt versus visible UI); whole-response routes mark TTFT unavailable. Counts/throughput are measured, estimated or unavailable explicitly; pre-check and generation timings remain separate, no invented queue/GPU timing. |
| L-04 | Stream start/end, interruption/error, user Stop, downstream close, upstream cancellation attempt and observed outcome. | Inject midstream error, disconnect, idle timeout and repeated Stop; each has distinct correlated events and one UI terminal state. A mock proves connection close only; real-Ollama evidence separately records upstream generation termination YES/NO/UNVERIFIED and observation method. Never label an attempted abort as verified inference/GPU stop. |
| L-05 | Proposal creation/rejection, validation result, diff preview, native approval/rejection, apply success/failure and stale/security refusal. | At MS-07…MS-10, exercise each applicable event and negative path; records identify safe proposal/operation IDs and typed refusal without code, paths or diff text. Rejection/refusal causes zero unauthorized writes; apply outcome matches actual buffer result. A diagnostic event never grants approval. |
| L-06 | Stable codes and safe technical context support likely-cause investigation. | A documented mapping distinguishes validation/size refusal, unavailable backend/provider, missing model, timeout, malformed response/stream, busy, stale edit and policy refusal. From captured diagnostics alone a reviewer localizes every injected case and its likely cause, marking ambiguous causes unknown instead of generic success or invented certainty. |
| L-07 | Unexpected exceptions, unhandled failures and startup/shutdown problems; recoverable versus process failure. | Controlled handler/client/adapter exceptions and isolated startup/configuration/shutdown failures identify component, operation, safe exception classification and recovery/process outcome without payload echoes. Test logging initialization/failure paths. Document that pre-initialization crashes, hard termination and unflushed output may not be captured; absence of a terminal record is not success. |
| L-08 | Correlate extension → FastAPI → adapter while keeping server-authoritative IDs. | Two concurrent synthetic requests and a stale/late response do not cross-correlate. Backend generates its own ID and ignores client attempts to choose it; extension binds a local attempt ID to the returned server ID when available. Pre-response transport failures retain only the local ID. Adapter events use the backend ID; if Ollama cannot propagate it, log local upstream-call boundary/outcome, not claimed upstream tracing. No new session/task/history wire identifiers are required. |
| L-09 | Safe versions, model availability, backend connectivity, startup configuration state, timeouts, health/readiness and environment incompatibility. | Fixtures for backend down, provider down, missing model, incompatible component versions, invalid configuration and unsupported environment give distinct safe diagnoses. Startup records only allowlisted versions/configuration states, never raw environment variables/addresses. Health/readiness remain bounded and content-free; real environment evidence states its supported-platform limits. |

**Verification and milestone integration.** MS-02 establishes L-01…L-04 and L-06…L-09 for the functionality then present, including diagnostics for MS-01 streaming; it does not move the logging overhaul into MS-01. MS-04/MS-05 add content-free New Chat/reset, turn completion/failure/cancellation, late-event discard, history inclusion/trimming counts and limit-refusal events; tests verify expected transitions/counts without transcript or context. MS-07…MS-10 add L-05 incrementally, including refusal/rejection and security-gate diagnostics at MS-09, without enabling apply early. These are extensions of each milestone's existing scope, not new dependencies. MS-11 verifies L-01…L-09 across all completed V1 paths.

For every applicable fault above, capture all relevant diagnostic sinks with unique synthetic sentinels in prompt, editor context, attachment, history, proposal/model output, path and fake credentials. Assert zero sentinel/payload disclosure on success, validation/provider error, unexpected exception, timeout, stream interruption, disconnect/cancel and edit/refusal paths, including logging failures and cap exhaustion. Tests must also assert required safe events/codes/correlation are present: silence does not pass confidentiality plus usefulness. Use mocks/isolated processes for disruptive faults; real-model checks use synthetic inputs on authorized local services. Record test IDs, injected fault, expected/actual stage/code, diagnostic provenance and limits, commands/environment, sample counts and outcomes. A reviewer following the troubleshooting instructions must identify each representative fault without access to payload content. All these tests and runtime claims remain **UNVERIFIED** until executed; Claude independently reviews evidence and the owner decides acceptance.

### 9.6 V1 capability acceptance coverage [P]

This index supplements, rather than replaces, §6.2 and each milestone's acceptance criteria. Every row requires executed tests and supporting evidence, independent Claude review and owner approval; existing MS-00 evidence retains its original scope. Unimplemented behavior and unexecuted checks remain **UNVERIFIED**.

| Required V1 area | Existing assignment | Measurable release evidence |
|---|---|---|
| Local chat and model connectivity | Preserved CAP-01/40; MS-02 readiness | Real local-model no-context response; provider unavailable/missing-model cases distinguished; legacy chat regression passes. |
| Secure workspace context/file reading | MS-03 | Context summary equals payload; every traversal/symlink/protected/size/race negative case fails closed; no backend path reads. |
| Streaming | MS-01 | Visible text before completion; split UTF-8/frame tests and one terminal outcome; the bounded C-09 decision is recorded in the C07 contract; owner acceptance and evidence gaps are recorded in verification §6. |
| Real cancellation and Stop | MS-01 | UI Stop and actual upstream termination separately observed; timings and YES/NO/UNVERIFIED reported under existing MS-01 acceptance and owner gates, never inferred from disconnect. |
| Lifecycle, timeouts and errors | MS-01/MS-02 | All defined fault cases end in one visible terminal state; zero overlap/stuck busy; distinct error codes and resource cleanup. |
| In-memory history/follow-ups | MS-04/MS-05 | Re-resolve preserves state; synthetic real-model follow-up succeeds; deterministic trimming; New Chat removes state; no persistence. |
| Structured single-file proposals | MS-06/MS-07 | Format decision and measured validity; every malformed/ambiguous/overlap/oversize case rejected; exact candidate text, zero writes. |
| Native diff preview | MS-08 | Complete snapshot/candidate displayed in native diff; stale detection; reject/close perform zero writes. |
| Explicit approval/reject/guarded apply | MS-09/MS-10 | Written G-WRITE gate; native hash/version-bound approval; negative cases change no document; positive buffer equals candidate and Undo restores base. |
| End-to-end diagnostics | MS-02 foundation; MS-04/MS-05, MS-07…MS-10 extensions; MS-11 verification | L-01…L-09 fault localization, correlation, bounded storage and zero-disclosure tests pass with inspectable evidence. |
| Security/regression | All milestones, especially MS-03/MS-09/MS-10 | SI-01…SI-10 and QG-01…QG-08 checked; existing suites and negative/security tests executed at the reviewed snapshot. |
| Reliability/compatibility/release | MS-11; MS-CI retains D-18 gate | Execute the documented local setup/troubleshooting procedure and clean-profile end-to-end script; record steps, environment, actual outcomes and pass/fail. Rehearse restoration of the previous working extension package and backend tag and demonstrate working chat after rollback, with version identities and results recorded. Record explicit pass/fail for applicable version compatibility/mismatch and accessibility checks (keyboard, themes, narrow view), plus supported-platform evidence; unsupported environments remain explicitly unverified. |
| G01 — GUI final completion controls and visible timing | MS-11, approved C07-REV-GUI-01 | **UNVERIFIED**; mandatory recorded results for the exact G01 scope in the approved amendment before V1 closure, any pilot or organizational deployment. No unperformed PASS; missing mandatory evidence blocks the gate. |
| G02 — Distinct selected/whole-file context and attachment GUI coverage | MS-11, approved C07-REV-GUI-01 | **UNVERIFIED**; mandatory recorded results for the exact G02 scope in the approved amendment before V1 closure, any pilot or organizational deployment. No unperformed PASS; missing mandatory evidence blocks the gate. |
| G03 — Repeated/inactive Stop, late-text suppression and visible Stop timing | MS-11, approved C07-REV-GUI-01 | **UNVERIFIED**; mandatory recorded results for the exact G03 scope in the approved amendment before V1 closure, any pilot or organizational deployment. No unperformed PASS; missing mandatory evidence blocks the gate. |
| G04 — Double-Send button/shortcut single-request protection | MS-11, approved C07-REV-GUI-01 | **UNVERIFIED**; mandatory recorded results for the exact G04 scope in the approved amendment before V1 closure, any pilot or organizational deployment. No unperformed PASS; missing mandatory evidence blocks the gate. |
| G05 — Hide/show ordered nonduplicate completion and controls | MS-11, approved C07-REV-GUI-01 | **UNVERIFIED**; mandatory recorded results for the exact G05 scope in the approved amendment before V1 closure, any pilot or organizational deployment. No unperformed PASS; missing mandatory evidence blocks the gate. |
| G06 — Real GUI fault matrix, stable Failed outcome and recovery | MS-11, approved C07-REV-GUI-01 | **UNVERIFIED**; mandatory recorded results for the exact G06 scope in the approved amendment before V1 closure, any pilot or organizational deployment. No unperformed PASS; missing mandatory evidence blocks the gate. |
| G07 — Local context refusal and valid retry | MS-11, approved C07-REV-GUI-01 | **UNVERIFIED**; mandatory recorded results for the exact G07 scope in the approved amendment before V1 closure, any pilot or organizational deployment. No unperformed PASS; missing mandatory evidence blocks the gate. |
| G08 — Identified C07 normal versus real cutoff GUI display | MS-11, approved C07-REV-GUI-01 | **UNVERIFIED**; mandatory recorded results for the exact G08 scope in the approved amendment before V1 closure, any pilot or organizational deployment. No unperformed PASS; missing mandatory evidence blocks the gate. |
| G09 — Close/replace/reopen stale suppression and controls | MS-11, approved C07-REV-GUI-01 | **UNVERIFIED**; mandatory recorded results for the exact G09 scope in the approved amendment before V1 closure, any pilot or organizational deployment. No unperformed PASS; missing mandatory evidence blocks the gate. |
| G10 — CAP-12 keyboard/focus/theme/narrow-view accessibility verification | MS-11, approved C07-REV-GUI-01 | **UNVERIFIED**; mandatory recorded results for the exact G10 scope in the approved amendment before V1 closure, any pilot or organizational deployment. No unperformed PASS; missing mandatory evidence blocks the gate. |
| G11 — Original manual first-visible-token precheck comparison with safe diagnostics | MS-11, approved C07-REV-GUI-01 | **UNVERIFIED**; mandatory recorded results for the exact G11 scope in the approved amendment before V1 closure, any pilot or organizational deployment. No unperformed PASS; missing mandatory evidence blocks the gate. |

---

## 10. V2 Scope — Controlled Coding Agent

**Team applicability:** This section preserves the previous allocation and detailed technical requirements. The proposed first RISE release, split-card dependencies and changed allocations are in [§18](#18-rise-team-delivery-revision--draft). Original V1/V2/Enterprise labels are not erased; they are not competing current team delivery sequences. Unchanged security/acceptance obligations still apply.

**Entry condition.** MS-12 returns **GO** or **LIMITED GO** on the owner-approved model, against thresholds the owner fixed **before** the run (D-11). A NO-GO result ends V2. The product then stays a chat-and-reviewed-edit assistant.

| Capability | CAP | Milestone |
|---|---|---|
| Tool-calling evaluation and decision | CAP-45 | MS-12 |
| Tool registry and read-only routing (`search_files`, `read_file`) | CAP-35 | MS-13 |
| Bounded multi-step execution | CAP-36, 37 | MS-14 |
| Agent activity visibility and permission controls | CAP-14 | MS-15 |
| Agent security suite and reliability evaluation | CAP-54, 45 | MS-16 |

**V2 design rules [P].**
- The loop runs in the extension host. The backend stays stateless and returns one step per request.
- Tool execution reuses CAP-15 and CAP-17. No second policy.
- Only two read tools at first. No write, shell or network tool.
- Step limit starts at 5 and the invalid-call limit at 2 (05's starting points, not owner-approved).
- Any write goes through MS-10 approval only. There is no blanket approval state.
- Out of scope for V2: planning beyond one step ahead (CAP-38), multiple agents, background tasks, any new framework.

---

## 11. Enterprise Deployment Requirements

**Team applicability:** This section preserves the previous allocation and detailed technical requirements. The proposed first RISE release, split-card dependencies and changed allocations are in [§18](#18-rise-team-delivery-revision--draft). Original V1/V2/Enterprise labels are not erased; they are not competing current team delivery sequences. Unchanged security/acceptance obligations still apply.

These are future gated deployment requirements, not adopted organizational infrastructure or permission for network exposure. The personal project owner decides whether to pursue this track. RISE-specific identity, PKI, data-policy and organizational acceptance requirements apply only if RISE adoption is proposed; they do not govern ordinary personal development. All technical gates below still apply to any deployment in scope.

**Principle.** Security requirements are deployment gates. Nothing in this track relaxes a local constraint until its gate is accepted in writing. The prototype constraints (C-09) stay in force until the owner approves this track (D-22), except for the separately recorded bounded C07 streaming/cancellation authorization; no remote or Enterprise gate is opened.

### 11.1 Hard gates

| Gate | Opens only when | Blocks |
|---|---|---|
| **G-REMOTE** | MS-E1 complete: authentication, TLS with a trusted internal CA, host allowlist, no redirect or downgrade, fail-closed startup, token in `SecretStorage`, negative tests executed, owner sign-off after independent security review; RISE security sign-off is additional only for proposed RISE adoption. | Any bind or connection beyond loopback. |
| **G-WRITE** | MS-09 complete and the owner has opened it in writing. | Any code that modifies a file or buffer. |
| **G-AGENT** | MS-12 GO, MS-13 tests, MS-16 adversarial suite. | Any model-initiated tool call. |
| **G-MULTIUSER** | MS-E4: identity, isolation tests, audit, capacity evidence (MS-E3). | A shared pilot. |
| **G-PERSIST** | Owner retention approval (D-14), plus RISE approval only for proposed adoption, delete and clear-all functions, tests. | Any stored transcript. |

### 11.2 Enterprise requirements

| Area | Requirement | CAP | Milestone |
|---|---|---|---|
| Secure internal access | Backend and inference reachable only over approved paths. Both relaxations (extension→backend, backend→inference) are separate, explicit settings. | CAP-49, 42 | MS-E1 |
| Authentication and authorization | Owner-approved mechanism; additional organizational requirements only for proposed RISE adoption. Every route except minimal `/health` checks it. Authorization distinguishes chat from edit. | CAP-48 | MS-E1 |
| TLS | HTTPS with validated certificates. No verification bypass. TLS termination point decided (D-04). | CAP-49 | MS-E1 |
| Credentials | Client token in `SecretStorage`. Never in settings, webview, logs, VSIX or Git. Rotation and revocation documented. | CAP-50 | MS-E1 |
| Multiple users | Per-request identity, no shared mutable per-user state in the backend, isolation tests. | CAP-48, 52 | MS-E4 |
| GPU capacity and concurrency | Measured at 1, 2 and N clients. Admission policy chosen from data (fail-fast or bounded queue). | CAP-46, 08, 09 | MS-E3 |
| Logging and audit | Content-free operational logs (MS-02). A separate audit trail with principal, action, decision, policy version. | CAP-57, 52, 51 | MS-02, MS-E4 |
| Monitoring and operations | Structured logs plus health and readiness. Metrics stack only if justified. Runbooks validated by a second person. | CAP-60, 62 | MS-E5 |
| Deployment and rollback | Environment definitions, checklist, rollback drill. | CAP-58, 59 | MS-E2, MS-E5 |
| Governance | Named owners, approved models with digest and licence, exception register. | CAP-53 | MS-E0, MS-E5 |

---

## 12. Prioritized Development Milestones

**Team applicability:** This section preserves the previous allocation and detailed technical requirements. The proposed first RISE release, split-card dependencies and changed allocations are in [§18](#18-rise-team-delivery-revision--draft). Original V1/V2/Enterprise labels are not erased; they are not competing current team delivery sequences. Unchanged security/acceptance obligations still apply.

**Common rules.** Each milestone is one card, numbered C07 and up in order of approval. It is approved by the owner, implemented and tested by Codex, independently reviewed for code, security, and architecture read-only by Claude Code, and then stopped (C-08). No estimates are given because none are evidence-based.

**Prospective team rule — inactive until explicit owner acceptance of §18.** The original C-08/implementation rule above is retained for baseline governance. Only after that acceptance may future milestones split into bounded RISE-Txx cards with one accountable human implementer, distinct human reviewer and additional independent Claude review, rotating domains and parallel independent cards. Every card still requires separate owner GO; contract acceptance alone does not authorize implementation.

**DoD-Common** (applies to every milestone, in addition to its own Definition of Done):
1. The scope summary, files changed, commands run and **actual** results (pass/fail/skip counts) are reported.
2. Existing tests still pass (or any change is explained). New behaviour has tests.
3. Security invariants SI-01…SI-10 (Section 13) still hold.
4. No file operation outside the milestone's scope; no new network endpoint; no new dependency without an owner-approved decision.
5. Anything not exercised is marked **unverified**, not passed.
6. `docs/ARCHITECTURE.md` and `docs/LIMITATIONS.md` are updated only when behaviour actually changed.
7. Claude Code independent review done; Critical and High findings fixed by Codex (after owner approval) or explicitly accepted by the owner.
8. Result: PASS, FAIL or BLOCKED, with final approval and milestone decisions by the project owner.

### 12.1 V1 milestones

#### MS-00 — Baseline evidence (no code change)
- **Objective:** Replace "unverified" with recorded evidence before anything is built on it. **Status: COMPLETE** — independent Claude review PASS and project-owner closure approval recorded in `docs/VERIFICATION.md` §5.10 (2026-11-18); original scope/criteria below are preserved.
- **Scope:**
  1. With explicit owner authorization, run the Python and TypeScript suites in a clean environment and record commit, versions, counts and failures.
  2. Re-verify every `path:line` reference in Section 4.2 at the target commit.
  3. Run the existing manual smoke scenarios against real Ollama.
  4. Observe the three unknowns plans flagged: does a client disconnect stop Ollama for the non-streaming route (GAP-13)? What is the token-count overhead (GAP-06)? Where does the extension host run in the environments RISE cares about (D-17)?
  5. Correct any plan statement the evidence contradicts.
- **Out of scope:** fixing failures (needs owner approval), CI, any feature.
- **Capabilities:** CAP-55 (evidence for CAP-40, 41, 46).
- **Modules affected:** none. Output is a verification record (location chosen by the owner).
- **Depends on:** owner authorization to run tests.
- **Security checks:** isolated environment, no secret-bearing workspace; confirm tests use mocked transports and no external network.
- **Automated tests:** existing suites only.
- **Manual verification:** chat, editor context, attachment, backend stopped, model absent.
- **Acceptance:** a report with command, commit SHA, environment and pass/fail/skip counts for both suites; every Section 4.2 reference confirmed or corrected; failures classified as defect or environment.
- **DoD:** DoD-Common, plus the report is recorded in the repository with the owner's approval.

#### MS-01 — Streaming and cancellation
- **Status:** C07/MS-01: CLOSED — Owner-approved, 2026-11-27, following final independent Claude PASS (OWNER_REPORTED); see [verification §11](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27). Original pre-revision requirements below remain historical; approved R1–R7 are applicable. G01–G11 remain UNVERIFIED mandatory MS-11/V1 requirements.
- **Applicable criteria revision:** Owner-approved `C07-REV-GUI-01` under Engineering Policy §4.1 applies R1–R7 in the [approved amendment](../tasks/C07_CLOSURE_AMENDMENT_PROPOSED.md#revised-applicable-ms-01-criteria-and-evidence). Only G01–G11 manual verification moves to MS-11; all original automated/security/review obligations remain. The original scope, manual acceptance text and DoD below are retained as **historical pre-revision criteria**, not duplicate current manual closure gates.
- **Objective:** Tokens appear as they are generated, Stop really stops generation, and sends cannot overlap.
- **Scope:**
  1. **Contract first** (written before code): events `start`, `token`, `done`, `error`, each with `request_id`; a versioned envelope; exactly one terminal event; an in-band `error` once the response has started; `finish_reason` carrying the length cut-off (replacing the text appended at `ollama.py:175-176`); a maximum event size.
  2. `LLMProvider.stream()` added beside `generate()` (`base.py:19-26`). The Ollama adapter streams (newline-delimited JSON per Ollama's documented format **[A]**, verified in this milestone), uses an **idle** timeout for the stream path instead of the single whole-exchange timeout (`ollama.py:55`), and closes the upstream connection on cancel or disconnect. The window and overflow checks (`ollama.py:61-62`) stay. Their cost is measured, not removed.
  3. New route `POST /v1/chat/stream` reusing `ChatRequest` unchanged (`schemas.py:91-103`) and the existing middleware.
  4. Extension: streaming reader in `client.ts` (body reader, streaming UTF-8 decoder, split-frame handling, `AbortController`, `redirect:"error"` kept); a per-request state machine in the host (`idle → connecting → streaming → completed, failed or cancelled`); the webview renders text incrementally, shows Stop only while active, disables Send while busy, and labels partial output **Stopped** or **Failed**.
  5. One in-flight request per view.
- **Out of scope:** history, edits, tools, authentication, TLS, backend cap or queue (MS-02), logging overhaul (MS-02), Markdown rendering, removing the token pre-check, new dependencies.
- **Capabilities:** CAP-02, 03, 04, 05, 06 (new error cases), 10, 39 (stream), 40, 61 (partial).
- **Modules affected:** `llm/base.py`, `llm/ollama.py`, `main.py`, `schemas.py` (event models), `client.ts`, `extension.ts`, `webview.ts`, `view.ts`, tests; docs after acceptance.
- **Depends on:** MS-00 (COMPLETE); the separate C07 authorization/contract and bounded C-09 decision are recorded in `docs/tasks/C07_TASK_CONTRACT.md`. MS-01 owner acceptance is recorded in verification §6; later dependencies and authorization gates are unchanged.
- **Security checks:** loopback, redirect and proxy policy unchanged (`config.py:35`, `client.ts:48,83`, `ollama.py:59`); model text rendered with `textContent` only; no new log line carries prompt text; CSP unchanged; no CORS added.
- **Automated tests:**
  - Backend: fake-provider ordering, exactly one terminal event, error after tokens, idle timeout, client disconnect closes the upstream call (mock transport records the close), `/v1/chat` regression.
  - Adapter: chunk handling and malformed chunks, 400-overflow and 404 mapping on the stream path.
  - Extension: SSE parser under randomized chunk splits, a UTF-8 code point split across chunks, coalesced events, abort idempotence, stale events ignored, state machine, busy and Stop in the webview model.
- **Manual verification (real Ollama):** first token visible before completion; Stop during a long generation, then observe (`ollama ps`, server log or timing) whether generation ends and record cancel-to-stop time; kill Ollama mid-stream; stop the backend mid-stream; hide and show the view while streaming; try a double Send; record time to first token with and without the pre-check.
- **Acceptance (measurable):**
  1. In every manual run, visible text precedes completion.
  2. Stop sets the UI to Stopped and re-enables Send. Upstream stop is **recorded as yes or no** for the Ollama version used. A "no" is FAIL unless the owner accepts it as a documented limitation.
  3. 100 % of the fault-injection cases above end in exactly one terminal state.
  4. All tests that passed at MS-00 still pass.
- **DoD:** DoD-Common, plus the contract document is committed, `LIMITATIONS.md` no longer lists streaming or cancellation as missing, and measurements are recorded.

#### MS-02 — Safe logging, readiness and admission cap
- **Objective:** Diagnose failures without code in logs; tell "live" from "ready"; bound the work.
- **Scope:** structured events with allowlisted fields (timestamp, request ID, operation, status, error code, `duration_ms`, first-token time, separately measured pre-check/inference durations where observable, model ID, token counts); establish the applicable §9.5 L-01…L-04 and L-06…L-09 diagnostic foundation for currently implemented paths (L-05 edit events remain in MS-07…MS-10), with unavailable timings labelled rather than invented; log unhandled exceptions content-free (`main.py:123-125`); `GET /v1/ready` with a bounded timeout and short cache, reusing the existing model check (`ollama.py:97-112`); extension shows ready, unavailable, model missing and busy; configurable active-request cap that fails fast with the existing error envelope and a `busy` code; `TrustedHostMiddleware`-style Host allowlist for loopback names (GAP-10).
- **Out of scope:** queue, quotas, metrics stack, audit trail, authentication.
- **Capabilities:** CAP-57, 07, 08, 13, 06 (busy), 61, 51 (defaults).
- **Modules affected:** `main.py`, `config.py` (new validated env vars, in the style of `config.py:42-68`), `llm/base.py`, `llm/ollama.py` (timing), `client.ts`, `extension.ts`, `webview.ts`, tests.
- **Depends on:** MS-01.
- **Security checks:** logs contain only allowlisted fields and no paths; readiness leaks no internal URLs; Host header outside the allowlist is refused.
- **Automated tests:** log-capture tests with a sentinel string and a fake token on success, error, stream and cancel paths; readiness for up, Ollama down and model missing; cap enforced and slot released on completion, cancel, error and timeout; Host rejection; old routes unchanged; §9.5 L-01…L-04 and L-06…L-09 tests for request correlation, injected fault/delay localization, metric provenance, cancellation attempts versus observed upstream outcomes, safe exceptions/startup/shutdown, environment/connectivity diagnostics, bounded-log access/disposal and logging failure; assert required safe events as well as zero sentinel leakage.
- **Manual verification:** stop Ollama (live but not ready); remove the model; saturate the cap and confirm the slot frees after Stop.
- **Acceptance:** the sentinel appears **0** times in any captured log; the three readiness states are distinguishable; the cap is enforced and released on every exit path; a foreign Host header is refused; executed passing evidence covers the applicable §9.5 L-01…L-04 and L-06…L-09 foundation tests, including diagnostic usefulness, correlation and privacy, with observation limits recorded.
- **DoD:** DoD-Common, plus a documented list of allowlisted fields, the versioned format, local access/storage limits, L-01…L-04 and L-06…L-09 foundation tests and fault-localization/confidentiality evidence in §9.5 for currently implemented paths. Unavailable metrics and unobservable crash/cancel outcomes are labelled explicitly.

#### MS-03 — Context policy and read-path regression
- **Objective:** Make "what is sent" unambiguous and lock the read-path security with tests.
- **Scope:**
  1. Apply D-06 (default of editor context) and D-07 (buffer versus disk): the UI states the source ("editor buffer, unsaved" or "saved file") and behaves as decided.
  2. Derive the "what was sent" summary from the serialized payload, and add a contract test (CAP-19).
  3. Write the limits table (GAP-01): message, history, context, attachment, body, reply.
  4. Regression matrix for the read path: traversal, absolute, symlink, special file, secret names, private key marker, binary, oversize, multi-root duplicate names, and the existing race seams.
  5. Record the supported-platform statement (D-17). Decide D-12 (secret-scan policy) without implementing a scanner.
- **Out of scope:** content search, ranking, a scanner, a wire-level manifest, multiple attachments.
- **Capabilities:** CAP-16, 19, 22, 17 (tests), 15 (tests), 54 (read part), 21 (decision).
- **Modules affected:** `context.ts`, `extension.ts`, `webview.ts`, tests; `LIMITATIONS.md`.
- **Depends on:** MS-00 (COMPLETE), D-06/D-07 for affected context behavior; D-12 must be explicitly decided for the secret-policy disposition before MS-03 closes. This does not authorize MS-03.
- **Security checks:** reads are not widened; deny rules unchanged or stricter; no new filesystem API.
- **Automated tests:** summary-equals-payload test; matrix cases; "no context and no attachment means the payload has no `context` or `tool_results`" (`client.ts:77-81`).
- **Manual verification:** unsaved buffer, multi-root workspace, blocked file messages.
- **Acceptance:** summary equals payload in every test case; every matrix case is refused with its typed reason; buffer-versus-disk behaviour is documented and tested; baseline tests still pass.
- **DoD:** DoD-Common, plus the limits table is in `docs/`.

#### MS-04 — Host-owned transcript and New Chat
- **Objective:** The extension host owns conversation state. It survives view re-resolution. The wire is still single-turn.
- **Scope:** an in-memory session and message store in the host (id, role, text, status, request ID); the webview renders from host state and the host replays it when a view is re-resolved (`extension.ts:235-267`); a New Chat control cancels any in-flight request, clears state and ignores late events; status labels for completed, cancelled and failed turns; one conversation, no persistence.
- **Out of scope:** sending history, trimming, persistence, multiple threads, search.
- **Capabilities:** CAP-23, 26 (labels), 10.
- **Modules affected:** `extension.ts`, `view.ts`, `webview.ts`, tests. One small pure store module is justified because the repository already isolates testable logic that way (`context.ts`, `view.ts`).
- **Depends on:** MS-01.
- **Security checks:** the transcript is never logged and never written to disk; it is cleared on disposal.
- **Automated tests:** state transitions; New Chat during streaming; late events ignored; re-resolve replays the transcript; ordering with a hidden view.
- **Manual verification:** move the view (re-resolve); reload the window and confirm the transcript is gone and the UI does not claim recovery.
- **Acceptance:** the transcript after re-resolve equals the transcript before (test); a late event after New Chat has no effect; no storage artifact is created.
- **DoD:** DoD-Common. Require §9.5 L-01, L-04, L-06 and L-08 conversation-session diagnostics (New Chat/reset, completed/failed/cancelled turns and late-event discard), with passing event/correlation and zero-transcript-leak tests.

#### MS-05 — Multi-turn history and token-budget trimming
- **Objective:** Follow-up questions work, within the model window and with disclosed trimming.
- **Scope:**
  1. Optional `history` in `ChatRequest`: roles `user` and `assistant` only; `system` rejected. Empty history behaves exactly as today.
  2. Separate per-message cap for assistant turns and a total-history cap, both server-side. Raise `MAX_BODY_BYTES` (`main.py:21`) with a written derivation (GAP-01).
  3. `prompt.py` builds the ordered list: system, history, current message with fenced context.
  4. **Context carry-over default (GAP-02):** history carries message text only. Editor context and attachments are sent only on the turn that includes them. The UI says "context not carried over".
  5. Trimming: keep the newest complete turns that fit, using the provider token count (CAP-41) and the existing reply reserve (`ollama.py:114-120`). Report the number of omitted turns to the client. Never drop the system prompt or the current message. If the current message alone is too large, return the existing `context_too_large`.
  6. Only `completed` turns enter history. Stopped and failed turns do not.
- **Out of scope:** persistence, summarization, `conversation_id` on the wire, multiple threads, tool messages.
- **Capabilities:** CAP-24, 25, 41, 26, 22, 39.
- **Modules affected:** `schemas.py`, `prompt.py`, `main.py`, `llm/base.py`, `llm/ollama.py`, `client.ts`, `extension.ts`, the store, `webview.ts`, tests.
- **Depends on:** MS-04 (and MS-03 for the limits table).
- **Security checks:** reject the `system` role; history is data, not instructions; no history in logs; New Chat leaves no residue; caps enforced server-side.
- **Automated tests:** schema (bad role, oversize, too many turns); prompt order; empty history gives output equal to the legacy output; trimming boundaries (Unicode, long lines, huge latest turn); deterministic oldest-first dropping; only completed turns; legacy payload unchanged.
- **Manual verification:** a real follow-up that needs the earlier answer; a long conversation shows the trimming notice; after New Chat the model has no memory.
- **Acceptance:** the follow-up scenario passes on the real model (recorded, synthetic code only); the same input always keeps the same turns (test); no request exceeds the window in tests with mocked counts; legacy payloads give identical results.
- **DoD:** DoD-Common. Require §9.5 L-01, L-03, L-06 and L-08 multi-turn/history diagnostics (included/trimmed counts, limit refusal and processing failures), with passing count/correlation and zero-history/context-leak tests.

#### MS-06 — Evaluation harness and edit-format decision
- **Objective:** Evidence before building edits, in one reusable harness.
- **Scope:** a reproducible harness using synthetic, non-confidential fixtures (location chosen by the owner, outside the shipped extension and backend runtime). Suites: **edit proposals** (Python and TypeScript, multi-line, Unicode, duplicate snippets, near-miss originals, CRLF, malformed output), a small **chat baseline**, and a **performance record** (time to first token cold and warm, tokens per second, token-count overhead, cancel latency). Record model digest, settings, hardware and run counts. Produce the **edit-format decision** (default exact-match) and a GO, LIMITED GO (explain-only fallback) or NO-GO for MS-07, against thresholds the owner sets after seeing the baseline (D-10).
- **Out of scope:** the tool-call suite (MS-12), other models unless approved, fine-tuning.
- **Capabilities:** CAP-45, 46 (baseline), 29 (input).
- **Modules affected:** new harness files only; no application change.
- **Depends on:** MS-00 (COMPLETE); D-10 before the final GO/fallback decision (baseline collection may precede that decision). It does not need MS-01; MS-06 is not started or authorized by this closure.
- **Security checks:** fake secrets only; results hold no confidential data; loopback only.
- **Automated tests:** the harness's own scoring functions are deterministic and unit-tested.
- **Manual verification:** repeated cold and warm runs; record the environment.
- **Acceptance:** a report with digest, hardware, run counts, per-suite rates with raw counts and variance; an explicit edit-format decision; an owner-signed GO, LIMITED GO or NO-GO.
- **DoD:** DoD-Common.

#### MS-07 — Edit proposal and patch validation (no preview, no write)
- **Objective:** The model returns a structured edit for **one** user-chosen target. The extension validates it and computes the candidate text in memory. Nothing is displayed as a diff or written.
- **Scope:**
  1. A "Propose Edit" action on the **active editor's file**, with selection or whole file (GAP-05). The model never supplies a path.
  2. Request: instruction, base snapshot text (bounded by CAP-22), and its SHA-256.
  3. A new backend route with an edit prompt. The route form (non-streaming JSON, or the stream aggregated) is fixed in the contract and must not assume disconnect cancellation (GAP-13).
  4. Response contract per 06 §5.2 in the format MS-06 chose: `contract_version`, `proposal_id`, `summary`, `edits` of `{original, replacement}`.
  5. Extension validation: schema, edit count and bytes, each `original` unique within the authorized range, no overlap, no empty `original`, line endings preserved. Failures give the typed errors in 06 §5.4 and a plain-text fallback.
  6. Proposal state up to PREVIEW_READY (06 §5.3).
- **Out of scope:** diff UI, apply, multi-file, new files, tool calling, streamed proposals, auto-format.
- **Capabilities:** CAP-29, 30, 33 (eligibility check), 39.
- **Modules affected:** backend `schemas.py`, `prompt.py`, `main.py`; extension `client.ts`, `extension.ts`, `webview.ts`; one new pure validation module (justified: security-critical and unit-testable); tests.
- **Depends on:** MS-02 (log tests exist before a new code-carrying route), MS-03, MS-04, MS-06.
- **Security checks:** the target is the user's active editor file and passes CAP-15 policy; model output is untrusted; unknown fields and any path field are rejected; proposal IDs are not authorization; logs carry metadata only.
- **Automated tests:** validation table (valid, malformed JSON, unknown fields, duplicate original, missing original, overlap, empty original, oversize, CRLF versus LF, Unicode, a model-supplied path rejected); candidate equals base with replacements applied exactly; route contract tests; a static gate proving no write API is imported.
- **Manual verification:** real-model cases from the MS-06 suite; malformed output falls back to text; hash the target file before and after.
- **Acceptance:** 100 % of negative cases fail closed with a typed code; file hashes are unchanged after every run; valid proposals yield exactly the candidate text (tests); the real-model validity rate is reported (a threshold applies only if the owner set one).
- **DoD:** DoD-Common. Require §9.5 L-05, L-06 and L-08 proposal/validation diagnostics, with passing creation/rejection, typed validation-failure, correlation and zero-content-leak tests; no preview or writes.

#### MS-08 — Native diff preview (no write)
- **Objective:** Show the entire proposed change in VS Code's own diff editor, still without writing.
- **Scope:** a read-only virtual-document provider (custom scheme) for the proposed text and for the original **snapshot**; `vscode.diff`; show summary and counts; clean up on reject or close; one proposal per target; mark a proposal stale when the document version, target or workspace changes; a **Reject** action. **No Apply exists in this milestone.** The approval surface will be a native VS Code action, not a webview control (GAP-08).
- **Out of scope:** apply, hunk-level approval, multi-file.
- **Capabilities:** CAP-31, 10.
- **Modules affected:** `extension.ts`, a new proposal module (state and content provider), `webview.ts`, `package.json` (commands if needed), tests.
- **Depends on:** MS-07.
- **Security checks:** virtual documents are not writable and the scheme is not registered for real files; the diff is never truncated; proposal IDs are held by the host and cannot be forged from the webview.
- **Automated tests:** provider registration and disposal; state transitions; large diff; Unicode and CRLF; stale detection on a version change; reject leaves the file system unchanged (snapshot compare).
- **Manual verification:** open the diff, edit the file, confirm it is marked stale, close and reopen repeatedly.
- **Acceptance:** provider content equals the candidate and snapshot exactly (test); reject or close performs zero writes; stale detection works.
- **DoD:** DoD-Common. Require §9.5 L-05, L-06 and L-08 diff-preview, rejection/close and stale-refusal diagnostics, with passing event/correlation and zero-diff-content-leak tests; no apply.

#### MS-09 — Write-path security gate
- **Objective:** Prove the safety properties **before any write code exists**.
- **Scope:** the write-path threat model; the **write-target policy** (CAP-33): `file` scheme only, inside the workspace root by real path, the read deny rules plus a **deny list for execution-adjacent files** (D-08) such as `.git/**`, `.vscode/**`, CI workflow files, lockfiles and secret-named files; the apply invariants written as tests (stale hash, version mismatch, symlink swap, protected path, extension reload, concurrent proposals, simulated apply failure); adversarial fixtures (a file comment telling the model to change the target or run a command); webview spoof messages must not trigger apply (SEC-17).
- **Out of scope:** implementing apply.
- **Capabilities:** CAP-47, 54, 33.
- **Modules affected:** tests and docs; the policy as a pure function with its matrix.
- **Depends on:** MS-08 and owner decision D-08 on write-target policy.
- **Security checks:** this milestone is the check.
- **Automated tests:** the policy matrix; spoofed webview messages ignored at the host boundary; the apply-invariant tests exist and run against a stub that always refuses.
- **Manual verification:** an owner walk-through of the threat model.
- **Acceptance:** the threat model is owner-approved; the policy matrix passes; **the owner opens G-WRITE in writing**.
- **DoD:** DoD-Common, plus the written gate decision. Require §9.5 L-05, L-06 and L-08 write-policy refusal diagnostics, with passing protected/stale/spoofed-request security tests asserting typed refusal, correlation, zero content/path leakage and zero writes against the refusing stub; no production apply functionality.

#### MS-10 — Approval and guarded apply
- **Objective:** Apply exactly the reviewed change after explicit approval, and only if nothing changed.
- **Scope:** native **Apply** and **Reject** actions; approval bound to proposal ID, target URI, base SHA-256, document version and candidate SHA-256. At apply, re-resolve the target under CAP-33, check that the document is not dirty against the base (per D-07), that the version and hash still match, and that the candidate hash equals the previewed one. Apply with `vscode.workspace.applyEdit` as a single-file `WorkspaceEdit`. Check the returned result and verify post-apply text equals the candidate. Report truthfully: applied, refused as stale, or failed. Per D-09 the edit changes the **editor buffer** and the user saves; the extension does not write to disk itself **[P]**. No `auto_apply` option exists anywhere.
- **Out of scope:** multi-file, new files, formatting, Git commits, terminal.
- **Capabilities:** CAP-32, 34, 31, 10.
- **Modules affected:** the proposal module, `extension.ts`, `webview.ts`, tests.
- **Depends on:** MS-09 with G-WRITE open, plus explicit D-07/D-09 decisions for the affected buffer/apply/save semantics.
- **Security checks:** default deny; the webview cannot trigger apply; no filesystem write call in the extension (static gate); no server-issued approval token.
- **Automated tests:** SEC-11, 12, 13, 17; stale document; unsaved changes; two concurrent proposals; `applyEdit` returning false; reject leaves byte-equal files; no other file changed (workspace snapshot compare).
- **Manual verification:** end-to-end with the real model; Undo restores the base; edit during preview is refused; reloading the extension drops the pending proposal.
- **Acceptance:** every negative case refuses with zero document change; the positive case yields buffer equal to the candidate and Undo returns the exact base; the static gate finds no filesystem write call; the Claude Code review of the write path has no unresolved Critical or High finding.
- **DoD:** DoD-Common, plus **G-WRITE evidence** attached. Require §9.5 L-05, L-06 and L-08 native approval/rejection, guarded apply, stale/security refusal and apply-failure diagnostics, with passing event/correlation and zero-content-leak tests matching actual buffer outcomes.

#### MS-11 — V1 release candidate
- **Objective:** A documented, reproducible, reversible V1.
- **Scope:** documentation sync (`ARCHITECTURE.md`, `LIMITATIONS.md`, `VERIFICATION.md`, `README.md`); a compatibility statement for `/v1/chat`, the stream route and the edit route, with a clear extension/backend mismatch error (GAP-12); a local setup and troubleshooting runbook; the full regression (both suites plus the manual end-to-end script); the Section 13 gate checklist; a known-limitations list; rollback by restoring the previous extension package and backend tag.
- **Out of scope:** any new feature.
- **Capabilities:** CAP-59, 60, 61, 12; completion also requires CAP-56 evidence from MS-CI (primary implementation ownership remains MS-CI).
- **Modules affected:** docs; small version-check code if the owner approves.
- **Depends on:** MS-02, MS-05, MS-10 and MS-CI; CI is mandatory before V1 release completion.
- **Security checks:** the full SI-01…SI-10 pass; static gates clean.
- **Automated tests:** everything above, executed; the §9.5 L-01…L-09 end-to-end fault-injection, correlation, bounded-log and confidentiality matrix covers every completed V1 feature, including history and edit paths.
- **Manual verification:** the end-to-end script on a clean machine profile; accessibility checks (keyboard, themes, narrow view).
- **Acceptance:** all QG items have attached evidence; §9.5 diagnostic coverage/localization and zero-disclosure tests pass and the §9.6 capability evidence is complete; no open Critical or High Claude Code finding without an owner decision. In addition, **G01, G02, G03, G04, G05, G06, G07, G08, G09, G10 and G11** in §9.6 and C07-REV-GUI-01 are mandatory MS-11 acceptance requirements. All require recorded results before V1 closure, any pilot or organizational deployment; the transfer is not a PASS or security/automated-test waiver.
- **DoD:** DoD-Common, plus the release labelled "independent personal project, local, single-user"; any RISE adoption requires separate organizational approval.

#### MS-CI — CI gate (parallel track; mandatory for V1 completion)
- **Priority:** P0 — mandatory for V1 completion, not an optional quality improvement.
- **Owner decision:** CI is a required V1 completion gate. Runner placement under D-18 remains an owner decision; no CI implementation or configuration is authorized by this documentation correction.
- **Objective:** Regressions block integration.
- **Scope:** separate Python and TypeScript jobs (backend tests; `tsc` and the extension tests, using the lockfile); no secrets; the log-leak tests included once MS-02 exists; static gates (forbidden APIs); package artifacts tagged with the commit SHA; no automatic deployment. Include supply-chain/dependency-audit coverage using existing facilities: inspect pinned manifests/lockfiles, dependency provenance and available direct/transitive vulnerability/license audit evidence; record inputs, versions, limitations, findings and their disposition. No new infrastructure, technology, dependency installation or external disclosure is authorized by this documentation requirement.
- **Out of scope:** release automation, metrics.
- **Capabilities:** CAP-56.
- **Modules affected:** CI configuration only.
- **Depends on:** MS-00 (COMPLETE) and **D-18** (runner placement: the remote is `github.com`). MS-CI remains not started by this closure.
- **Security checks:** no confidential code on a runner the owner has not approved; no tokens in logs.
- **Automated tests:** a deliberately failing test blocks the change.
- **Acceptance:** the blocking behaviour is demonstrated once; artifacts trace to a commit. Required supply-chain/dependency-audit evidence and finding dispositions are recorded; unavailable mandatory audit evidence blocks MS-CI completion rather than being treated as PASS.
- **DoD:** DoD-Common.

### 12.2 V2 milestones (conditional on MS-12)

| ID | Objective | Scope | Out of scope | CAPs | Modules | Depends on | Security checks | Automated tests | Manual verification | Acceptance | DoD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **MS-12** | A data-based go or no-go for model tool calling. | The tool suite in the MS-06 harness: 20–30 predefined tasks plus negative and injection cases, repeated runs, on the approved model, against thresholds fixed by the owner beforehand (D-11). Records tool choice, argument validity, refusal, grounded answers, loops, latency. | Any product code. | CAP-45 | harness only | MS-06, D-01, D-11 | Synthetic repository with fake secrets only. | Scoring functions. | Repeat key cases to expose nondeterminism. | A report with raw counts and an owner-signed GO, LIMITED GO or NO-GO. | DoD-Common |
| **MS-13** | Read-only tools the model may *propose*. | Registry for `search_files` and `read_file` (strict JSON schema, unknown keys rejected, maximum lengths, typed denials); an extension-side router that calls the existing CAP-15 and CAP-17 code; per-turn budgets (calls, bytes); the Ollama adapter gains tool-call parsing and a `tool` role (inside the adapter only); `tool_call` and `tool_result` events added to the versioned stream. | The loop, write tools, shell, network tools. | CAP-35, 39, 02 | `base.py`, `ollama.py`, `schemas.py`, `main.py`, `client.ts`, `extension.ts`, `workspace.ts` (callers only) | MS-12 GO, MS-11 | Model arguments are untrusted; no second policy; denial is final and repeats are denied again. | Unknown tool, extra args, `..`, absolute path, `.env`, symlink, budget exhaustion, injection fixtures. | Real-model read tasks. | Zero bypasses in the suite. | DoD-Common |
| **MS-14** | A bounded multi-step loop. | An extension-host controller with a reduced state set (preparing, awaiting model, executing tool, completed, failed, cancelled); step limit (start 5), invalid-call limit (start 2), duplicate-call detection, wall-clock and idle timeouts; cancel at any step; one task per view; a final summary when the budget is exhausted. | Planning beyond one step, parallel tools, persistence. | CAP-36, 37 | `extension.ts`, new controller module, tests | MS-13, MS-01 | No retries of mutating actions (none exist); stale events ignored. | Scripted fake provider; finite termination across failure modes; Stop during model and during tool. | A two-tool investigation with a grounded answer. | Every exit gives one terminal state. | DoD-Common |
| **MS-15** | Visible and controllable agent activity. | A step feed (proposed, awaiting, running, ok, failed, cancelled); a step counter from real limits; the read-tool approval policy per D-11 (per task, per call, or visible auto-read); Stop; any write routes through MS-10 only. | Blanket approval, background runs. | CAP-14 | `webview.ts`, `extension.ts` | MS-14, MS-10 | Approval is native and never inferred from text. | UI state tests. | Keyboard and screen-reader pass. | Every model action is visible and bounded. | DoD-Common |
| **MS-16** | A V2 release gate. | The adversarial suite (injection in comments, README, file names and tool output; repeated denied requests; step exhaustion; cancel mid-tool; stale events); an agent task benchmark (success, steps, latency, cancel success); a security review; the V2 go or no-go memo. | New features. | CAP-54, 45 | tests, docs | MS-15 | G-AGENT. | The suite above, executed. | Pilot tasks on real hardware. | Zero policy bypasses; the memo has owner sign-off. | DoD-Common |

### 12.3 Enterprise milestones

| ID | Objective | Scope | Out of scope | CAPs | Modules | Depends on | Security checks | Automated tests | Manual verification | Acceptance | DoD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **MS-E0** | Decisions, threat model, governance baseline. | Record the Section 15 answers; the full threat model (network, identity, multi-user); named owners; model inventory with digest and licence; data classification; secret-handling policy; CI runner decision; owner approval to revise the prototype constraints (D-22). | Code. | CAP-47, 51, 53 | docs | none (can start now) | The model covers every boundary in 08 §3. | none | Owner and security review. | Each critical asset has an owner; open items are tracked. | DoD-Common |
| **MS-E1** | **Remote access gate (G-REMOTE).** | An explicit remote mode with fail-closed startup (refuse a non-loopback bind without authentication, TLS and an allowlist); extension policy requiring `https`, an allowlisted host, no redirect, no certificate bypass; token in `SecretStorage`; authentication on every route except minimal `/health`; 401 and 403 envelopes; the backend→inference allowlist relaxed only by an explicit setting; model and endpoint allowlist with startup validation. | SSO design before D-03, multi-user quotas. | CAP-48, 49, 50, 42 | `config.py`, `main.py`, `client.ts`, `extension.ts`, `package.json`, tests | MS-E0, MS-01, MS-02 | Loopback stays the default; tokens are absent from the webview, logs, errors and the package. | SEC-05…SEC-08 (LAN bind without auth refused; invalid certificate refused; redirect refused; unauthorized call refused); expired token; wrong host; token not in logs. | A test environment with the real internal CA. | All negative paths refuse; the loopback flow still works; the owner signs after independent security review; RISE security sign-off is additionally required only for proposed RISE adoption. | DoD-Common, plus G-REMOTE evidence |
| **MS-E2** | A repeatable deployment. | Environment definitions; a deployment checklist; install, start, stop and rollback procedures; stateless recovery; a rollback drill. | Auto-deploy. | CAP-58 | docs, scripts if approved | MS-E1 | Non-loopback only after G-REMOTE. | none | A second person follows the runbook. | The drill restores the previous release. | DoD-Common |
| **MS-E3** | Capacity and concurrency from data. | Benchmarks at 1, 2 and N concurrent clients; separate queue wait from inference time; decide fail-fast versus a bounded queue; per-user caps only if identity exists; queue cancellation semantics. | A queue without a measured need. | CAP-46, 08, 09 | `main.py`, `ollama.py`, tests | MS-E1, D-15, D-16 | No source text in any durable queue. | Saturation and cancellation tests. | Load run on the intended GPU. | A decision record with measurements. | DoD-Common |
| **MS-E4** | Multi-user isolation and audit (G-MULTIUSER). | The authenticated principal in logs and an audit trail (fields in 08 §8.8, separate from operational logs); isolation tests (no cross-user mix-up of requests, replies or any shared state; review the shared provider cache, `factory.py:9`, `ollama.py:45-46`); SEC-14 applied to any server-side state. | Enterprise IAM platform. | CAP-52, 48 | `main.py`, tests | MS-E1, MS-E3 | The audit holds no code, prompts or tokens (tested). | Two-user concurrency and isolation. | Pilot users. | An administrator can attribute actions without reading code. | DoD-Common |
| **MS-E5** | Operable by someone else. | Health and readiness wired to monitoring; runbooks (setup, troubleshooting, incident handling, upgrade, rollback); the compatibility matrix; a dependency and model review cadence; exception register. | A metrics stack unless justified. | CAP-60, 59, 53, 62 | docs | MS-E2, MS-E3, MS-E4 | Retention and access under owner-approved policy; RISE rules additionally apply only for proposed adoption. | none | A new maintainer completes install, diagnosis and rollback. | The scripted incident exercise passes. | DoD-Common |
| **MS-E6** | Enterprise acceptance. | The full SEC suite on the deployed topology; a security review; an evidence report; owner sign-off after independent review; named RISE sign-off only for proposed RISE adoption. | New features. | CAP-54, 47 | tests, docs | MS-E5 | All hard gates open and recorded. | Executed on the deployed system. | Review on the real topology. | No unresolved Critical or High finding without written risk acceptance. | DoD-Common |

---

## 13. Security and Quality Gates

### 13.1 Quality gates (every milestone)

| ID | Gate | Evidence required |
|---|---|---|
| QG-01 | Automated tests pass. | Command, commit, environment and pass/fail/skip counts, as executed. |
| QG-02 | Existing functionality remains compatible. | The pre-existing suite still passes; `/v1/chat` legacy payloads give identical results. |
| QG-03 | Security invariants intact. | SI-01…SI-10 below. |
| QG-04 | No unauthorized file operations. | Static gate: no filesystem write, no `child_process`, no `WorkspaceEdit` outside MS-10's reviewed code; negative tests pass. |
| QG-05 | No external cloud AI dependency. | Static check: only loopback or approved endpoints in sources, configuration and packaged files. |
| QG-06 | No confidential code or prompts in logs. | The log-capture sentinel test, **executed** (exists from MS-02). |
| QG-07 | Errors and cancellation behave predictably. | Fault-injection cases each end in exactly one visible terminal state; no stuck busy indicator. |
| QG-08 | Documentation reflects the implementation. | `ARCHITECTURE.md` and `LIMITATIONS.md` match the code at the pinned commit; unimplemented features are labelled. |

### 13.2 Security invariants

| ID | Invariant | State today |
|---|---|---|
| SI-01 | No cloud AI or external inference endpoint. | Holds [V] for sources reviewed |
| SI-02 | The backend never opens a path supplied by a client. | Holds [V] (`schemas.py:24`, no file code in backend) |
| SI-03 | The extension is the only reader and writer of workspace files. | Holds [V] |
| SI-04 | No path, command or tool name from the model is used without validation. | Holds trivially (no model tools) |
| SI-05 | No write without explicit native approval bound to hashes. | Holds trivially (no writes) |
| SI-06 | No shell or terminal execution anywhere. | Holds [V] (grep) |
| SI-07 | No prompts, code, tokens or transcripts in logs. | Holds by absence; **untested** |
| SI-08 | Loopback by default; non-loopback only through the gated remote mode. | **Partly**: backend bind is convention (PVC-1) |
| SI-09 | Defaults fail closed. | Holds for reads |
| SI-10 | Strict CSP, no external assets, model text rendered as text. | Holds [V] (`webview.ts:6,75`) |

### 13.3 Milestone gate summary

| Milestone | Gate to **enter** | Gate to **close** |
|---|---|---|
| MS-01 | MS-00 COMPLETE; bounded C07 contract/authorization recorded; owner-accepted 2026-11-27 (verification §6) | CLOSED — Owner-approved, 2026-11-27; final Claude PASS reported under approved R1–R7 (verification §11); G01–G11 remain UNVERIFIED MS-11/V1 requirements |
| MS-02 | MS-01 closed | Sentinel test passes on all paths |
| MS-CI | MS-00 complete; owner D-18 runner/artifact placement and separate authorization | Deliberately failing tests block integration; both-language jobs and required checks pass; artifacts trace to a commit; required before V1 closes |
| MS-07 | MS-02, MS-03, MS-04, MS-06 closed | Zero writes proven |
| MS-10 | **G-WRITE open** (MS-09, owner in writing) | Write-path review has no unresolved Critical or High |
| MS-13 | MS-12 GO | Injection suite passes |
| MS-E1 | MS-E0 decisions D-02…D-05 | **G-REMOTE** opened by the owner after independent security review; RISE sign-off additionally only for proposed adoption |

---

## 14. Risk Register

Severity assumes the system as planned. "Basis": V = verified in source, I = inferred, U = unverified.

| ID | Risk | Severity | Basis | Mitigation | Milestone |
|---|---|---|---|---|---|
| R-01 | Relaxing the loopback checks carelessly exposes an unauthenticated API holding source code. Backend bind is not enforced in code. | Critical | V | Gated remote mode; fail-closed startup; no relaxation before MS-E1. | MS-E1 |
| R-02 | The write path introduces a destructive capability. | Critical (if validation is incomplete) | I | MS-09 gate before MS-10; hash-bound native approval; fail closed. | MS-09, MS-10 |
| R-03 | An approved edit to an execution-adjacent file (`.vscode/tasks.json`, `package.json` scripts, CI workflow, git hook) causes code execution later. | High | I | Deny list in the write policy; owner decision D-08. | MS-09 |
| R-04 | Upstream cancellation may not free the GPU. | High | V for baseline continuation; U for general GPU-stop timing | MS-00 observation complete (D01/D02); C07 B1 records isolated inference-task cancellation, not exact GPU-end timing or shared-instance termination. Those limits remain UNVERIFIED (verification §6). | MS-01 |
| R-05 | The model's structured-edit or tool-call reliability is poor. | High | U | MS-06 and MS-12 measurements; explain-only fallback; no loop without GO. | MS-06, MS-12 |
| R-06 | Secrets in ordinary files are sent to the model. Only names and a private-key marker are checked. | High on a shared server | V | D-12 policy decision; never claim full detection. | MS-03, MS-E0 |
| R-07 | Editor context is on by default, which is implicit sharing on a shared server. | Medium to High | V | D-06; default off for non-loopback. | MS-03 |
| R-08 | Prompt injection makes answers or proposals misleading. | Medium | I | Data fencing exists; full diff review; no action from model text. | MS-07, MS-16 |
| R-09 | History and edits break the single-turn limits (`main.py:19-21`, `schemas.py:6,96`). | Medium | V | Limits table (GAP-01) before MS-05 and MS-07. | MS-03, MS-05 |
| R-10 | The token pre-check may double prompt evaluation and slow first token. | Medium | V for sampled overhead; U for representative first-token impact | MS-00 sampled baseline recorded (GAP-06); broader MS-06 measurement remains pending. Do not remove without data. | MS-00 (COMPLETE), MS-06 |
| R-11 | Transcript is lost whenever the view is re-resolved. | Medium (UX) | V | Host-owned store. | MS-04 |
| R-12 | MS-00 baseline evidence, independent review and owner closure are complete; supplementary limits remain and there is no CI. | High (process) | V | Preserve evidence limits; MS-CI still needs D-18 and separate authorization. | MS-00 (COMPLETE), MS-CI |
| R-13 | Logging will be added with no leak test in place. | High as logging grows | V | Sentinel tests before any new code-carrying route. | MS-02 |
| R-14 | Windows, Linux and remote-host behaviour is unverified, and symlink flags may be absent. | Medium to High if in scope | I | D-17; test matrix before claiming support. | MS-03, MS-E0 |
| R-15 | DNS rebinding from a browser to the local port (no Host check, no authentication). | Low to Medium | I | Host allowlist. | MS-02 |
| R-16 | Hosted CI exposes confidential code or metadata (remote is `github.com`). | Medium | V | D-18; no confidential code on unapproved runners. | MS-CI |
| R-17 | The timeout bounds the whole adapter exchange; any server-side queue contribution is unverified. | Medium | V for timeout scope; U for queue contribution (`ollama.py:55`) | Separate timings; fail-fast cap. | MS-02 |
| R-18 | The plan sprawl (nine documents, 78 work packages) leads to duplicated or over-built features. | Medium | V | This consolidation; one owner per capability; card-by-card control. | all |
| R-19 | The shared provider instance and its cached window may behave differently with many users. | Low | I | Review in isolation tests. | MS-E4 |
| R-20 | Line references drift from the code over time. | Low | I | MS-00 reference audit/corrections complete; re-verify affected citations after future source changes. | MS-00 (COMPLETE); ongoing |

---

## 15. Owner Decision Register and conditional RISE adoption decisions

**Historical requirements** C-01…C-09 remain in Section 3.1 with their original provenance and current applicability notes. D-01…D-23 are owner decisions for the personal project; adopted portions and open particulars are distinguished below. RISE-specific decisions apply only to proposed adoption. "Blocks" identifies the affected stage, not blanket permission to start work.

**Prospective team applicability:** the original entries/defaults below remain historical planning context; proposed team delivery and its decision gates are in [§18.8](#188-decisions-external-blockers-and-release-gates), pending owner acceptance. D-11's former V2-only allocation is proposed to become required first-team-release read-only Agent evaluation/approval policy (T14/T15/T17/T23), with the mandatory target NO-GO gate retained. D-18's GitHub reference remains the inspected remote fact; the proposed GitLab hosting/migration/runner decision belongs to T02, not an already completed migration. D-20 runtime model-list/switching UI remains deferred (CAP-43); configurable provider/model selection in T06 is distinct. D-21 leaves the actual RISE runtime undecided; a vLLM/alternative-runtime switch remains conditional and separately authorized, not an Ollama-only final target. None of these prospective interpretations records owner acceptance or changes historical decisions.

**Stage-specific decision dependencies:** D-01/D-11 are required before MS-12 model evaluation; D-06/D-07 govern affected MS-03 context behavior; D-12 must be decided for the MS-03 secret-policy disposition. D-08 governs MS-09 target-policy work; D-07/D-09 govern MS-10 apply semantics. D-10 is required for the MS-06 final GO/fallback decision and dependent MS-07 scope, not a reason to repeat completed baseline measurements. D-18 placement governs MS-CI. D-13 governs diagnostics policy/retention beyond approved safe defaults; no persistent logging is enabled by a default. Deployment/claim decisions retain their stated gates; no owner decision is inferred from a technical dependency.

| ID | Decision | Status | Default until decided | Blocks | Raised by |
|---|---|---|---|---|---|
| D-01 | Production inference engine; approved model(s) with exact tag or digest and licence; download process. | Open | Ollama with `qwen2.5-coder:7b` (prototype only) | Deployment; implementation of MS-12 (needs the approved model) | 02, 04, 05, 07, 08, 09 |
| D-02 | Topology: workstation, shared server, Remote-SSH host or dev container; where the extension host runs and what `127.0.0.1` means there. | Open | Single-user loopback | Deployment (MS-E1, MS-E2) | 01–09 |
| D-03 | Identity mechanism: per-user tokens, SSO/OIDC or an identity proxy. | Open | No shared-server use | Deployment (MS-E1, MS-E4) | 01, 04, 07, 08, 09 |
| D-04 | Transport: TLS termination point, internal CA, allowed hosts, ports, proxy policy. | Open | Loopback plain HTTP only | Deployment (MS-E1) | 01, 04, 07, 08, 09 |
| D-05 | Data classification: may workspace code go to a shared internal server, and does attaching a file count as consent? | Open | Single-user local only | Deployment | 02, 03, 04, 08 |
| D-06 | Is editor context default-on or opt-in for the loopback prototype? (Today: on.) | Open | Keep on; show the summary | **Implementation (MS-03)** | 01, 02, 08 |
| D-07 | Dirty-buffer policy for context and edits: use the live buffer, or require a saved file. | Open | Label the source; require a non-dirty document for apply | **Implementation (MS-03, MS-07, MS-10)** | 02, 06, 08 |
| D-08 | Which files may be edited in V1; the deny list for execution-adjacent files; new files out of scope. | Open | One existing file; conservative deny list | **Implementation (MS-09)** | 06, 08 |
| D-09 | Apply semantics: change the editor buffer only (user saves) or also save. | Open | Buffer only | **Implementation (MS-10)** | 06 |
| D-10 | Edit-proposal quality threshold and fallback behaviour. | Open | Explain-only fallback if validity is low | **Implementation (MS-06, MS-07)** | 06, 07 |
| D-11 | Tool-calling go/no-go thresholds, and read-tool approval granularity (per call, per task, or auto with visibility). | Open | No agent | V2 only (MS-12, MS-15) | 05, 07, 01, 08 |
| D-12 | Secret-scanning policy: block, redact or override; patterns; owner of the rules. | Open — owner decision | Names plus private-key marker only | MS-03 policy disposition before closure; affected expansion/deployment | 02, 06, 08 |
| D-13 | Log content, retention and access; audit fields including whether paths are recorded. | Open particulars — owner decision | Approved safe defaults: no content, no paths, no transcripts; persistence off | Changes beyond safe defaults, persistence activation and deployment/audit (MS-E4) | 03, 04, 05, 08, 09 |
| D-14 | May conversations be persisted, and for how long? | Open | Off | Neither (blocks CAP-27 only) | 01, 03, 08 |
| D-15 | Expected concurrent users, latency expectations, queue policy (fail-fast or enqueue), fairness. The earlier "enqueue" preference is **provisional**. | Open | Fail-fast cap, no queue | Deployment (MS-E3) | 04, 07, 08, 09 |
| D-16 | GPU model and count, memory, number of model instances. | Open | None assumed | Deployment (MS-E3) | 07, 09 |
| D-17 | Supported platforms: macOS, Windows, Linux, Remote-SSH, dev containers, multi-root. | Open | macOS, local only | Claims and test matrix (not code) | 01–09 |
| D-18 | CI is mandatory for V1 completion (owner decision). Runner and artifact repository placement (hosted or self-hosted) remain to be selected; repository remote is `github.com`. | CI requirement adopted; placement open | Local trusted builds until runner approved | **Implementation (MS-CI); V1 closure requires completed CI** | 04, 09 |
| D-19 | Personal product/roadmap authority is the owner. Any delegated security, infrastructure or incident roles must be explicitly assigned; RISE roles apply only to proposed adoption. | Personal owner confirmed; delegation open | Owner retains final authority; no employee/management decision-maker inferred | Applicable role assignments before deployment (MS-E0, MS-E2) | 08, 09 |
| D-20 | Is runtime model switching required? | Open | Fixed model | Neither | 01, 07 |
| D-21 | Is an alternative engine (vLLM) needed? | Open | Ollama only | Neither (depends on D-01) | 07 |
| D-22 | Owner approval to revise the prototype constraints in the cards doc (loopback only, no authentication platform) for the Enterprise track. | Open | Constraints stay | Deployment (starts MS-E1) | 04, 08 |
| D-23 | Minimum supported VS Code version (`package.json:9` is `^1.141.0`) and the accessibility standard. | Open | `^1.141.0`; manual checks | Claims (MS-11) | 01 |

---

## 16. MS-01 disposition and next authorization boundary

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27).

**Historical recommendation (2026-11-16; superseded):** MS-01 streaming/cancellation was recommended after MS-00, subject to a frozen contract, explicit owner authorization and a bounded C-09 decision. The rationale and verification criteria below are retained as the original plan, not new execution evidence.

**Historical rationale for choosing MS-01 first (2026-11-16).**
- It is the largest user-visible gain per unit of risk. The reply today arrives all at once after up to 120 s of silence (`ollama.py:55`, `webview.ts:75`).
- It forces the decisions every later feature reuses: the versioned event contract, request correlation, the cancel semantics and the in-flight rule. Edits, history trimming and tool calls all report through it.
- It needs no RISE decision. Every other candidate either waits on one (Enterprise) or on this contract (history, edits).
- All nine plans either start with it or defer to it (CONF-11).

**MS-00 dependency satisfied.** The canonical suites passed (122 Python, 121 TypeScript); disconnect continuation and token-count overhead have baseline evidence. MS-00 is **COMPLETE** following independent Claude PASS and project-owner closure approval (`docs/VERIFICATION.md` §5.10). That MS-00 closure did not authorize MS-01; its later bounded authorization is in the C07 contract and owner acceptance is now recorded in verification §6. Neither decision authorizes MS-02 or later work.

**Measurable value.**
- Time to first visible token, recorded before and after.
- Stop-to-generation-end time, recorded, with an explicit yes or no on whether upstream generation actually stops.
- Zero overlapping sends; zero stuck busy states in the fault-injection set.

**Existing modules affected.** `llm/base.py`, `llm/ollama.py`, `main.py`, `schemas.py` (event models), `client.ts`, `extension.ts`, `webview.ts`, `view.ts`, plus tests.

**Explicitly out of scope.** History; edits and diff; tools and agents; authentication, TLS and any non-loopback use; the backend cap, queue and logging overhaul (MS-02); Markdown rendering; removing the token pre-check; new dependencies; changing `/v1/chat`.

**How completion is verified.**
1. Tests that were executed (counts reported), including the new parser, state-machine, fake-provider and disconnect tests.
2. The listed manual real-Ollama runs, with the measurements recorded.
3. An independent Claude Code read-only code, security, and architecture review, and the owner's PASS.
4. `LIMITATIONS.md` updated to match.

---

## 17. References to the Nine Development Plans

| # | File | Sections of this master plan that depend on it |
|---|---|---|
| 01 | `docs/development-plan/01_USER_INTERFACE.md` | §5, §6 (CAP-10…14), §8 (CONF-11, PVC-4, PVC-5), MS-01, MS-04, MS-08, MS-15 |
| 02 | `docs/development-plan/02_WORKSPACE_CONTEXT.md` | §6 (CAP-15…22), §8 (CONF-02, CONF-09, CMPLX-01, GAP-01…03), MS-03, B-1 |
| 03 | `docs/development-plan/03_CONVERSATION_MEMORY.md` | §6 (CAP-23…28), §8 (CONF-06, GAP-02, GAP-04), MS-04, MS-05 |
| 04 | `docs/development-plan/04_API_COMMUNICATION.md` | §6 (CAP-01…09, 49), §8 (CONF-01, CONF-05, CONF-06, PVC-1), MS-01, MS-02, MS-E1 |
| 05 | `docs/development-plan/05_AGENT_ORCHESTRATION.md` | §6 (CAP-36…38), §10, §8 (CONF-04, ORD-01, CMPLX-03), MS-12…MS-16 |
| 06 | `docs/development-plan/06_TOOLS_CODE_EDITING.md` | §6 (CAP-29…35), §8 (CONF-05, CONF-07, CONF-12, GAP-05, GAP-07, GAP-08), MS-07…MS-10 |
| 07 | `docs/development-plan/07_MODEL_INFERENCE.md` | §6 (CAP-39…46), §8 (CONF-03, CONF-10), MS-01, MS-05, MS-06, MS-12 |
| 08 | `docs/development-plan/08_SECURITY_GOVERNANCE.md` | §6 (CAP-47…54), §11, §13, §8 (CONF-07, CONF-08, CONF-09, SC-01…SC-08), MS-09, MS-E0…MS-E6 |
| 09 | `docs/development-plan/09_OPERATIONS_RELIABILITY.md` | §6 (CAP-55…62), §8 (CONF-01, CONF-10), MS-00, MS-02, MS-CI, MS-E2…MS-E5 |

**Other references:** `docs/ARCHITECTURE.md`, `docs/LIMITATIONS.md`, `docs/VERIFICATION.md`, `RISE_LOCAL_AI_ASSISTANT_6_CARDS.md`, `AGENTS.md` and `CLAUDE.md` (tracked at inspected HEAD; the separate V1 draft is untracked).

---

## 18. RISE team delivery revision — DRAFT

**Status: PLANNED / NOT AUTHORIZED.** The owner authorizes preparation of this documentation, not acceptance of these changes or implementation of any card. Independent Claude review is complete and returned **PASS**, as reported by the owner. Master Plan §18 and the proposed team-development baseline remain **DRAFT / NOT OWNER-ACCEPTED**; team governance is inactive, and all new cards remain **PLANNED / NOT AUTHORIZED**. Baseline HEAD: `7a6c0aa6c280f279dfeb192b247992f3c1761e02`. The approved final testing decision uses mocks/FakeProvider, our real local model and the actual RISE server; this is the actual owner testing decision in the team integration request; historical results retain their original scope.

### 18.1 Preserved baseline and first-release scope

C01–C07 implementation/evidence and MS-00/MS-01 closure remain intact; see [verification §11](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27). Source confirms `/health`, `/v1/model-info`, `/v1/chat`, `/v1/chat/stream`, bounded SSE/Stop, context/attachment guards, protected read/name search and an Ollama adapter. The provider factory is still hard-coded; structured tools, auth/policy, host history, edits, readiness/admission and CI remain missing. Historical records report Python 156 passed and later TypeScript 139/typecheck success; none are freshly rerun or RISE verification. G01–G11 remain UNVERIFIED under the [approved amendment](../tasks/C07_CLOSURE_AMENDMENT_PROPOSED.md) and [execution instructions](../VERIFICATION.md#12-pending-g01g11-manual-gui-execution).

The proposed first RISE release requires: existing chat/stream/Stop; individual authentication/token lifecycle; server-enforced project/tool permissions; secure remote transport and user/project/session isolation; New Chat, bounded history and context; read-only bounded agent with structured tools, protected listing/read/content search and Activity UI; manual single-file proposal/diff/Apply/Reject/Undo; safe diagnostics/readiness/admission; GitLab CI; actual RISE compatibility, GX10/multi-user performance, operational/security/integration verification. These requirements move the applicable former V2/Enterprise slices into required team delivery, not a new unapproved product implementation.

Conditional, excluded from this first release: automatic agent editing, agent-triggered tests, shell/commands, new/multi-file edits, web search/egress, transcript persistence, RAG/vector databases, and a switch to vLLM/another runtime. A new runtime is considered only when selected/justified and separately authorized; retaining an adapter seam does not approve any runtime. Fine-tuning, queues, background agents and additional infrastructure remain out of scope absent demonstrated need and separate approval.

### 18.2 Architecture and shared contracts

Preserve Extension → FastAPI → Provider Adapter → Inference Server. [Architecture](../ARCHITECTURE.md#proposed-rise-team-responsibilities) describes proposed responsibilities; [RISE team API v1](../contracts/RISE_TEAM_API_V1.md) is the sole draft cross-component contract. Both are unimplemented proposals. Extension host owns the bounded agent controller and local tools; backend owns authenticated project policy, per-operation permission and bounded run/resource accounting, not a second orchestration loop. No backend developer-filesystem access. Manual native write approval remains local and cannot be granted by model text, server policy or a webview message.

**Prospective revisions to A-03, A-04 and CMPLX-09 (effective only after owner acceptance):** A-03's stateless-backend rule continues for conversation orchestration/transcripts, which stay in host memory. Its narrowly scoped exception permits backend-owned, bounded, short-lived per-run tool observation/correlation state: at most four ordered call/result records, 96 KiB/run, 300 s lifetime, purge on terminal/invalidation/expiry, no database or durable recovery. The host remains the only Agent Engine. CMPLX-09's original rejection of wire session/step IDs is retained historically; new team routes require the contract's session/run/turn/call/sequence bindings for isolation and replay prevention, without adding arbitrary task IDs or changing legacy C07. A-04 means one common versioned envelope for new conversation and Agent streams with discriminated applicable event subsets, one neutral provider interface (protocol differences confined to adapters), one budget policy and one file-safety policy. Frozen C07 remains an explicitly separate compatibility protocol, never implicitly widened.

Keep C07 chat payloads/events/bounds frozen; new conversation/Agent routes use the [shared team stream envelope](../contracts/RISE_TEAM_API_V1.md#shared-team-stream-envelope-v1). Provider selection/model/endpoint/transport are configurable for supported adapters; identical protocol plus validated semantic capabilities should need configuration only. Different protocols stay inside isolated adapters. Retain generate/stream compatibility; add only justified capability/readiness/counting/structured-turn types. Supported/unsupported/unknown capability claims identify model/runtime/profile and mock/local/RISE evidence. Unknown required capability disables the operation; no Qwen/Ollama assumption, silent fallback or universal framework. Route/type implementation ownership is recorded once in the [contract ownership map](../contracts/RISE_TEAM_API_V1.md#route-and-contract-ownership).

### 18.3 Testing and evidence

| Tier | Purpose | Acceptance boundary |
|---|---|---|
| Deterministic mocks/FakeProvider | Schemas, permissions, parser, lifecycle, injected faults, budgeting, file/write safeguards and regression | Preserve existing tests/evidence. PASS establishes only executed cases, not real-model or RISE behavior. |
| Real local model | Development integration, streaming/cutoff, tool/edit evaluation, context, cancellation and recovery on our installed approved model | Record actual model/runtime/digest/build/configuration; local GO is scoped to development, never RISE GO. No silent download. |
| Actual RISE model/server | Compatibility, capabilities, auth/TLS/security, context, tool/edit behavior, GX10 timing/cancellation, isolation/concurrency and release | Required real evidence at T11b/T23/T24/T26/T27. No mock/local substitute. Missing access blocks the affected gate; independent work may proceed. |

Every card records exact commands/cwd, environment, counts/failures/skips, tested source/package/profile identity, observation method, tier and limits. Model-independent work need not wait for RISE. Applicable original tests, §9.5 L-01–L-09, §13 quality/security requirements and independent review remain mandatory; splitting a card does not waive them. RISE-specific data/endpoint permissions are separate from test authorization. A model lacking a capability is unsupported for that profile, not proof every server lacks it. T14 scoring/local evaluation can proceed independently; its actual RISE runs conditionally require T11b and may supply the real profile GO used by T15/T17/T19. T23/T24 still require complete RISE evidence. No mock substitutes for this gate. No application tests, model contacts or services are authorized by this documentation task.

**Extension manifest authority:** [vscode-extension/package.json](../../vscode-extension/package.json) and its adjacent lockfile are authoritative for extension dependencies/scripts and future T02 CI; run extension commands from `vscode-extension/`. The root `package.json` is retained as a separate npm scaffold/tooling manifest: its test script is a placeholder, with no root application entry or TypeScript build configuration. The owner-authorized FA-13 correction removes only its unused `@types/vscode ^1.144.0` declaration and matching lock entry. The extension stays at `~1.140.0` typings and engine `^1.141.0`, with no version upgrade or new package installation. Existing unused root-installed typings are not extension dependencies. D-23/CI review still governs supported-runtime/GUI evidence; compilation and automated tests alone do not prove every supported VS Code environment.

### 18.4 Capability-to-card traceability

This current static/planned map supplements the historical 62-capability inventory. CAP-63 adds server project policy; existing capabilities are extended, not duplicated. Source-confirmed means read in source, not a new runtime PASS. All referenced team cards remain planned.

| Requirement | Baseline | Existing CAP / implementation | Proposed delivery cards |
|---|---|---|---|
| Chat, bounded streaming, Stop/cutoff/stale suppression | Existing | CAP-01–06/10/40; C01–C07 | Preserve; T03/T10/T11b/T24 verify new integration |
| Selected/whole-file context and attachment safeguards | Existing; team semantics partial | CAP-15–17/19/21/22; C04/C05 | T04/T12/T24 |
| Filename discovery and protected file reads | Existing; model router missing | CAP-15/17/35 | T13 |
| Individual authentication, generation, expiry, rotation/revocation | Missing | CAP-48/50 | T07/T09/T23 |
| Project membership/access levels/tool permissions | Missing | CAP-63 (new); CAP-35/48 | T08/T13/T15/T23 |
| TLS, remote endpoint/startup/credential protection | Missing | CAP-49/50 | T09/T11b |
| User/project/session isolation and safe audit | Missing | CAP-48/52/54 | T05/T08/T12/T23/T24 |
| New Chat and in-memory session lifecycle | Missing | CAP-23/26/10 | T05 |
| Multi-turn history, context limits/budgeting | Missing beyond single-turn preflight | CAP-24/25/39/41/22 | T06/T12 |
| Provider/model/server selection, neutral capabilities | Partial adapter seam only | CAP-39–42/46 | T06/T11a/T11b/T14/T23 |
| Structured tool-call/result protocol | Missing | CAP-35/39/02 | T15 |
| Bounded content search | Missing; promoted from optional B-1 | CAP-18 | T28 |
| Bounded agent, cancellation/recovery and outcomes | Missing beyond per-request lifecycle | CAP-36/37/61 | T16/T17 |
| Visible agent steps/permissions/results/errors | Missing beyond chat status | CAP-14/10/11 | T18/T24 |
| Edit generation/patch validation, no writes | Missing | CAP-29/30/45 | T14/T19 |
| Complete native VS Code diff | Missing | CAP-31 | T20 |
| Explicit Apply/Reject, state checks/Undo | Missing | CAP-32–34/47/54 | T21/T22 |
| Structured private diagnostics, timing/correlation | Partial request IDs/error log | CAP-57/51/06 | T03; later feature cards/T24 |
| Readiness and bounded concurrency/admission | Missing beyond liveness/timeouts | CAP-07/08/13 | T10/T23 |
| Model/runtime inventory, licences, approval roles and exceptions | Missing | CAP-53 | T01/T11a/T26/T27 |
| Alternative runtime switch (including vLLM experiments) | Conditional, not an initial-release permission | CAP-44 | Separate owner D-01/D-21 decision; T11b only if an approved target actually requires its protocol |
| GitLab CI, dependency audit and reviewed MRs | Missing | CAP-56 | T02; every card’s harness evidence |
| GX10 compatibility, performance/multi-user operation | Unverified/missing | CAP-42/46/48/52/58 | T11a/T11b/T23/T26 |
| Security/integration/operational release verification | Historical baseline only | CAP-47/54–61/12 | T24/T25/T26/T27 |
| G01–G11 transferred manual GUI obligations | All UNVERIFIED | CAP-12/61; C07-REV-GUI-01 | T25; T27 checks continued applicability |

Explicit classifications for capabilities outside the required team backlog, using the existing inventory/acceptance definitions in §§6.1–6.2:

| Capability | Team classification / boundary | Traceability / decision gate |
|---|---|---|
| CAP-09 — Bounded fair queue | Conditional evaluation; excluded from initial implementation. Fail-fast admission is not a queue. | D-15 / MS-E3; T10/T23 measure admission/capacity only. Queue work needs demonstrated need and separate owner authorization. |
| CAP-20 — Context ranking and suggestions | Deferred (watch); no automatic context inclusion. | Depends on CAP-18; no delivery card unless demonstrated need and separately approved scope. |
| CAP-27 — Opt-in conversation persistence | Deferred (evaluate), off by default; excluded from first team release. | D-14 and G-PERSIST before separately authorized storage work; T05/T12 remain in-memory. |
| CAP-28 — Semantic or long-term memory | Excluded / not planned (avoid). | No card; no implicit RAG/vector database or memory store. |
| CAP-38 — Task planning | Deferred (watch); beyond the bounded next-step Agent loop. | CAP-37 prerequisite; no card absent demonstrated need and separate authorization. |
| CAP-43 — Runtime model switching and model list | Deferred (watch); excluded from initial UI. | CAP-42 / D-20; T06 configuration/profile selection does not implement a runtime model picker. |
| CAP-62 — Monitoring infrastructure (metrics stack, alerts, GPU) | Deferred (watch), until scale justifies it. | CAP-57 prerequisite; T03 private diagnostics and T23 capacity evidence do not authorize a monitoring stack or hosted telemetry. |

**CAP-63 acceptance definition (proposed):** server derives principal from valid credentials and enforces project membership plus operation/tool capability on every route/run/turn/result; unknown identity/project/action is denied. Policies are versioned, bounded and cannot widen local protected-file or native-write restrictions. Negative evidence covers forged identity, unauthorized project/tool/target, stale/revoked policy and cross-user/project/session/run/result replay, with zero unauthorized operations and zero sensitive response/log disclosure. T08 implements the policy matrix, T13/T15 consume it, T23 verifies actual-target isolation, and T27 requires independently reviewed evidence; the capability is not implemented by this plan.

### 18.5 Complete required backlog and dependencies

IDs below abbreviate RISE-Txx. They are unique stable planning references, not final C-number approval order. Each linked card supplies scope, permitted paths, acceptance/tests/security/DoD, dependencies and external decisions. T11 is a retained split parent, not a third unit: T11a discovery and T11b adapter integration replace its broad implementation work. There are 29 active planned work units plus the retained parent; no unrelated IDs are renumbered. All implementer/reviewer assignments are provisional. S/M/L are relative review/coordination complexity, not time estimates.

| Card | Purpose | Existing milestone mapping | Requires cards | Primary / human reviewer | Size |
|---|---|---|---|---|---|
| [T01](../tasks/team/RISE-T01.md) | Team contracts and decision readiness | Cross-cutting | none | Sahar / Philip | M |
| [T02](../tasks/team/RISE-T02.md) | GitLab CI and reviewed merge-request gates | MS-CI | T01 | Sahar / John | L |
| [T03](../tasks/team/RISE-T03.md) | Privacy-preserving diagnostic foundation | MS-02 diagnostic slice | T01 | John / Sahar | L |
| [T04](../tasks/team/RISE-T04.md) | Context policy and protected-read regression | MS-03 | T01 | Philip / Sahar | M |
| [T05](../tasks/team/RISE-T05.md) | Host-owned sessions and New Chat | MS-04 | T01 | Philip / John | M |
| [T06](../tasks/team/RISE-T06.md) | Provider selection and capability foundation | CAP-39/41/42; MS-E1 portability slice | T01 | John / Philip | M |
| [T07](../tasks/team/RISE-T07.md) | Individual credentials and backend token lifecycle | MS-E1 identity slice | T01, T03 | Philip / John | L |
| [T08](../tasks/team/RISE-T08.md) | Server-enforced project and tool policy | CAP-63 new project policy; MS-E1/MS-E4 | T01, T03, T07, T10 | Sahar / Philip | L |
| [T09](../tasks/team/RISE-T09.md) | Secure client and gated remote transport | MS-E1 G-REMOTE | T03, T04, T06, T07, T08 | John / Sahar | L |
| [T10](../tasks/team/RISE-T10.md) | Readiness and bounded admission | MS-02 readiness/admission slice | T03, T06 | Sahar / John | M |
| [T11](../tasks/team/RISE-T11.md) | Retained split parent: RISE discovery and adapter integration (aggregate only) | MS-E1 provider slice; CAP-39/42/46 | T11a, T11b | Philip / Sahar | L |
| [T11a](../tasks/team/RISE-T11a.md) | RISE target discovery | MS-E0/MS-E1 target-discovery slice; CAP-39/42/46/53 facts | T01 | John / Philip | M |
| [T11b](../tasks/team/RISE-T11b.md) | RISE adapter integration | MS-E1 provider slice; CAP-39/42/46 | T06, T09, T10, T11a | Philip / Sahar | L |
| [T12](../tasks/team/RISE-T12.md) | Multi-turn history and context budgeting | MS-05 | T04, T05, T06, T08 | John / Philip | L |
| [T13](../tasks/team/RISE-T13.md) | Protected agent tool registry and file listing/reading | MS-13 model-independent slice; CAP-15/17/35 | T04, T08 | Sahar / John | M |
| [T14](../tasks/team/RISE-T14.md) | Real-model edit and tool capability evaluation | MS-06; MS-12 local-development slice | T06 | John / Sahar | L |
| [T15](../tasks/team/RISE-T15.md) | Neutral structured tool turns and agent transport | MS-13 model-dependent slice | T03, T06, T08, T12, T13, T14 | Philip / John | L |
| [T16](../tasks/team/RISE-T16.md) | Bounded agent lifecycle kernel | MS-14 model-independent slice | T01, T05, T13 | John / Philip | M |
| [T17](../tasks/team/RISE-T17.md) | Read-only agent integration and recovery | MS-14 integration slice | T10, T12, T15, T16, T28 | Sahar / Philip | L |
| [T18](../tasks/team/RISE-T18.md) | Agent Activity UI and permission visibility | MS-15 read-only slice | T05, T16 | Philip / Sahar | M |
| [T19](../tasks/team/RISE-T19.md) | Single-file proposal generation and patch validation | MS-07 | T03, T04, T05, T08, T14 | Sahar / John | L |
| [T20](../tasks/team/RISE-T20.md) | Native diff preview without writes | MS-08 | T19 | John / Philip | M |
| [T21](../tasks/team/RISE-T21.md) | Write-path security and permission gate | MS-09 G-WRITE | T08, T20 | Philip / Sahar | L |
| [T22](../tasks/team/RISE-T22.md) | Explicit Apply Reject and verified Undo | MS-10 | T21 | Sahar / Philip | L |
| [T23](../tasks/team/RISE-T23.md) | RISE tool compatibility multi-user isolation and capacity | MS-12 RISE slice; MS-E3/MS-E4 | T08, T10, T11b, T12, T17, T18 | John / Sahar | L |
| [T24](../tasks/team/RISE-T24.md) | Integrated security and feature regression | MS-11/MS-16 integration verification | T02, T12, T18, T22, T23, T28 | Philip / John | L |
| [T25](../tasks/team/RISE-T25.md) | Outstanding C07 G01–G11 manual verification | MS-11 transferred GUI gate | T01 | Sahar / John | L |
| [T26](../tasks/team/RISE-T26.md) | GX10 operations deployment and rollback evidence | MS-E2/MS-E5 | T09, T11b, T23 | Philip / Sahar | L |
| [T27](../tasks/team/RISE-T27.md) | First RISE release and pilot acceptance | MS-11/MS-16/MS-E6 release gate | T02, T24, T25, T26 | Sahar / Philip | L |
| [T28](../tasks/team/RISE-T28.md) | Bounded content search through protected reads | CAP-18 promoted from optional backlog | T04, T08, T13 | John / Philip | M |

**Conditional edge:** actual RISE evaluation inside T14 additionally requires T11b complete and access authorization; its scoring/local work does not. This conditional edge is also acyclic. A local profile lacking a capability does not veto an evaluated RISE profile.

### 18.6 Reconciliation of every existing future card

The untracked `RISE_V1_DEVELOPMENT_CARDS_DRAFT.md` retains its original card definitions and historical acceptance criteria, including stale C07 summaries and provisional C numbering. It is not byte-identical to the recovered pre-edit draft: the owner-authorized corrections add one opening current-status clarification and relabel the old `Current state` summary as historical; its remaining bytes are unchanged. See the [2026-12-07 recovery and comparison record](../../harness/docs/MIGRATION_MATRIX.md#historical-v1-draft-recovery-and-integrity-correction--2026-12-07) for provenance and before/after hashes. It is historical planning input, not current closure evidence. These new cards are explicit proposed successors, not silent replacement of that draft. No tracking change is authorized. C01–C07 and MS-00/MS-01 are KEEP — completed history unchanged.

| Original draft / milestone | Decision | Successor and retained obligations |
|---|---|---|
| C07 / MS-01 | KEEP (completed) | Frozen contract/amendment and verification §11 govern; no new implementation card or reopened closure. |
| C08 / MS-02 | SPLIT | T03 diagnostic foundation + T10 readiness/admission; feature-specific logging remains in later cards and T24. |
| C09 / MS-03 | REVISE | T04; team identity/project sharing and source semantics added; original read guards retained. |
| C10 / MS-04 | REVISE | T05; identity/project/endpoint resets added, no persistence. View-only disposal cancels work but retains host transcript for re-resolution; New Chat/logout/context identity change or extension deactivation clears it, explicitly revising the original MS-04 disposal assumption. |
| C11 / MS-05 | REVISE | T12; neutral provider budgets and separate test tiers, original trim/privacy rules retained. |
| C12 / MS-06 | SPLIT | T14 scoring/local evaluation (actual RISE evaluation also permitted after T11b), T11a target facts, T11b adapter profile and T23/T24 RISE tool/edit acceptance. No fake/local outcome becomes RISE evidence. |
| C13 / MS-07 | REVISE | T19; neutral proposal protocol, local and RISE evidence separate, no writes. |
| C14 / MS-08 | KEEP | T20 preserves native full diff/no-write acceptance. |
| C15 / MS-09 | REVISE | T21 adds project/identity binding; refusing stub and written G-WRITE opening retained. |
| C16 / MS-10 | KEEP | T22 guarded single-file explicit Apply/Reject/Undo; no agent-controlled/automatic edits. |
| C17 / MS-11 | SPLIT | T24 integrated tests + T25 G01–G11 + T27 final release. CI remains mandatory; team scope requires remote/agent/isolation evidence, not the former local-only release label. |
| C18 / MS-CI | REORDER | T02 starts early after contracts/runner approval; GitLab jobs + audits/MR evidence; no executable workflow added now. |
| MS-12 | SPLIT | T14 evaluation/scoring needs T06, not T12; profile-specific real-model GO is local, or actual RISE after T11b; T23 complete target GO/limitations. Thresholds set before scoring. |
| MS-13 | SPLIT | T13 protected registry + T15 tool transport; T28 content search joins at T17 integration, not as a T15 prerequisite. Remove blanket MS-11 dependency prospectively; explicit policy/budget/evaluation prerequisites replace it. |
| MS-14 | SPLIT | T16 independent kernel + T17 model integration; read-only controller does not wait for editing. |
| MS-15 | SPLIT | T18 read-only UI independent of MS-10. Any future agent edit must route through T21/T22 and separate authorized scope; not an initial automatic-edit feature. |
| MS-16 | REVISE | T24 adversarial/integration and T27 release acceptance; no duplicate agent release bureaucracy. |
| MS-E0 | REVISE | T01 planning/decision register and early T11a target discovery; no organizational/IP approval invented. |
| MS-E1 | SPLIT | T06/T07/T08/T09/T11a/T11b portability/auth/policy/transport/discovery/compatibility; preserve G-REMOTE. |
| MS-E2 | REVISE | T26 deploy/rollback, approved test environment only. |
| MS-E3 | REVISE | T23 actual capacity/isolation; fail-fast cap first, queue only after separate demonstrated need. |
| MS-E4 | REVISE | T08 policy + T23 isolation/audit; no payload logging. |
| MS-E5 | REVISE | T26 operations/runbook; no speculative metrics stack. |
| MS-E6 | REVISE | T27 explicit owner and applicable RISE acceptance for exact release snapshot. |

No existing capability is replaced by a rebuild. Splits permit independently evidenced card closure; the mapped milestone remains incomplete until every applicable slice and original unchanged acceptance requirement is satisfied. Completion of a local-only slice never closes a RISE verification milestone.

### 18.7 Scheduling and rotating responsibilities

The proposed team workflow takes effect only after explicit owner acceptance of §18. Every card is PLANNED / NOT AUTHORIZED. “Ready” below means dependency-ready after owner authorization, not permission to start now. After §18 acceptance, one writer per card and a separate human reviewer; independent Claude review remains additional. Any developer can change any component within their card’s frozen scope. No permanent domain or shared-file ownership.

| Dependency wave (not a time estimate) | John | Sahar | Philip |
|---|---|---|---|
| Contract preparation/acceptance | Contributes decisions/review | T01 primary | T01 reviewer |
| First independent ready set after T01 | T03 diagnostics | T02 CI (runner approval needed) | T05 sessions |
| Early external discovery opportunity | T11a if access/early contract permitted; otherwise T03 | Independent approved work/review | Independent approved work/review |
| Next independent foundations | T06 portability | T25 baseline GUI only if separately authorized; otherwise review | T04 context policy |
| After context/config/diagnostics | T14 local evaluation after T06; review | T10 readiness/admission/Host enforcement | T07 token lifecycle |
| After T06; policy also waits for T07/T10 | T14 local evaluation if not already done; T12 not required | T08 project policy | Peer review/RISE access coordination; no fabricated ready implementation |
| After policy | T12 history/budget or T09 secure client/transport (sequence shared files) | T13 protected registry | Review/prepare actual RISE task; T11a discovery may already be done; T11b still waits for T09/T10/T06 |
| Protected registry/history/evaluated protocol ready | T28 content search | T19 proposals (real profile GO needed) | T15 tool transport can proceed alongside T28 |
| Secure transport and discovery ready | Approved ready work/review | Approved ready work/review | T11b adapter integration; actual access needed |
| Protected registry ready | T16 lifecycle kernel | Review/next-card preparation | Review/next-card preparation |
| Kernel/protocol/search/proposals ready | T20 native diff | T17 joins T15 and T28 | T18 Activity UI |
| Native diff/read-agent/UI ready | T23 actual RISE isolation/capacity | Review; T22 waits for T21 | T21 write-security gate |
| Write gate/RISE measurements ready | Review/verification coordination | T22 guarded Apply (written G-WRITE needed) | T26 operations/rollback (T23 needed) |
| Feature branches and external evidence ready | Peer review | T25 final GUI verification after T05/T18/T22; repeat affected variants | T24 integrated verification |
| Final evidence ready | Owner decision only after independent dispositions | T27 release primary | T27 reviewer |

Each primary has the separate reviewer listed in §18.5 plus independent Claude review. If John implements, both independent dispositions must be recorded before his owner acceptance; owner approval is not technical verification. T27 primary is provisionally Sahar, reviewer Philip, owner John; no permanent domain is assigned. Waves show one feasible rotation, not duration or guaranteed three-way concurrency. A missing external prerequisite delays only its card/dependents; swap an approved ready card or review work, never bypass a dependency. Early T25 checks provide identified baseline evidence only. Final T25 verification waits for relevant T05/T18/T22 UI changes and repeats affected G01–G11 variants on the final qualifying build; T27 requires applicable evidence for every variant before any pilot/release. Previously unverified scenarios remain UNVERIFIED until actually executed; planned work supplies no PASS. No manual GUI session is authorized here.

Workload is rebalanced at each ready-set review using complexity, shared-file contention, external waits and reviewer capacity, not card count. T07/T09/T11b/T12/T15/T17/T19/T21–T27 are L-sized: freeze a narrow path list and reviewable acceptance slice; split further only by owner-approved revision, retaining parent acceptance. Do not assign John every integration activity: Philip leads sessions/provider transport/integrated tests/operations, Sahar leads CI/policy/read-agent/proposals/Apply, John handles different context/search/lifecycle/preview/verification work. All participate across domains, including testing/review; next release rotates primary domains again.

For shared `main.py`, `schemas.py`, `extension.ts`, `webview.ts` and provider interfaces, the two affected cards name a temporary integrator (rotating; not a permanent owner), base SHA, merge order and consumed contract revision. Branch separation does not remove semantic conflicts. Repository Markdown cards and their accepted contract revisions are authoritative for technical scope and acceptance. Jira tracks assignment/status and dependency references/links, not competing scope; GitLab stores MR/diff/CI/review evidence; repository policy remains governance. No Jira issue or green pipeline alone authorizes a milestone. A changed MR head or dependency requires affected tests and re-review, preserving old findings/snapshots.

After §18 acceptance, a separate card GO may explicitly authorize its assigned developer's implementation, tests, in-scope review corrections and commit/push **only to its named development branch** under policy §7. No default push, scope/risk acceptance, protected-branch merge or card acceptance is delegated. T05 may introduce only the bounded typed message-routing extraction specified in its card; T08 first creates `policy.ts`, T06 shared backend/wire types, T12 the common stream parser, and T15 its Agent subset. Coordinate these shared files by revision/merge order. T12/T19 now wait for T08 authorization infrastructure; T08 consumes T10 Host enforcement. Pure planning/evaluation is not permission to expose an unprotected route.

### 18.8 Decisions, external blockers and release gates

| Decision | Required by | Unresolved detail / default |
|---|---|---|
| D-01/D-16/D-21 | T11a/T11b/T23 | Actual RISE model/runtime/protocol/context/capacity unknown; local Ollama is only a development baseline. No runtime switch approved. |
| D-02/D-04/D-05/D-22 | T11a access; T09/T11b/T26 implementation | Extension/backend/inference topology, CA/TLS termination, host/port/egress and permitted code/data; current loopback constraints stay until gated remote implementation. |
| D-22 bounded authentication/policy exception — OPEN | Before T07/T08/T09 infrastructure implementation | Written owner decision must identify the C-09 no-authentication-platform exception, named cards, approved identity/policy mechanism, paths and loopback test scope. §18/T01 acceptance alone is insufficient and grants no unrestricted Enterprise capabilities. Remote use additionally needs topology/data/TLS approvals and written G-REMOTE. C07's historical exception remains streaming/cancellation only. |
| D-03 / team identity | T07/T09 | Existing organizational issuer vs approved opaque token registry; operator issuance, lifetimes/revocation latency, active-run expiry and multi-worker consistency. |
| CAP-63 policy | T08/T13 | Project membership authority, role-to-operation map and read consent. Unknown membership/action denied; policy never grants native Apply. |
| D-06/D-07/D-12 | T04/T12/T19/T22 | Context default/source, dirty buffers, secret-policy disposition; remote sharing must be visible/intentional. |
| D-08/D-09/D-10/D-11 | T14/T19/T21/T22/T23 | Allowed targets, save semantics, edit/tool thresholds and permission granularity. Buffer-only manual apply proposed; thresholds fixed before evaluation. |
| D-13 | T03/T23/T26 | Diagnostic access/retention and permitted opaque principal/project fields. No content/paths/transcripts/tokens; persistent logs off absent approval. |
| D-15 | T10/T23 | Global/per-user capacity and worker topology; fail-fast single-worker first, no queue or distributed-limit guarantee. |
| D-17/D-23 | T04/T18/T24/T25 | Supported platforms/remote extension-host behavior and accessibility target; existing macOS evidence does not establish GX10/Linux/Windows support. |
| D-18 | T02 | GitLab hosting/history-preserving migration, approved runners, dependency-audit access, protected credentials/artifacts and MR integration rules. |
| D-19 / contribution and ownership/data authority | T01 register; affected contributions/T26/T27 | Before affected contributions, record confirmed applicable contribution/licence/ownership arrangements or an explicit unresolved gate; no invented agreement/licence/legal or RISE approval. Independent documentation planning and unrelated preparation are not blocked. Owner approves roadmap/cards; name RISE security/infrastructure/data approvers when actually supplied. Prior personal origin retained; no legal/IP/publication assertion. |
| D-24 external developer-AI data boundary — PENDING | T01 register; before any affected disclosure/review | Applicable data owner and RISE policy must approve permitted classifications and destinations for Codex, Claude and other external developer AI, including content/metadata, retention and access restrictions. Until approved, no confidential RISE content may be sent to these services. Public/owner-controlled synthetic planning does not establish confidential-data clearance. No organizational authorization is inferred. |

T01 closes on acceptance of its defined planning/contract/decision-register deliverables; unresolved model/access/rights terms gate only the downstream work requiring them. T11a can discover target facts early with separately approved access and an early contract, without product security/adapter completion. T11b retains product provider/security/transport prerequisites.

T01 defines a reproducible approved installed local-model reference profile (model/digest/runtime/adapter/settings/context/fixtures/commands); T02 consumes it without downloads or silent substitution. It is local development evidence only. T14 uses T06 neutral types/approved transport; a missing evaluation seam requires a bounded reviewed revision, not a competing protocol. The read-only development profile grants no edit proposals: T19's local model integration needs separately owner-authorized authenticated `edit.propose` policy, with native Apply still separately gated. Missing decisions block affected work, not unrelated cards.

After explicit acceptance of the reviewed team baseline, record the exact accepted snapshot in a separately owner-authorized baseline commit before dependent team implementation relies on it. Do not stage or commit during this correction pass; preserve the untracked V1 draft outside that proposed tracked baseline unless separately authorized.

**Mandatory RISE Tool Calling NO-GO gate:** If the actual target cannot meet required agent tool reliability/protocol/safety thresholds, T23 and required first-release acceptance remain BLOCKED. Owner must explicitly select an approved capable target, authorize bounded remediation/re-evaluation, or propose a separately reviewed scope amendment. No silent Agent removal, conditional runtime adoption or mock/local substitution permits unchanged release acceptance.

G-REMOTE requires actual permitted transport/auth evidence and written opening before remote use. G-WRITE requires T21 and explicit written owner opening before Apply implementation. G-AGENT requires evaluated model capability, bounded tools/lifecycle and independent security review. G-MULTIUSER requires actual isolation and capacity evidence on the deployed topology. T27 closes only with T02/T24/T25/T26, every required capability at its required test tier, applicable original quality/security gates, final independent review and owner acceptance. Any pilot or organizational deployment also waits for G01–G11; isolated synthetic engineering tests are not a pilot and need their own access authorization. No production service operations are implied.

**RV-01–RV-19 correction-pass record (historical)**

All documents/cards/contracts in this change set are draft proposals. The owner reports Claude’s pre-correction review as PASS WITH CONDITIONS; the standalone full review was not located and its text/path was requested. RV-01–RV-19 supplied in the owner instruction are the correction inventory. No independent re-review, future feature completion, policy exception, RISE compatibility or owner acceptance is claimed. Historical C07 documents and the untracked draft remain untouched.

---

## Appendix A — Subarea-to-capability traceability (all 78)

| Plan | Subarea → capabilities |
|---|---|
| 01 | UI-1 → CAP-10, 04, 23 · UI-2 → CAP-19, 15 · UI-3 → CAP-14 · UI-4 → CAP-31, 32 (surface: CAP-10) · UI-5 → CAP-13, 50 · UI-6 → CAP-10, 13, 06 · UI-7 → CAP-12 |
| 02 | WC-1 → CAP-17 · WC-2 → CAP-15 · WC-3 → CAP-16 · WC-4 → CAP-18 · WC-5 → CAP-20 · WC-6 → CAP-22, 25, 41 · WC-7 → CAP-21, 51 · WC-8 → CAP-19 |
| 03 | 3.1 → CAP-23 · 3.2 → CAP-23 · 3.3 → CAP-24 · 3.4 → CAP-23 (M0), CAP-28 (M3) · 3.5 → CAP-25 · 3.6 → CAP-27 · 3.7 → CAP-51 · 3.8 → CAP-26 |
| 04 | 4.1 → CAP-01, 59 · 4.2 → CAP-04, 06 · 4.3 → CAP-02, 03 · 4.4 → CAP-05 · 4.5 → CAP-08, 09 · 4.6 → CAP-48, 49, 50 · 4.7 → CAP-07 · 4.8 → CAP-57 |
| 05 | 5.1 → CAP-36 · 5.2 → CAP-38 · 5.3 → CAP-37 · 5.4 → CAP-35 · 5.5 → CAP-36 · 5.6 → CAP-37 · 5.7 → CAP-32, 14 · 5.8 → CAP-54 · 5.9 → CAP-45 |
| 06 | 6.1 → CAP-35 · 6.2 → CAP-15 · 6.3 → CAP-17, 18 · 6.4 → CAP-29 · 6.5 → CAP-30 · 6.6 → CAP-31 · 6.7 → CAP-32, 33 · 6.8 → CAP-34 · 6.9 → CAP-33, 54 |
| 07 | 7.1 → CAP-45 · 7.2 → CAP-40, 44, 07 · 7.3 → CAP-39 · 7.4 → CAP-41, 25 · 7.5 → CAP-46 · 7.6 → CAP-42, 43 · 7.7 → CAP-45 · 7.8 → CAP-03, 05, 61 · 7.9 → CAP-53 |
| 08 | 8.1 → CAP-48 · 8.2 → CAP-48 · 8.3 → CAP-49 · 8.4 → CAP-15, 21, 33 · 8.5 → CAP-54 · 8.6 → CAP-51 · 8.7 → CAP-50, 21 · 8.8 → CAP-52 · 8.9 → CAP-47, 54 · 8.10 → CAP-53 |
| 09 | 9.1 → CAP-55 · 9.2 → CAP-56 · 9.3 → CAP-58 · 9.4 → CAP-57 · 9.5 → CAP-07, 62 · 9.6 → CAP-08, 09 · 9.7 → CAP-46 · 9.8 → CAP-61 · 9.9 → CAP-59 · 9.10 → CAP-60 |

## Appendix B — Work-package-to-milestone traceability (all 78)

| Plan | Work package → milestone |
|---|---|
| 01 | UI-P0 → MS-00, MS-01 · UI-P1 → MS-01 · UI-P2 → MS-03 · UI-P3 → MS-04, MS-05 · UI-P4 → MS-08, MS-10 · UI-P5 → MS-02, MS-E1 (auth states), MS-11 (accessibility) · UI-P6 → MS-15 |
| 02 | WC-P0 → MS-00, MS-03 · WC-P1 → MS-03 · WC-P2 → B-1 · WC-P3 → MS-03, MS-05 · WC-P4 → MS-03 (decision), MS-E0 · WC-P5 → deferred (watch) · WC-P6 → MS-13 |
| 03 | CM-P0 → MS-04, MS-05 (contract first) · CM-P1 → MS-04 · CM-P2 → MS-05 · CM-P3 → MS-05 · CM-P4 → MS-04, MS-05 · CM-P5 → MS-02, MS-E4 · CM-P6 → deferred (D-14) · CM-P7 → not planned |
| 04 | AC-P0 → MS-00, MS-01 · AC-P1 → MS-01 · AC-P2 → MS-01 · AC-P3 → MS-01, MS-02 · AC-P4 → MS-02 (cap), MS-E3 (queue) · AC-P5 → MS-E1 · AC-P6 → MS-02 · AC-P7 → MS-02, MS-CI |
| 05 | AO-P0 → MS-14 (on GO) · AO-P1 → MS-12 · AO-P2 → MS-13 · AO-P3 → MS-14 · AO-P4 → MS-14 · AO-P5 → MS-10, MS-15 · AO-P6 → MS-15 · AO-P7 → MS-16 · AO-P8 → MS-16 |
| 06 | TE-P0 → MS-07 (contract first) · TE-P1 → B-1 · TE-P2 → MS-07 · TE-P3 → MS-08 · TE-P4 → MS-10 · TE-P5 → MS-10, MS-11 · TE-P6 → MS-13 · TE-P7 → MS-09 · TE-P8 → MS-06, MS-11 |
| 07 | MI-P0 → MS-00 · MI-P1 → MS-01 · MI-P2 → MS-06 · MI-P3 → MS-05 · MI-P4 → MS-06, MS-E3 · MI-P5 → MS-E1 (allowlist); dynamic switching deferred · MI-P6 → MS-12 · MI-P7 → MS-01, MS-02 · MI-P8 → deferred (D-01) · MI-P9 → MS-E0, MS-E1 |
| 08 | SG-P0 → MS-09 (write path), MS-E0 (full) · SG-P1 → MS-03, MS-09 · SG-P2 → MS-E1 · SG-P3 → MS-E1 · SG-P4 → MS-03 (decision), MS-E1 (credentials) · SG-P5 → MS-09, MS-10, MS-16 · SG-P6 → MS-02, MS-E4 · SG-P7 → MS-E4 · SG-P8 → MS-09, MS-16, MS-E6 · SG-P9 → MS-E0, MS-E5 |
| 09 | OR-P0 → MS-00 · OR-P1 → MS-CI · OR-P2 → MS-02 · OR-P3 → MS-02 · OR-P4 → MS-02 · OR-P5 → MS-06, MS-E3 · OR-P6 → MS-E1, MS-E2 · OR-P7 → MS-01, MS-02, MS-11 · OR-P8 → MS-11, MS-E5 · OR-P9 → MS-11, MS-E5 |

---

*End of master plan. MS-00 baseline evidence (CAP-55 baseline scope) is COMPLETE following independent Claude PASS and owner closure approval; see `docs/VERIFICATION.md` §5.10. C07/MS-01 is CLOSED — Owner-approved, 2026-11-27 (verification §11), with G01–G11 pending at MS-11/V1 and all recorded limits preserved. All later proposed capabilities/milestones retain their scope, dependencies and gates; MS-02 and later work are not started or authorized by either closure.*
