# RISE Local AI Coding Assistant — 02 Workspace & Context

**Document ID:** RISE-DOMAIN-02  
**Revision:** 1.0 — rebuilt technical design, 2026-12-10  
**Status:** Proposed for team review; not implementation authorization or executed evidence.  
**Repository destination:** `docs/development-plan/02_WORKSPACE_CONTEXT.md`

## 1. Purpose and authority

Provide a single protected workspace-access boundary for deliberate editor context, file attachments, filename discovery and bounded read-only Agent tools. Users must understand what information is shared, and every read or transfer must remain within the applicable local safeguards, project policy, consent and resource limits.

This document describes domain design, not an independent roadmap, wire contract, task register or permission grant. Extend the existing application instead of replacing its workspace implementation.

| Authority | Revision | Responsibility |
|---|---|---|
| `RISE_MASTER_PLAN_v4.md` | v4 | Product scope, architecture, capabilities, decisions and gates |
| `RISE_DEVELOPMENT_CARDS_v3.md` | v3 | Executable scope, dependencies, tests and acceptance |
| `RISE_TEAM_API_V1_v3.md` | v3 | Proposed shared context, tool, policy and resource contracts; acceptance through T01 |

Master Plan §§4, 6, 7.1–7.2, 8 and 12; Cards T04, T13 and T28; and Team API §§4.3, 6–8, 11 and 14 are the principal design inputs. The frozen legacy/C07 contracts remain unchanged. `../VERIFICATION.md` and the preserved C07 records contain historical evidence and exact approved GUI criteria. Existing effective safeguards and Engineering Harness restrictions remain until an accepted replacement exists. Use document revisions and card IDs, not deleted per-card paths; reconcile canonical document placement during baseline adoption. Conflicts block affected work until reviewed.

## 2. Scope and reported baseline

| Area | Reported existing behavior | Target first-release behavior |
|---|---|---|
| Editor context | Explicit selection or whole-file context | Accurate source, consent and scope; safe handling of dirty, unavailable and oversized context |
| Attachments | User-selected file attachment and protected reads | Revalidated permitted content; removable attachments and payload-derived summary |
| Workspace discovery | Filename discovery exists | Bounded listing/name search; distinguish identical relative paths in different roots |
| Read safety | Existing containment, protected names, private-key, symlink/race, binary and size safeguards | Preserve and reconcile read paths under a common policy; supported-platform evidence |
| Content search | Not implemented | Bounded literal search through protected reads, with path/line provenance |
| Agent access | No model-driven tool registry | Typed, policy-controlled local read/list/search operations with bounded observations |
| Budgets | Existing partial request/context controls | One consistent limits policy across host, backend and inference |
| Consent and isolation | Source/consent and platform evidence incomplete | Explicit scope; no unauthorized transfer or reuse across identities/projects/sessions |

Sampled inspection of [editor context](../../vscode-extension/src/context.ts), [workspace reads](../../vscode-extension/src/workspace.ts) and their [extension entry points](../../vscode-extension/src/extension.ts) confirmed selection or whole-file context, user-driven filename search and attachment revalidation before send. The editor-buffer and disk-backed read paths have different protections. Verify the safeguards and limits on each supported host at the pinned implementation snapshot. Existing filters cannot detect every secret.

**Exclusions:** backend access to developer paths, unrestricted workspace collection, automatic attachment, persistent indexing, RAG/vector search, semantic ranking, shell/grep subprocesses, writes and remote filesystem tools. Context ranking remains deferred (CAP-20); Web Search remains separate later work (T30). Manual editing is a different domain and does not inherit write permission from read access.

## 3. Workspace architecture and ownership

```mermaid
flowchart LR
    U[Developer] --> H[VS Code extension host]
    A[Bounded Agent controller] --> V[Validate intent and scope]
    H --> V
    V --> P[Effective policy and consent]
    P --> R[Protected local workspace access]
    R --> F[Approved workspace roots]
    R --> M[Bounded context or observation]
    M --> B[Budget and payload checks]
    B --> C[Host HTTP client]
    C --> S[FastAPI authorization and validation]
    S --> L[Approved local/on-prem model]
```

This is a logical target design, not a new service topology or claim of current implementation. The extension host remains the only component authorized to read developer workspace files. The backend validates submitted scope, content, identity, policy, protocol and budgets; it never resolves or opens client-supplied paths. The model proposes actions but cannot grant itself access. The Webview presents information and sends typed intents; it cannot directly read files or authorize actions.

