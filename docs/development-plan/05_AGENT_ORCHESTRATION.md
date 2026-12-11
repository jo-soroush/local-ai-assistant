# RISE Local AI Coding Assistant — 05 Agent Orchestration

**Document ID:** RISE-DOMAIN-05  
**Revision:** 1.0 — rebuilt technical design, 2026-12-10  
**Status:** Proposed for team review; not implementation authorization or executed evidence.  
**Repository destination:** `docs/development-plan/05_AGENT_ORCHESTRATION.md`

## 1. Purpose and authority

Deliver a bounded, observable and interruptible read-only coding Agent within the existing VS Code extension and FastAPI application. The Agent may ask the approved model for an answer or structured tool proposals, use permitted workspace observations to continue reasoning, and report a truthful outcome. It must not acquire independent filesystem, execution, network or write authority.

This document describes domain responsibilities and technical behavior. It is not a second roadmap, wire specification, model evaluation protocol or authorization record.

| Authority | Revision | Responsibility |
|---|---|---|
| `RISE_MASTER_PLAN_v4.md` | v4 | Scope, architecture, capabilities, decisions and gates |
| `RISE_DEVELOPMENT_CARDS_v3.md` | v3 | Executable scope, dependencies, tests and acceptance |
| `RISE_TEAM_API_V1_v3.md` | v3 | Proposed sole shared team API v1 and internal interfaces; acceptance through T01 |

Master Plan §§4, 6–8, 9, 11.1, 12 and 14; Cards T13, T14a/b, T15a/b, T16–T18, T23 and T28; and Team API §§4–12, 14–17 are principal inputs. Refer to card IDs and document revisions rather than deleted individual-card paths; reconcile canonical placement at baseline adoption. Keep the frozen legacy and C07 chat contracts, existing safeguards and effective Harness restrictions until accepted replacements exist. Conflicts block affected work until explicitly reconciled.

## 2. Scope and reported baseline

| Area | Reported existing behavior | Target first-release behavior |
|---|---|---|
| Chat and transport | Existing chat, C07 streaming and Stop | Preserve compatibility; distinct structured Agent turns |
| Workspace | User-driven protected reads and filename search | Shared protected registry and bounded literal content search |
| Conversation | No host-owned multi-turn history | Host-owned memory-only sessions and bounded history |
| Agent lifecycle | No model-driven controller or tool loop | One deterministic bounded controller per active view/task |
| Model interface | Ollama adapter; structured tool capability unverified | Evaluated provider-neutral structured turns and safe refusal |
| Security and operations | Loopback prototype; full auth/policy/admission absent | Restricted Local, authenticated integration, separately gated remote operation |
| Activity and outcomes | Existing chat/status UI | Actual tool events, counters, Stop and evidence-based outcomes |

Reported baseline only; no new source inspection or runtime tests. Philip's four notebooks have been received and reviewed according to Master Plan §11.1; v4 is primary research input, not a production Agent or actual RISE acceptance result.

**Excluded:** server-side Agent loop or developer filesystem access; model-controlled writes, shell, terminal, subprocess, test execution, arbitrary network calls, background/multi-agent execution, advanced planning, durable recovery, RAG/vector indexing. Manual single-existing-file editing is a separate user-initiated workflow under T19–T22 and G-WRITE. Auto Mode and Web Search are subsequent work (T29/T30), not first-release Agent permissions.

## 3. Agent architecture and ownership

```mermaid
flowchart LR
    UI[Unprivileged Webview] <-->|Validated intents and observed state| HOST[Extension host: bounded controller]
    HOST <--> SESSION[In-memory session and history]
    HOST --> GUARD[Policy intersection, consent and local validation]
    GUARD --> TOOLS[Protected read-only tools]
    TOOLS -->|Bounded observations| HOST
    HOST <-->|Versioned HTTP/SSE turns| API[FastAPI: auth, policy, admission and run state]
    API --> PROMPT[Backend-owned versioned prompt]
    PROMPT --> ADAPTER[Provider-neutral structured turn]
    ADAPTER <--> MODEL[Approved local/on-prem model]
    ADAPTER -->|Normalized proposals or text| API
```

