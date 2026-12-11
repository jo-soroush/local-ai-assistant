# RISE Local AI Coding Assistant — Evidence Format

- **Document ID:** RISE-HARNESS-EVIDENCE-01
- **Revision:** 1.1 — optional checker schema v2 alignment, 2026-12-11
- **Intended location:** `harness/docs/EVIDENCE_FORMAT.md`
- **Status:** DRAFT FOR TEAM REVIEW — not yet effective; no implementation, access, merge, disclosure or release authorization.

## 1. Purpose and authority

Define the minimum records that make a bounded change reproducible, reviewable and traceable to the exact authorized card and tested candidate. Governed by RISE-MASTER-00 v4 §§9–11, 14, RISE-DEVELOPMENT-CARDS-01 v3, RISE-TEAM-API-V1 v3, the proposed Engineering Policy §§4–8, Development Workflow and Review Policy. Apply the original card criteria and applicable gates, not this document as a substitute checklist. Preserve `docs/VERIFICATION.md`, frozen `docs/tasks/C07_TASK_CONTRACT.md`, the approved C07-REV-GUI-01 amendment and historical evidence, including unsuccessful attempts and attribution limits.

Use three logical records: TASK (before work), SNAPSHOT (actual candidate and execution), REVIEW (independent human disposition). A concise Markdown handoff or corresponding sections and links in an existing Jira issue/GitLab MR are sufficient. Do not duplicate source, task status, test logs or approval records in a second database. CI artifacts may supply evidence by reference. These records are required in substance where applicable, not three mandatory new files per card. No new JSON wire protocol or application data store is introduced.

## 2. Identity and provenance

| Identity | Required representation / boundary |
|---|---|
| Task | Executable card ID and exact accepted revision, original criteria references, authorization reference, allowed scope, baseline Git object ID. Aggregate parents are not implementation tasks. |
| Candidate | Full actual Git HEAD and MR head where applicable, actual dirty/untracked changes relevant to the tested build, base and candidate diff identity, relevant non-secret input identities, consumed contract/dependency revisions. A commit alone does not identify a dirty build. |
| Runtime/build | Tested package/build identity, OS/architecture, relevant language/runtime/dependency versions, configuration/profile, model identity/digest and prompt version when applicable. Distinguish source, compiled code, installed VSIX and running service. |
| Check | Stable case/criterion reference, candidate reference, required evidence tier and method, actual command or procedure, outcome, attribution and safe artifact reference. |
| Review and acceptance | Exact reviewed candidate and task revision, different human implementer/reviewer, MR/review reference, actual decision authority and reference, applicable gates. Do not invent approval, signature or date. |

Use full Git object IDs and SHA-256 of exact bytes for relevant authorized non-secret artifact hashes; label the algorithm and what was hashed. For a dirty candidate, identify the actual diff and applicable untracked/generated inputs or a reproducible snapshot of them; record exclusions and why they do not affect the claim. Use normalized repository-relative artifact labels without developer home paths. An immutable CI job/artifact reference with matching source/build identity may avoid redundant local hashing. Never read or hash a secret to complete an inventory. Record actual observed missing identity as a limitation; missing mandatory provenance blocks the affected acceptance. A hash identifies bytes, not correctness, authenticity, completeness, authority or safety.

## 3. Logical records and minimum content

### 3.1 TASK — authorized baseline

Record before implementation: task/card and accepted input revisions; Jira reference and relevant decisions/gates; accountable human implementer and separate human reviewer; actual starting HEAD and existing dirty work; start dependencies and additional acceptance dependencies; original acceptance criteria; exact permitted paths and exclusions; authorized test environment/access, data and operations; development branch and explicit commit/push permission if granted; planned check methods/tiers and expected evidence; recovery requirement when applicable. Distinguish contract-only or deterministic preparation from model-enabled work. Missing required approval means affected work is BLOCKED. A changed scope or criteria must cite the authorized amendment, not overwrite the original task. No future artifact hash is required before work exists.

### 3.2 SNAPSHOT — implementation and verification