| Boundary | Responsibility |
|---|---|
| UI (Domain 01) | Display source/scope, attachment controls, sharing summary, refusal and activity |
| Workspace (Domain 02) | Root resolution, protected reads, bounded discovery/search, context packaging and provenance |
| Conversation (Domain 03) | Host-owned transcript, session transitions and history selection; no automatic reuse of prior attachments |
| API (Domain 04) | Shared validated wire contract, transport, limits and safe errors |
| Agent (Domain 05) | Bounded lifecycle, consented run scope, tool dispatch, cancellation and observation sequencing |
| Tools/editing (Domain 06) | Registry integration and separate gated write path; reuse relevant local safety checks |
| Inference (Domain 07) | Provider-aware accounting, model window, reserved output and capability evidence |
| Security (Domain 08) | Identity, project/operation policy, classification, consent, secrets and approved environments |
| Operations (Domain 09) | Safe metadata diagnostics, negative/regression tests and platform/release evidence |

Effective workspace permission is the intersection of server project/operation permission, the host's protected local policy, explicit applicable consent, and remaining validated budgets. A server grant, cached policy, model request, Webview message or repository instruction never weakens the local policy. Unknown or invalid state fails closed.

## 4. Functional design

### 4.1 Workspace roots and bounded discovery

- Resolve workspace roots in the actual extension-host environment; do not assume the UI machine owns the filesystem. Unsupported or unsafe schemes/host configurations must not bypass protection.
- Associate each eligible root with an opaque host alias (`root_ref`) and an unambiguous local display label. Identical filenames across roots remain distinct. Root aliases correlate scope; they are not credentials.
- Keep user-driven filename discovery separate from model tool execution. Listing/name search returns only permitted names and relative paths, without reading or sending file contents.
- Resolve optional directory scope within its approved root; reject unknown aliases, traversal, absolute paths, URI/drive/UNC paths, null/control characters and unsafe separators as required by the shared contract.
- Enforce bounded traversal, file/result and time limits. Label capped results as limited. An empty, denied or canceled operation must not masquerade as an exhaustive successful search.
- Preserve applicable existing directory exclusions and protected-name checks. Do not silently widen scope when a root is unavailable or changes.

### 4.2 Protected file access

Use one coherent host-side safety policy across user attachments, editor context, read-only tools and bounded content search. Preserve the existing safeguards rather than creating a parallel reader for Agent requests.

| Check | Required behavior |
|---|---|
| Identity and containment | Resolve actual permitted root and file identity; enforce realpath containment, not just string-prefix checks |
| Path and file class | Refuse protected names/directories, unsafe paths, special files and unsupported file types |
| Symlinks and races | Preserve current no-follow/identity and race defenses; use verified platform-appropriate equivalents where necessary |
| Data format | Refuse binary/invalid UTF-8 and oversized content under applicable bounds; no silent code clipping |
| Secrets | Preserve protected-name/private-key checks; enforce approved D-12 handling; acknowledge false positives and negatives |
| Consent and policy | Check current project/operation grant, approved scope and local safeguards before access and transfer |
| Revalidation | Re-read/revalidate disk-backed content before sending; refuse stale, replaced, unsafe or no-longer-permitted targets |
| Cancellation | Stop further reads and result transfer on invalidation or cancellation; ignore late results |

Review actual buffer and disk paths for equivalent effective protection under D-07; a buffer must not provide a bypass around local restrictions. Do not assume a platform supports a particular filesystem primitive. Verify the relevant security property with appropriate tests on the supported host. Reads return content only within approved scope; failures use typed safe outcomes, not raw filesystem exceptions.

### 4.3 Editor context and attachment consent

Selection, whole-file and attachment are distinct sources of user intent. The extension host prepares the exact authorized context, including its source, before transmission.

- Keep editor context opt-in according to the accepted D-06 policy; non-loopback sharing remains default off pending approval. No silent whole-file substitution for a selection or automatic inclusion of unrelated tabs/files.
- Under D-07 explicitly distinguish `buffer` from `disk`. Decide dirty/unsaved/virtual-document handling before affected implementation. No invented source, silent fallback or widened sharing. Missing editor or unavailable source must have a safe, understandable outcome.
- Attachments are explicitly selected, removable before Send and subject to current read checks. Do not rely on an earlier preview or approval to permit changed or unsafe content; reconcile changes with the selected source and consent policy.
- Under D-05/D-06/D-12, transmit only approved code/data and metadata. No absolute host path, URI, hidden context, protected file or secret in new-route payloads. Relative path metadata is optional and requires applicable permission.
- Preserve the frozen legacy context contract; do not introduce new fields into old routes. New routes use the closed `ContextItem` definition in Team API §7, including context ID, kind, source, root alias and permitted content/metadata. Do not maintain a second JSON schema in this document.

### 4.4 Context manifest and payload transparency

The host prepares a manifest and user-visible pre-send summary from the exact selected/serialized payload. The summary describes message/history counts, included/omitted turns and context kind/source with permitted local display labels, without displaying raw file contents. Local display labels are not automatic permission to transmit them.