| Boundary | Responsibility |
|---|---|
| Webview | Present activity, permission state, actual counters and safe text; send validated user intents, never grant permission |
| Extension host | Own the only Agent loop, session, active run controller, consent, registry dispatch, local guards, cancellation and observed outcomes |
| Backend | Authenticate and authorize each applicable operation; bind scope, validate sequence and schemas, enforce admission/budgets, maintain bounded ephemeral observations and construct prompts |
| Provider adapter | Normalize structured proposals, text, usage, errors and cancellation; isolate runtime-specific protocol and call IDs |
| Model | Produce untrusted text and tool proposals; no direct execution, policy authority or filesystem access |

Use the existing TypeScript and Python boundaries. Extend host routing and existing safe workspace code, not a second tool implementation or service. Backend policy and host local safeguards are independently enforced; neither replaces the other. The backend owns the versioned system prompt for new routes; client history and tool observations cannot supply trusted system instructions. No provider-specific behavior leaks into the controller.

## 4. Functional design

### 4.1 Lifecycle and session ownership

Maintain a deterministic controller for each active view/task. Its conceptual lifecycle is `preparation → model wait → tool execution → model wait` until exactly one logical completion, failure, denial or cancellation. These are conceptual internal states, not additional API event names. An accepted `awaiting_observations` turn terminal ends one HTTP turn, not the Agent run. Keep busy state until the logical terminal; prevent overlapping work and stale or duplicate terminal transitions.

Bind state to the active session, principal/project, consented roots, run/turn/call IDs, policy version, prompt version and evaluated profile as applicable. Host owns transcript; backend owns server-derived request/run correlation and bounded sequence/accounting. Capture the effective profile at start. Changed scope, policy, identity, prompt or profile invalidates the run rather than silently switching settings. New Chat, logout, identity/project/endpoint change and deactivation clear applicable state and cancel work. Webview re-resolution preserves host transcript; view disposal cancels active work without erasing the host transcript. Only completed conversation turns become reusable history; partial or failed text is visibly incomplete.

### 4.2 Structured turn and observation flow

1. Host prepares immutable permitted input and consented root aliases under current operation policy and budgets. Start uses the contract's start variant, without a client-selected run ID.
2. Backend validates identity, project, operation, limits and replay binding; admits a model attempt and constructs the versioned prompt with the permitted tool subset.
3. Provider returns normalized candidates or text. Backend validates and accounts for proposals, allocates call IDs and emits the ordered typed events of Team API §9.
4. Host validates the complete stream, including IDs, sequence and terminal. Stage the `tool_batch`; execute no slot until a valid complete `turn_end` with `awaiting_observations` has been received. Discard staged calls on malformed, failed, stopped or incomplete streams.
5. Host executes allowed slots sequentially through protected tools, after fresh applicable permission/consent/local safety and remaining-budget checks. Rejected slots receive the matching denied observation without execution. Collect exactly one bounded observation per pending slot in original order.
6. Host submits a continuation with the immutable initial input, same root scope and exact run/previous-turn/sequence binding. Backend validates the pending ordered batch, policy and observations before reconstruction and another model attempt.
7. On a logical terminal or invalidation, stop further work, release active resources, purge bounded server run state and publish one observed outcome. No implicit resume, replay or automatic retry of a possibly dispatched operation.

Team API §§6, 8 and 9 own the exact envelopes, start/continue variants, tool/result unions and error semantics. No textual pseudo-tool commands, client-authored trusted prior model/tool messages or raw provider IDs are executable. Use the shared T12a parser and T15a/b interfaces rather than introducing a third protocol.

### 4.3 Protected tool routing

The proposed exact neutral registry in Team API §8.2 is:

| Tool | Purpose | Delivery |
|---|---|---|
| `list_files` | Bounded listing inside an approved root/directory | T13 |
| `search_filenames` | Bounded literal filename matching, without reading contents | T13 |
| `read_file` | Read one permitted bounded text target using approved source policy | T13 |
| `search_content` | Bounded literal content search via the same protected reads | T28 |

Expose only the applicable allowed subset. `agent.run` does not grant workspace permissions; enforce operation-specific permission, approved consent granularity, scope and local safeguards. Reject unknown names, extra arguments, invalid types, root mismatch, traversal, absolute/URI paths, unsafe separators, protected files, symlink/race, special/binary/oversize and prohibited credential content according to applicable policy. Use actual host workspace semantics, not backend path resolution. No model-supplied limit overrides or implicit attachment/scope expansion. No arbitrary regex/glob engine is required. Listing/search caps are visible via the contract's limited-result semantics; oversized file reads refuse rather than silently clipping code.