Record the TASK reference; actual candidate identity from §2; actual changed files and scope inspection; relevant configuration and dependencies; actual check results; safe artifact references; deviations, unresolved gaps and residual risks; evidence of permitted recovery if needed; actual diff/MR reference and readiness for review. Identify the exact environment and candidate used for each run, including if earlier runs used a different snapshot. Include unsuccessful attempts and rechecks, not just the final green summary. Never call a planned test executed. Document-only work still needs a scoped actual check (for example document diff and source/contract reference inspection), not an invented product test.

### 3.3 REVIEW — independent human disposition

Record TASK/SNAPSHOT references, exact reviewed candidate, reviewer identity and role, reviewer method and actual commands/checks, original criteria coverage, findings and their dispositions, stale or reused evidence, limitations and verdict. Human peer review by a different team member is mandatory under the accepted team process; approved AI review is supplemental and attributed as such under D-24. Record acceptance/merge decisions separately from the review verdict in the same MR/task record or by reference. Do not fabricate a missing approval. If acceptance is pending, say so. A change to the candidate or relevant consumed input requires renewed affected checks and review of the final identity. Keep the prior review as history.

## 4. Check record format

| Field | Content |
|---|---|
| Case / criterion | Original card acceptance item, applicable QG/SI/L/G ID or other approved test reference; stable local case ID if useful. |
| Required / applicability | Required or supplementary, with scope/applicability reason; do not reclassify mandatory criteria without authorized revision. |
| Candidate / tier | Exact candidate, build/runtime identity as needed; evidence tier when inference-related. |
| Method / attribution | Actual method, actor or observed source, execution date/time (with offset or UTC when relevant). |
| Procedure / expected | Exact invoked command and working directory, or reproducible manual/static procedure; expected behavior and relevant fixture/configuration. |
| Actual / outcome | Observed behavior and result; relevant counts, exit status, timing, warning/skip/error details, limits and failure reason. |
| Evidence | Authorized safe output excerpt, immutable CI job/artifact or other inspectable reference with identity. |

For executed automated commands record actual exit code, available pass/fail/skip/error/cancel counts, warnings and elapsed time where relevant. Use N/A with reason for unavailable runner-specific counters, not fabricated zeros. A nonzero exit must remain visible; classify infrastructure/permission failures separately from failed assertions with actual evidence. Never convert a failed required check to PASS because a different command succeeds. A successful rerun supersedes the result only for its identified candidate/environment and actual coverage. A blocked or unexecuted check has no invented exit code. Non-command observations identify the observer, source and procedure rather than a synthetic exit. A test exit alone is insufficient if required behavior or coverage is missing.

| Method | Interpretation |
|---|---|
| AUTOMATED | Actual executed test/check; identify runner, invocation and output. |
| HUMAN_OBSERVED | Direct human observation with observer, procedure, runtime and result. |
| STATIC_INSPECTION | Direct inspection of actual source, configuration, diff or records; no runtime behavior inferred. |
| REPORTED | Relayed result with original source/attribution, including historical OWNER-REPORTED evidence; not independent reproduction. |
| INFERENCE | Reasoned expectation or hypothesis; cannot establish required verified PASS. |

These are proposed handoff labels, not replacements for the historical labels in `docs/VERIFICATION.md`. Use the required evidence method and tier; a reported or static result cannot replace required executed, independent or real-target evidence.

## 5. Results, findings and decisions

Apply Engineering Policy §6 and Review Policy §§5–6. PASS for an individual check means its expected behavior is actually supported at the required method/tier. Review PASS means all applicable mandatory review criteria are supported on the identified candidate. Card acceptance additionally requires original criteria, additional acceptance dependencies and gates. FAIL means a mandatory criterion failed; UNVERIFIED means not established; BLOCKED means required evidence, approval or prerequisite is unavailable. Preserve both known failures and blockers when they coexist. NOT APPLICABLE needs an evidence-backed scope reason. DEFERRED or ACCEPTED RISK requires an explicit permitted decision, authority, rationale and scope; include destination for deferrals. Neither satisfies an unmet mandatory criterion or overrides a non-waivable gate. No conditional PASS.