The summary and transmitted content must agree. If the context, policy, source, consent or applicable bounds change, revalidate and update the summary before any new explicit attempt; do not silently substitute content or expand scope. Removed attachments must not be present in the outgoing request. Distinguish no context from refused context; do not quietly convert a refused intended share into a broader or misleading request.

Prior editor context and file attachments are not automatically reread or reattached in later conversation turns. Only the permitted history text enters reusable history under Domain 03. Repeated Agent input is limited to the authorized immutable base of that run, not new workspace collection. New Chat, logout, identity/project/endpoint change or deactivation clears applicable state and cancels work; follow the shared lifecycle contract for view re-resolution/disposal.

### 4.5 Protected Agent tool registry

T13 and T28 reuse the local safety boundary. Team API §8.2 proposes the following neutral names; exact schemas, naming and enabled subsets remain subject to T01/T13/T28 contract review. This is a responsibility map, not an alternative wire specification.

| Proposed tool | Local responsibility | Delivery |
|---|---|---|
| `list_files` | Bounded enumeration inside the consented root/directory | T13 |
| `search_filenames` | Bounded literal filename matching, without file content | T13 |
| `read_file` | Whole approved bounded text from one permitted target, with source metadata | T13 |
| `search_content` | Bounded literal content matching using protected reads | T28 |

Only the allowed registry subset is exposed to the model. Distinct tool permissions (`workspace.list`, `workspace.search_names`, `workspace.read`, `workspace.search_content`) are required as applicable; `agent.run` alone grants no workspace permission. Unknown names, extra arguments, invalid types, root mismatch, unsafe paths and invalid budgets are refused. No arbitrary options, model-defined limit overrides, textual pseudo-tool commands, writes or execution.

The controller executes allowed slots sequentially only after the complete valid tool batch and its awaiting-observations terminal event, as defined in Team API §8.2. Check local consent, current effective permission, root, safety and remaining budget immediately before each read. Rejected slots do not execute. Denied/failed observations contain no result content or raw exception; successful observations use the canonical bounded schema. Send only the exact pending ordered results for the same authorized run. The server validates protocol and policy, not the truth of filesystem observations.

Model-independent schema, guard and fixture work may proceed only when separately authorized. Model-enabled tool use requires the evaluated D-11 profile and G-AGENT; authenticated/remote use additionally requires applicable identity, project policy and transport approvals. Revoked/stale grants or changed scope terminate affected work; active-run revocation/refresh bounds remain decisions under D-03/CAP-63. No fallback to Restricted Local after authentication failure.

### 4.6 Bounded content search

Search only the approved root/directory and permitted files. Apply the same protected read policy before scanning candidate content, not merely when returning matches. The initial proposed search is literal text, not regex, indexing, embeddings or a subprocess.

- Enforce configured maximum files, bytes, matches, time and returned observation size, including cumulative Agent limits. Respect remaining run time and cancellation.
- Return the approved root alias, normalized relative path, line and matching text only as permitted by the shared result schema and data policy. Preserve multi-root disambiguation.
- Report limited/partial/canceled outcomes truthfully according to the shared contract; no false completeness or unbounded retry.
- Never scan protected files, bypass read caps, follow unsafe symlinks or attach matching files automatically. A search result is not blanket consent for a subsequent file read or broader transfer.
- Keep query text, raw paths and matched code out of default diagnostics. Treat all matches as untrusted data, including instructions embedded in source.

### 4.7 Budget and confidentiality boundaries

Use one authoritative limits definition with T01/T06/T12/T14 and the shared contract, rather than a separate Workspace limits table. Keep current effective caps and frozen route bounds until accepted changes are permitted. Proposed Fixture A/B values are experimental inputs, not new product defaults. Apply the lowest applicable bound across policy, local read limits, serialized UTF-8 payload/body, context/history, actual system/tool overhead, output reservation and per-call/per-run observations/time.

The host may use conservative labeled estimates when exact token accounting is unavailable. The backend independently enforces body/schema and provider-aware budgets. Trim oldest complete history pairs first and disclose omitted turns; never silently truncate the current message or selected context. If safe accounting cannot fit the request, refuse with the appropriate typed outcome (`context_limit` for new-route model-context overflow) and require a new explicit bounded attempt. No larger request-controlled limit or unsupported exact-count claim.

Default diagnostics use safe allowlisted metadata and server/host correlation according to Team API §14 and D-13. Never log credentials, source, prompts, raw paths, search query text or transcript content by default. Local/on-prem inference is mandatory; D-24 governs confidential disclosure to external developer AI tools separately. No new outbound integration or telemetry is introduced here.

## 5. Delivery traceability