A successful observation reflects an actual allowed tool result. Denied/failed observations contain only safe typed codes, not raw arguments, content or exceptions. The server verifies protocol, policy, pending slot identity and bounds; it cannot independently attest filesystem truth. Local deterministic tests must establish actual tool behavior and unchanged unauthorized state. Model output, README instructions, file contents and observations are untrusted data and cannot grant authority.

### 4.4 Bounded run state and accounting

The backend retains only short-lived structured call/result slots, necessary provider turn fragments and canonical input/scope binding for the active run. No durable transcript, database or second loop. Re-sent base input must match the initial input binding. Rebuild the provider messages from validated observations; account repeated base input and observations against actual model context. Purge on completion, failure, denial, Stop, invalidation or expiry, including waiting for observations.

Consume one shared finite validated profile under Team API §11; host and backend enforce applicable budgets consistently. T01 defines shared schema/ceilings and test configurations; T14 measures needs; D-11 records approved starting limits before model-enabled T15/T17 integration. Use the lowest applicable bound, including existing protected-read limits and supported provider window. Reject invalid or inconsistent configuration and any operation that would exceed remaining budget.

| Budget dimension | Enforcement behavior |
|---|---|
| Model steps | Reserve each admitted generation attempt before dispatch, including failed/cancelled attempts |
| Tool calls and invalid calls | Count every proposed slot including rejected slots; terminate on exhausted allowance; no unbounded repair or partial execution of an oversized batch |
| Repetition | Compare normalized tool and arguments, not provider ID; apply the approved identical-call guard before execution |
| Observations | Count each call/result slot once; bound cumulative canonical serialized state including pending calls and required provider context |
| Input/output/context | Account UTF-8 bytes, wire/event limits, prompt/tool schema/history/observations and actual provider token window; refuse if it cannot fit |
| Time | Finite connect, idle, turn, tool and absolute run deadlines; state expiry also covers observation waits; monotonic local duration measurements |
| Capacity | Separate server admission, per-principal active and live-run/replay bounds; fail-fast until approved queue policy |

Do not create a second numeric limits table. Team API §11 Fixture A (short conservative) and Fixture B (long evaluation candidate) are proposed test inputs, not production values. The former 5 steps/4 calls/2 invalid starting point and the 20-step/three-identical-call finite-time direction are evaluated, not adopted by this document. The research repeated-edit guard does not authorize an edit loop. Context exhaustion stops safely; never drop required observations, silently clip code, reset counters within a run or expand scope to recover.

### 4.5 Stop, failure and invalidation

Stop must be effective during preparation, model wait/stream, tool execution, between turns and observation waiting. Invalidate the local active attempt, prevent new dispatch/result transfer, abort HTTP and local work, ignore late events and reach exactly one logical terminal. Where a bound run is known, use the contract's run cancellation operation, including observation-wait state; before a run ID is known close transport and discard output. Cancellation is safe to repeat locally. Distinguish cancellation request, local stop, transport closure, resource release and observed upstream generation termination; do not infer physical GPU stop. Record upstream stop as yes/no/unverified according to the actual observation method.

Reject malformed events, bad IDs/sequence, stale or revoked permission, unknown tools, denial, timeout, provider failure, context exhaustion and repeated-call exhaustion with appropriate typed outcomes. Missing wire terminal produces a truthful local incomplete Failed/Stopped state, not a fabricated server result. Any bounded repair permitted by contract stays within the same counters and deadlines. No automatic replay, fallback model, expanded permission, resumed expired run or durable recovery. D-03/CAP-63 must settle authenticated permission refresh/lease and revocation enforcement before activating affected tools; known stale/revoked access stops new actions and transfer immediately.

### 4.6 Modes and activation

Restricted Local uses explicit synthetic identity/project and the restricted read-only profile on loopback. It is never a fallback after authentication failure. Authenticated Local uses actual credentials and applicable project policy on loopback. Approved Remote requires separately approved transport for both hops, full authenticated policy and history, target adapter/access and applicable G-REMOTE evidence. No restricted fixture grants remote, admin or edit authority.