For each finding record stable ID, original snapshot, file/line or relevant criterion, severity, observed evidence, impact and mandatory/applicability basis. Keep original observations. FIXED needs fix reference, new snapshot and affected recheck. NOT APPLICABLE needs rationale. DEFERRED/ACCEPTED RISK needs the applicable recorded authority; do not infer it from MR comments, a green pipeline or reviewer seniority. Open mandatory gaps prevent acceptance regardless of severity; no unresolved Critical/High finding may be silently waived. Record known failures even if evidence validation itself is incomplete. Record the final human review, actual MR approval and applicable team/gate acceptance by reference; separate the technical verdict from workflow status and deployment permission.

## 6. Required specialized evidence

| Area | Additional content when applicable |
|---|---|
| QG-01–QG-08 / T02 / T24 | Exact canonical or approved equivalent commands, candidate and environment, regression/negative outcomes, scope and security inspection, CI job/pipeline identity and actual merge-block evidence. T02 owns runner and artifact configuration under D-18/D-24. |
| T03a/T03b / L-01–L-09 / QG-06 | Safe correlated events and executed sentinel checks across relevant paths; record request/run correlation, stage/timing boundaries, expected safe fields and absence of prohibited synthetic payloads. Do not claim universal confidentiality from a sample. |
| T06 / T12a / T12b | All required overflow paths and unrelated-error mapping, exact counting/window basis or conservative estimate, prompt/tool/output budget and refusal/trim behavior; preserve legacy contract. |
| T14a/T14b / D-10/D-11 | Pre-approved rubric/thresholds/repeats/settings, task/variant and fixture revisions, model/runtime/digest, prompt/profile, limits, hardware, raw per-run outcomes, safety and semantic scores separately, reset/final state, timings and usage; variation and uncertainty as required by Master Plan §11.1.3. Do not tune acceptance thresholds after observing scored results. |
| T19–T22 / G-WRITE | Authorized target class, synthetic base/version/candidate identity, diff/approval binding, negative checks, refusing stub before write gate, observed apply/reject/undo and unrelated-state preservation. Proposed/applied/checked/tested outcomes stay separate. |
| T23 / D-15/D-16 / G-MULTIUSER | Actual approved RISE topology/model/worker identity, isolated identities/projects, actual submission/generation/queue/overload/cancel observations, capacity/latency and isolation outcomes; seven submissions is provisional, not verified concurrency. |
| T25 / G01–G11 | Exact original variants from approved C07 amendment and `docs/VERIFICATION.md` §12, identified VSIX/build/runtime, observer, synthetic actions and fault fixtures, expected/actual UI, numerical timings and evidence per variant. Repeat affected scenarios at qualifying final build after T05/T18/T22. |
| T26/T27 | Approved target setup, compatible extension/backend/profile versions, deployment and rollback reproduction by second person, demonstrated restored chat, required T02/T24/T25/T26 and all applicable release gates. |

Keep three inference evidence tiers distinct: deterministic mocks/FakeProvider; approved real local model; actual approved RISE target. A mock/local PASS cannot establish actual RISE compatibility, performance, isolation or capacity. Cancellation evidence distinguishes user action, client stop, transport closure, backend cancellation and observed inference termination; no GPU-end guarantee from transport evidence. Missing approved access blocks affected required checks, not unrelated authorized development. Do not disrupt shared services to produce a sample. T29/T30 remain separately gated later work; G-PERSIST is deferred.

## 7. Storage, confidentiality and integrity

Use approved Jira/GitLab references and restricted artifact storage; follow applicable data-owner/RISE decisions and D-13/D-24. Prefer minimal metadata and synthetic fixture identifiers. Never store raw tokens, credentials, private keys or secret-file content in evidence, console output, artifacts, snapshots, screenshots or external AI input. Do not copy or hash protected secret files; do not expose confidential source, prompts, attachments, transcript or raw query text in default diagnostics/evidence. Any exceptional non-secret confidential artifact must have explicit permitted data class, access and retention before capture or transfer. Sanitize output before publication; do not claim redaction is infallible. Use actual safe evidence references rather than inventing excerpts. If safe required evidence cannot be obtained, record BLOCKED and escalate to the relevant authority. No new retention periods, runner access or external disclosure permissions are established here.