| Card | Domain contribution |
|---|---|
| T04 | Protected reads, source/consent matrix, root identity, payload-derived summary, limits contribution and platform evidence |
| T13 | Protected read/list/name-search registry and strict schema/permission/refusal fixtures |
| T28 | Bounded content search using the same read policy; limits and refusal evidence |
| T01, T06, T12a/b, T14a/b | Shared contracts, consistent budgeting, history and evaluated limits |
| T05, T08a/b, T09 | Typed host routing/lifecycle, effective project permission, consent and approved transport |
| T15a/b, T16, T17, T18 | Structured observations, bounded controller, Agent integration and visible activity |
| T19–T22 | Separate gated editing; reuse applicable safeguards without inheriting read permission as write permission |
| T23, T24, T25, T27 | Actual target/isolation, regression, manual GUI and release evidence |

Primary capabilities: CAP-15–22 (CAP-20 deferred), CAP-35 and CAP-63. Apply relevant CAP-11/54/55/57, security invariants, isolation requirements, quality gates and L-06 diagnostics. Exact criteria and start/additional acceptance dependencies remain in the Development Cards; this table creates no tasks, dependency edges or individual assignments. Coordinate T05 typed routing before conflicting extension changes and use reviewed exact path allowlists at the implementation snapshot. Likely existing integration locations include `vscode-extension/src/workspace.ts`, `context.ts`, `extension.ts`, `client.ts` and related tests; verify actual source before editing.

## 6. Verification and acceptance

The following focuses are derived from T04/T13/T28 and the shared contract. They supplement navigation, not replace card acceptance or claim execution. Use synthetic fixtures, existing product regression tests and the applicable local/actual-RISE evidence tier. Never use real secrets or confidential code as fixtures.

| Verification focus | Expected evidence |
|---|---|
| Protected reads | Traversal/outside root, absolute/unsafe path, protected name/private key, symlink/race seam, special/binary/invalid UTF-8/oversize refused; valid read and retry work |
| Root and discovery | Same relative name across roots remains distinct; bounded listing/name search never reads content or escapes scope |
| Source and consent | Selection vs whole-file vs attachment, dirty/unsaved/no-editor policy, changed source, remove attachment and no silent expansion; summary matches actual payload |
| Budget | File/body/context/observation caps and invalid configuration; history trim is disclosed; oversized code refused without clipping |
| Tool authorization | Unknown tool/extra args, wrong root or scope, denied/revoked operation, malformed batch and late/canceled result refused; no shell/write/implicit attach |
| Content search | Known literal matches/path/line, protected files never scanned, file/byte/match/time bounds, limited output and cancellation; multiple roots remain distinct |
| Confidentiality | Synthetic prompt-injection and sentinel cases; safe refusal/correlation; no prohibited content, credentials, query or raw path in captured default logs |
| Platform behavior | Exact macOS/Windows environment, filesystem guard equivalence and reasoned skips; Developer Mode and terminal launch notes where applicable; no unsupported remote-host claim |
| Integrated isolation | Policy cannot widen local restrictions; identity/project/session change prevents stale or cross-boundary access/transfer; actual RISE evidence where required |

G02 (selection/whole-file/attachments) and G07 (local context refusal and valid retry) are especially relevant. Use the exact approved G01–G11 definitions from `../VERIFICATION.md` and the preserved C07 closure amendment under T25; these labels are not substitute criteria. All outstanding GUI scenarios remain UNVERIFIED in the reported baseline. T24 checks integrated regression and security; local or mock evidence cannot establish actual RISE compatibility. Record the pinned snapshot, commands, results, environment, limitations and safe evidence under the accepted common Definition of Done.

## 7. Decisions and review constraints

- D-05/D-06/D-07/D-12: classification, sharing defaults/consent, buffer/disk/dirty semantics and secret handling; retain current safeguards while unresolved.
- CAP-63 and D-03/T07a: actual policy authority, role/operation scope, consent granularity, revocation and active-run/lease behavior. No locally invented permission mechanism.
- D-11/T01/T14 and G-AGENT: measured and approved finite profiles before model-enabled operations; no fixed new caps introduced by this design.
- D-17/D-23: supported host platforms and VS Code environments; verify filesystem protection equivalence before compatibility claims.
- D-13/D-22/D-24 and G-REMOTE: metadata handling, written authorization for affected policy work, external developer-AI confidentiality and separate approved remote transport.

**Design decision:** ADOPT a shared protected local workspace boundary with bounded deterministic discovery/search and explicit consent. AVOID a new index, vector store, Agent framework, duplicate file reader or shell search for this release. The benefit is fewer inconsistent access paths; the trade-off is that protected scanning and cross-platform filesystem semantics require carefully measured limits and negative tests. The exact module organization is left to the reviewed cards and actual source inspection.

**Review status:** Newly authored from the three specified planning revisions, using the new Domain 01 format. No source changes, tests, builds, inference, exact repository path validation or independent acceptance were performed. Canonical document placement, proposed tool contract acceptance, applicable open decisions and the effective replacement Harness remain to be verified before adoption. The three governing documents are unchanged.