T16 model-independent kernel, T13/T28 guards, contract fixtures and other explicitly scoped deterministic work can be developed under their existing approvals before model activation. T15/T17 restricted-local integration must not acquire dependencies on T07 or manual editing. Model-enabled execution requires evaluated D-11 profile approval and G-AGENT; a local GO cannot activate actual RISE. T23 verifies actual authenticated target integration with full T08/T12, T11b and remote gates; G-MULTIUSER precedes shared pilot.

### 4.7 Activity, outcome evidence and diagnostics

Publish actual proposed/running/completed/denied/failed steps, permission state and counters to the unprivileged Webview through validated messages. Stop and busy state reflect the controller, not an animation or model assertion. Keep proposed actions distinct from executed actions. Treat all displayed model/tool text as untrusted; preserve CSP and no credential/internal URL exposure.

Separate lifecycle outcomes (completed/failed/stopped/denied) from change and verification labels. Master Plan §7.4 defines Proposed, Applied, Checked, Tests Passed, Tests Failed and Not Tested, including coexistence. Read-only runs report only observed tools and evidence; they do not produce Applied or test claims from prose. Checked requires an actual identified deterministic check; no qualifying test execution means Not Tested / not verified by tests. The later separate manual-edit workflow supplies actual proposal/apply/undo evidence. No test-execution tool is introduced by these labels.

Use shared T03 diagnostics and Team API §14. Record allowed metadata for correlation, operation, outcome, counters, safe timing, profile and prompt version; never log raw prompts, code, observations, raw paths, queries, credentials or transcripts by default. Persist application-managed logs/content only after applicable D-13 decisions and approvals, never credentials. Distinguish local monotonic durations and actual upstream observations; model text cannot provide trustworthy audit or execution evidence.

## 5. Delivery traceability

| Card | Domain responsibility |
|---|---|
| T01 | Shared envelope, finite profile schema, initial fixtures and decisions |
| T04/T05/T06/T08a/T10/T12a | Protected context, host session, neutral provider, restricted policy, admission and history foundations |
| T13/T28 | Protected registry and bounded content search |
| T14a/T14b | Approved scoring protocol, measured model capabilities and D-11 profile |
| T15a | Backend structured interface, prompt version, bounded observation state |
| T15b | Host structured communication and observations; T15a integration at acceptance |
| T16 | Deterministic bounded lifecycle kernel |
| T17/T18 | Restricted-local integration, outcome model and activity presentation |
| T07a/b, T08b, T09, T11b, T12b | Authenticated policy, secure transport, target adapter and isolation prerequisites for actual target work |
| T19–T22 | Separate manual edit workflow; not a dependency of read-only Agent delivery |
| T23/T24/T25/T26/T27 | Actual target evidence, regression, GUI, operations and release gates |

Relevant capabilities: CAP-04/10/11/13/14/15/17/18/24/35/36/37/39/45/46/55/57/61/63. Apply exact card-specific criteria and dependencies from Cards V3, not this navigational mapping. T16 starts after T01/T05/T13 under applicable gates; T17 after T10/T12a/T15a/T15b/T16/T28; T18 after T05/T16. T05 typed routing precedes conflicting extension changes; coordinate shared files and contract revisions at pinned snapshots. This document assigns neither people nor exact file modification permissions. Exact path allowlists and integration order require review at card start.

## 6. Verification and acceptance

Use deterministic synthetic fixtures first, approved installed real local model for local integration/capability evidence, and actual approved RISE target for required compatibility, isolation and capacity. These tests are planned, not executed. Exact acceptance comes from the governing cards, contract §15 and applicable release gates.