`docs/VERIFICATION.md` retains dated executed evidence and historical decisions; add new qualifying evidence or references without rewriting earlier results. Jira tracks assignment/status; GitLab owns MR/CI evidence. Keep artifact integrity manifests separate from approvals. Harness `SHA256SUMS.txt` identifies accepted Harness files; it is not a signature, runtime safety proof or gate authorization. Preserve previous accepted manifests and approved non-secret recovery records when transitioning. Do not include generated secret-bearing files in checksums or archive them for completeness.

## 8. Automation and transition boundary

The proposed replacement `tools/evidence_check.py` and `tests/test_evidence.py` validate the optional schema v2 below. This is a reported-record consistency diagnostic, not a test runner, GitLab/Jira integration, repository/artifact verifier, permission system or approval gate. Use it only on explicitly selected, authorized non-secret records. The three logical handoff records remain sufficient as Markdown/MR sections; optional JSON is not a second mandatory record system. The machine format is a subset of the full human evidence requirements in §§2–7. A consistent record does not establish that all real requirements were captured. Keep complete source, scope, command, environment, test and decision evidence in the approved task/MR record or by reference.

The legacy checker, tests and evidence format are incompatible with schema v2. Preserve their exact historical versions, evidence and recovery records until the team accepts the replacement as a coherent baseline. Do not silently convert legacy evidence or install only one of the three coupled files. Review and accept the exact replacement Harness baseline as required by Engineering Policy §8. Neither this document nor a checker result grants implementation, access, merge, acceptance or release authority. No signing infrastructure, custom evidence service or additional tool is required.

### 8.1 Optional machine-readable schema v2

All three inputs are UTF-8 JSON objects, each with integer `schema_version: 2` and its respective `record_type`. The checker reads explicitly selected regular files (maximum 1 MiB per record). It rejects protected path names, direct symlinks, FIFOs and other non-regular inputs, invalid UTF-8, duplicate JSON keys and non-JSON numeric constants. These are best-effort checks. Use authorized non-secret files only and avoid directory links to protected data. The checker cannot establish path confinement or detect secret contents. These fields do not replace the human evidence required above.

| Record | Fields checked by the proposed implementation |
|---|---|
| TASK | `task_id`, `task_revision`, `authorization_reference`, full `baseline_commit`, `implementer`, assigned `reviewer`, nonempty unique `criteria` and `required_checks`. No final `snapshot_id` or `artifact_manifest` in TASK. |
| SNAPSHOT | Same `task_id`, `task_record_id`, full `candidate_commit`, `candidate_reference`, nonempty `artifact_manifest` of normalized relative labels and lowercase SHA-256 values. No self-referential `snapshot_id`. |
| REVIEW | Same `task_id`, `task_record_id`, `snapshot_id`, arrays `checks` and `findings`, `review` and `team_decision` objects. For machine serialization the checks described in logical SNAPSHOT are carried in REVIEW; link the actual execution evidence rather than rewriting it. |

- Compute `task_record_id` as SHA-256 of TASK's canonical JSON bytes; compute `snapshot_id` as SHA-256 of SNAPSHOT's canonical JSON bytes. The exact algorithm is `json.dumps(record, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")`, then `hashlib.sha256(...).hexdigest()` (the checker's `record_digest`). Whitespace in the input file does not determine the digest. Preserve the original TASK and create a new bound candidate when the input changes. Full Git IDs are 40 or 64 lowercase hexadecimal characters; artifact digests are 64. Manifest paths are labels only: the checker never opens, hashes or proves completeness of those artifacts.
- Each required check contains unique `name`, `command` (exact command or procedure reference), `method`, `tier`, `criterion` (an exact member of TASK.criteria). Each criterion needs a required check. Observed checks contain those same fields, `snapshot_id`, `result`, `evidence`. Duplicate names, absent required checks, stale snapshot, wrong command/method/tier or criterion block consistency. For `AUTOMATED`, PASS/FAIL require an integer `exit_code` from the check itself, zero/nonzero respectively. A recorded nonzero integer exit yields FAIL even if the record says BLOCKED or UNVERIFIED or supplies blocker text. When the check could not execute, record BLOCKED with evidence and omit `exit_code`. Any optional `blocker` text must be nonempty. Keep a setup command's own exit in its separate evidence. UNVERIFIED checks omit `exit_code`. Non-automated observations require `observer` and omit `exit_code`. Methods are `AUTOMATED`, `HUMAN_OBSERVED`, `STATIC_INSPECTION`, `REPORTED`, and `INFERENCE`. Inference cannot verify a required criterion or claim PASS. Methods and tiers describe actual evidence. The checker compares their declared labels.
- Tiers: `NOT_APPLICABLE` (non-inference work where appropriate), `DETERMINISTIC` (synthetic/mocks and deterministic checks), `LOCAL_MODEL` (real local model), `RISE_TARGET` (actual approved RISE target). The observed tier must match the required tier. DETERMINISTIC evidence cannot satisfy LOCAL_MODEL. DETERMINISTIC and LOCAL_MODEL evidence cannot satisfy RISE_TARGET. Check results: `PASS`, `FAIL`, `BLOCKED`, `UNVERIFIED`. Record applicability and authorized deferrals separately in the wider human handoff.
- Required checks are those named in `TASK.required_checks`. Missing required checks and required checks marked BLOCKED or UNVERIFIED keep the verdict BLOCKED unless FAIL takes precedence. A valid supplementary check marked BLOCKED or UNVERIFIED does not independently block consistency. For an automated check in either state, optional nonempty `blocker` text stays in the source record. The diagnostic notes the reported blocker without copying that text into the output. Supplementary checks still undergo applicable validation. A reported failure or observed nonzero exit still yields FAIL.
- Findings: each has unique `id`, original `snapshot_id`, `severity` (`LOW`, `MEDIUM`, `HIGH`, `CRITICAL`), `criterion`, `evidence`, Boolean `mandatory`, `disposition` (`OPEN`, `FIXED`, `NOT_APPLICABLE`, `DEFERRED`, `ACCEPTED_RISK`, `UNVERIFIED`). FIXED additionally requires `fix_reference`, `verification` and current `fix_snapshot_id`; NOT_APPLICABLE requires `rationale` and current `reviewed_snapshot_id`. DEFERRED/ACCEPTED_RISK require `rationale` and `authority_reference`; DEFERRED also requires `destination`. Mandatory findings cannot be satisfied by deferral/risk acceptance; severe risk dispositions require separate authority review. The checker retains reported failures even alongside blockers; a human still establishes applicability, actual recheck and authority.
- `review` contains matching `task_record_id` and `snapshot_id`, `reviewer` (same stable declared identity as TASK.reviewer; different from implementer), `reviewer_kind: "HUMAN"`, `independent: true`, `conclusion` (`PASS`, `FAIL`, `BLOCKED`, `UNVERIFIED`) and `evidence`. Identity comparison trims whitespace and case-folds; it cannot detect aliases, prove independence or authenticate accounts. Report supplemental AI review separately under D-24.
- `team_decision.status` is `PENDING`, `APPROVED` or `REJECTED`. An approved/rejected record additionally requires `authority`, `reference`, matching `task_record_id` and `snapshot_id`. Rejection blocks consistency. An APPROVED record whose declared `authority` matches the TASK implementer after trimming and case-folding also blocks consistency. For a collective decision, identify the collective authority and cite the decision record. The implementer may participate in that decision. The checker cannot determine from free-text authority and reference fields whether a decision was actually collective, identify aliases or authenticate people or approval. A consistent PENDING record means acceptance is still pending.

From the repository root, using three explicitly selected safe JSON input paths (replace the illustrative paths with the actual authorized inputs):

```bash
python3 -B harness/tools/evidence_check.py TASK.json SNAPSHOT.json REVIEW.json
```

Evidence evaluation returns JSON with `status` and `reasons`. Exit 1 means FAIL (reported failure, including a nonzero check exit, a mandatory/severe open finding or review FAIL). Exit 2 means BLOCKED (missing or incomplete required evidence, an inconsistency, or an invalid record). Exit 3 means CONSISTENT_NOT_ATTESTED (reported records are structurally consistent). FAIL takes precedence over BLOCKED while retaining available reasons. `--help` prints help to stdout and exits 0 without evaluating records. Invalid CLI arguments print usage and an error to stderr and exit 64 without a JSON verdict. `unittest` regression execution uses conventional test-runner exits. The checker remains optional and its exit codes do not establish acceptance or a passing CI test gate.

### 8.2 Synthetic three-record example (mandatory documentation regression)

The following three JSON objects are a synthetic fixture from the matching test suite. All identities, Git IDs, artifact digests, decisions and check observations are fictional; no real task, command execution or approval is asserted. The `task_record_id` and `snapshot_id` are computed from the actual example objects using the canonical digest above. Expected diagnostic: CONSISTENT_NOT_ATTESTED (exit 3), with team decision PENDING. The examples demonstrate only the executable subset, not a complete real task authorization or evidence packet.

**TASK**

```json
{
  "schema_version": 2,
  "record_type": "TASK",
  "task_revision": "synthetic-v1",
  "authorization_reference": "synthetic approval reference",
  "implementer": "person-A",
  "reviewer": "person-B",
  "task_id": "HARNESS-SYNTHETIC",
  "baseline_commit": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "criteria": [
    "original criterion A"
  ],
  "required_checks": [
    {
      "name": "unit",
      "command": "python3 -B -m unittest",
      "method": "AUTOMATED",
      "tier": "DETERMINISTIC",
      "criterion": "original criterion A"
    }
  ]
}
```

**SNAPSHOT**

```json
{
  "schema_version": 2,
  "record_type": "SNAPSHOT",
  "candidate_commit": "dddddddddddddddddddddddddddddddddddddddd",
  "candidate_reference": "synthetic candidate diff",
  "task_id": "HARNESS-SYNTHETIC",
  "task_record_id": "e5c01f2e9ac8081bcd39888a2e1a3bcf68e9b92d337a617d683cda1995a33507",
  "artifact_manifest": {
    "synthetic.txt": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"
  }
}
```

**REVIEW**

```json
{
  "schema_version": 2,
  "record_type": "REVIEW",
  "task_id": "HARNESS-SYNTHETIC",
  "task_record_id": "e5c01f2e9ac8081bcd39888a2e1a3bcf68e9b92d337a617d683cda1995a33507",
  "snapshot_id": "b9fa7823ae28be9b617ee1de6844150dc6934be6333d4e2843d001f42ffdff3e",
  "checks": [
    {
      "name": "unit",
      "command": "python3 -B -m unittest",
      "method": "AUTOMATED",
      "snapshot_id": "b9fa7823ae28be9b617ee1de6844150dc6934be6333d4e2843d001f42ffdff3e",
      "tier": "DETERMINISTIC",
      "criterion": "original criterion A",
      "result": "PASS",
      "exit_code": 0,
      "evidence": "synthetic runner record"
    }
  ],
  "findings": [],
  "review": {
    "task_record_id": "e5c01f2e9ac8081bcd39888a2e1a3bcf68e9b92d337a617d683cda1995a33507",
    "snapshot_id": "b9fa7823ae28be9b617ee1de6844150dc6934be6333d4e2843d001f42ffdff3e",
    "reviewer": "person-B",
    "reviewer_kind": "HUMAN",
    "independent": true,
    "conclusion": "PASS",
    "evidence": "synthetic review reference"
  },
  "team_decision": {
    "status": "PENDING"
  }
}
```

The regression `test_documented_three_record_example_matches_checker` reads these exact three JSON blocks in order and evaluates them against the replacement checker. Keep them synchronized with the implementation and test suite; do not remove or skip the regression to obtain a passing suite.

**Design disposition — ADOPT as a proposal:** use concise snapshot-bound Markdown/MR evidence with reusable CI references. Benefit: clear traceability and less duplicate administration. Trade-off: reported metadata and hashes cannot prove human independence or completeness; independent review and actual execution remain essential.

**Authoring limits:** The optional schema v2 is aligned to the supplied proposed checker and test source, not a team-approved active contract. No actual repository/Jira/GitLab inspection, product test execution, external disclosure, commit or deployment is claimed. Compatibility of the three-file candidate is checked separately by the isolated Harness regression run. Independent review, repository installation, activation and actual enforcement remain pending.