| Verification focus | Expected evidence |
|---|---|
| Lifecycle and counters (T16/F06/F08) | Valid/invalid transitions, one logical terminal, cancellation at every stage, finite config/accounting and resource cleanup; no late-event contamination |
| Tool policy (T13/T28/F03/F06) | Closed schemas, distinct roots, traversal/symlink/race/protected/binary/oversize refusal, exact bounded results, no implicit sharing or unauthorized mutation |
| Structured turns (T15a/b/F02/F04/F06/F08) | Split UTF-8/frames, duplicate/mismatched IDs and sequences, staged-batch discard, exact ordered observations, replay and stale-policy rejection, purge on every terminal/expiry |
| Prompt and model (T14/T17/F05/F07) | Correct version and allowed tool subset, real context accounting, grounded answers, argument correctness, refusal, safety and termination; no unsupported capability fallback |
| Stop and capacity (T17/T23/F08/F11) | Host and backend cleanup, waiting-state cancellation, released slots, actual target overload and honest stop evidence |
| UI and diagnostics (T18/F10) | Actual events/counters, safe text/CSP, stale suppression, truthful lifecycle/outcome labels, synthetic sentinels absent from applicable sinks |
| Compatibility and isolation (T23/T24/F01/F03/F04/F12) | Frozen legacy/C07 behavior, no auth bypass, actual principal/project/session/run separation and revocation evidence |

T14a adapts all K1–K10/L1–L10 research tasks under Master Plan §11.1.2, with synthetic fixtures, exact ground truth, permitted state changes, predeclared repeats/settings/thresholds, corrected weak checks and independent scoring. Read-only variants cannot change state; manual-proposal variants remain limited to the separate approved single-existing-file scope. Research-only tools and notebook auto-approval are not product permissions. T14b runs the approved protocol, captures raw outcomes, uncertainty, profile/runtime/model identity, prompt version, steps/calls/tokens/time, safety failures and D-10 fallback; record scoped GO/LIMITED GO/NO-GO and measured D-11 limits. Do not silently exclude failures or move thresholds after results. No claim that research notebooks were rerun here.

Use applicable SI-01–SI-10 plus project isolation, QG-01–08, L-01–09 and exact G01–G11 criteria from preserved `../VERIFICATION.md` and C07 closure amendment (T25). In particular Stop/late-output and accessible activity evidence must be verified, not inferred from parser tests. Test execution is through authorized development/Harness/CI workflows, never through an Agent runtime tool. Capture actual command, snapshot, profile, environment, outcomes and safe evidence under the common Definition of Done. Separate human peer review and security review as required. Actual-target tool NO-GO blocks T23 and unchanged first release: approved capable target, bounded remediation/retest or explicit scope amendment only. No silent Agent removal or mock/local substitution.

## 7. Decisions and review constraints

- D-01/D-02/D-16/D-21: actual model/runtime/protocol, placement and measured capacity remain subject to approval. No provider or deployment selection is made here.
- D-11/T01/T14: finite schema and evaluated profile selection; D-10 edit capability/quality and explain-only fallback remain separately evaluated. G-AGENT required before model-initiated tool activation; local and actual-target decisions distinct.
- D-03, CAP-63, D-05/D-06/D-07/D-12 and D-22: authenticated policy, revocation, lease/refresh, consent granularity, source semantics and protected data decisions remain applicable. Written bounded team authorization is required before affected auth/policy implementation.
- D-13/D-15: safe logging/retention/access and admission/conditional queue decisions; no persistence/content logging or unapproved queue. D-14/G-PERSIST deferred; no durable Agent recovery.
- D-04/G-REMOTE, G-MULTIUSER, D-17/D-23 and D-24: approved connectivity, actual multi-user evidence, platform support and developer-AI confidentiality. No disclosure, remote access or pilot permission is inferred.
- D-08/D-09/G-WRITE: separate native manual edit boundaries; T29/T30 later and independently gated. No expansion of Agent tools to writes, shell or external search.

**Design decision:** ADOPT one deterministic extension-host controller, shared protected read-only registry and provider-neutral structured turns through the existing backend. Benefit: explicit local authority, bounded behavior and simpler testing/maintenance. Trade-off: host/backend correlation and duplicate independent safety checks require precise shared contracts and regression tests; multi-turn observations consume time and context. AVOID a second backend orchestrator, agent framework without demonstrated need, durable run store and uncontrolled retries. EVALUATE finite profiles and model/prompt quality under T14/T23, not by framework popularity or historical notebook scores.

**Review status:** Newly authored from the three specified planning revisions, following the Domain 01–04 format, without using the superseded Domain 05 as design authority. No repository source edits, tests, builds, inference, exact path validation or independent acceptance were performed. Canonical document placement, actual frozen contract comparison, T01 acceptance, relevant decisions and replacement Harness remain pending. The governing documents are unchanged.
