# C07 — Post-implementation snapshot

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27). The dated record below remains verbatim historical evidence, including then-current OPEN/uncommitted statements, results and UNVERIFIED limits.

## Current status and provenance — 2026-11-27

Current HEAD is `4db39829b7b680634928cee1806df1fe2656db60`: B4-1 committed only the frozen contract; B4-2 is not committed. Owner-confirmed independent Claude PASS applies to isolated B1 inference-task cancellation and B2 interruption/recovery at the compiled-client/lifecycle-helper boundary. B3 and durable B1/B2 evidence preservation are independently reviewed PASS and OWNER-APPROVED. These verdict/approval attributions are OWNER_REPORTED. **C07/MS-01 remain OPEN, not finally accepted.** Exact physical GPU-end timing, shared-instance inference termination, full B2 GUI behavior, real GUI-08 cutoff and missing numerical GUI timings remain UNVERIFIED.

Byte-exact pre-correction documents are preserved under private original set `C07-P1D1-2026-11-27`; its manifest SHA256 is `dd15d1e80712ee64045bd8edc1434c76078c75c10cb291190778cb21d57c114e`. This publication derivative changes historical bodies only by authorized private-path replacements. Angle-bracket labels are redaction placeholders, not real paths or URLs. Pre-correction document digests in earlier manifests identify **private-original revisions**, not current publication copies; source/test and private runtime-artifact digests are unchanged. Earlier “current”/“outstanding” descriptions apply at their recorded date. The final addendum supplies the latest publication-copy identities. No application test was rerun or earlier evidence overwritten.

## Historical snapshots (original chronology; private paths redacted)

Baseline HEAD: dd407a92ef8933aa86d722a5f4b62c5f9f2a2c19. Dirty/uncommitted implementation. Frozen task is C07_TASK_CONTRACT.md; this manifest is separate from that pre-implementation contract. No Claude verdict or owner acceptance is recorded.

Final executed checks: Python 147 passed (1 warning), TypeScript 132 passed, typecheck exit 0; git diff --check exit 0. Evidence and measurement boundaries: C07_EVIDENCE.md. Real GUI and actual inference termination remain UNVERIFIED; MS-01 closure BLOCKED.

Only the non-secret changed C07 inputs below are hashed. Existing source/configuration is pinned by baseline HEAD. Pre-existing untracked root draft and .DS_Store files were preserved, are not implementation inputs and are excluded. This manifest excludes itself to avoid self-reference. No secret/protected files were read for this inventory.

| File | SHA256 |
|---|---|
| `backend/app/llm/base.py` | `df1d1bb3ed7e2f782274106f7e1c56e978c5f29297796f500fe0e17ba3f58583` |
| `backend/app/llm/ollama.py` | `a567bb2941dce57dc0433000ecd1a2fb7781c0e6c7e9af3ccbc4cb275d4a55cd` |
| `backend/app/main.py` | `4ea4b59a1c14c3c3251c2cbfc1d0b87aa99751dd30acc09fafeca6e4e7c5adf2` |
| `backend/app/streaming.py` | `960cce7aeaa23e9738da06d6e7ad2f83449457501f6fbfe29e1154e886a3ec1b` |
| `backend/tests/test_streaming.py` | `ea023533deeb78d04641df66041c62e792f54b772fcdbfa805c637a4fe547174` |
| `docs/ARCHITECTURE.md` | `f3396e7cb9a2c1eab10478d5e021553ee92d4259176f625dfc9818adbe88e2a7` |
| `docs/LIMITATIONS.md` | `3ad5684defe733b770893913ee248a37975f144edddaf3abf4709b620f348655` |
| `docs/tasks/C07_EVIDENCE.md` | `540710c1b054007c0423a6e739f2bdc2c87dd2364fda25d2eceb56b9d8878bbd` |
| `docs/tasks/C07_TASK_CONTRACT.md` | `81e81e3afba972aed0e0b0257b53f006ef0a871ccf217e88cb7a3b9331ab329e` |
| `vscode-extension/src/extension.ts` | `1a46a20a7f9c6f927c175f1382c3c8ce6f07fbce759228268314cb50b85b4559` |
| `vscode-extension/src/stream.ts` | `2c84375563c5434af48bde7917e61fde3a6c5b48ce93422d32eca5a4ff9afad5` |
| `vscode-extension/src/test/sidebar-wiring.test.ts` | `d5b61bdd4dcfe56f9ffd65162e9fe8eebace3bf7fec89df060084ab3f74cdf88` |
| `vscode-extension/src/test/stream.test.ts` | `6d0264a556ffb3be85b32ea001347e38e33f37e812d6f9aaf0206a74ca3d2743` |
| `vscode-extension/src/test/webview-model.test.ts` | `7c3b23cd3cdfb480dad673656dd33477be429753d6e4788e7f7e82b82cb1dca7` |
| `vscode-extension/src/webview.ts` | `d64b457164a84c3e646f2a426a597e08e2f902dcccb3703845881c792dbef2b6` |

## 2026-11-26 — Corrected snapshot after M-1/L-2/L-3

This is the current post-correction manifest. The preceding 2026-11-25 manifest/results are preserved as history and do not identify current modified files. Baseline HEAD is still dd407a92ef8933aa86d722a5f4b62c5f9f2a2c19; the frozen contract is unchanged. The 2026-11-26 C07_EVIDENCE.md addendum records the original L-3 failure, subsequent owner GO and actual passing checks. No final review or approval is inferred.

Executed checks: Python 156 passed (one existing warning); TypeScript 134 passed; typecheck and git diff --check exit 0. L-3 header-send failure now closes the prepared transport, cleanup occurs once, and repeated cancellation remains cancellation. M-1 and L-2 regression checks pass. GUI/GPU observation and contract commit/re-review/acceptance remain outstanding; MS-01 closure BLOCKED.

This new manifest excludes this snapshot file itself; historical manifests remain unchanged. Only the same scoped non-secret C07 inputs are inventoried.

| File | SHA256 |
|---|---|
| `backend/app/llm/base.py` | `df1d1bb3ed7e2f782274106f7e1c56e978c5f29297796f500fe0e17ba3f58583` |
| `backend/app/llm/ollama.py` | `a567bb2941dce57dc0433000ecd1a2fb7781c0e6c7e9af3ccbc4cb275d4a55cd` |
| `backend/app/main.py` | `4ea4b59a1c14c3c3251c2cbfc1d0b87aa99751dd30acc09fafeca6e4e7c5adf2` |
| `backend/app/streaming.py` | `181531bec5442812fbc3aea6b88ba5737be8f2a39dba86e988e4c8bfda79ad71` |
| `backend/tests/test_streaming.py` | `cf5b9b8a878b2107329f6ab53530d8640fe0f2614e1e2b77169cd230b1148c34` |
| `docs/ARCHITECTURE.md` | `f3396e7cb9a2c1eab10478d5e021553ee92d4259176f625dfc9818adbe88e2a7` |
| `docs/LIMITATIONS.md` | `3ad5684defe733b770893913ee248a37975f144edddaf3abf4709b620f348655` |
| `docs/tasks/C07_EVIDENCE.md` | `5139b995b8186cec7c05fd3214b7ac16d5c61e19037d311601bafad5babeed4d` |
| `docs/tasks/C07_TASK_CONTRACT.md` | `81e81e3afba972aed0e0b0257b53f006ef0a871ccf217e88cb7a3b9331ab329e` |
| `vscode-extension/src/extension.ts` | `96a8ca8838e2d869d533a8c76ad0cfc23941be76816ee7c2d90532078565a293` |
| `vscode-extension/src/stream.ts` | `2c84375563c5434af48bde7917e61fde3a6c5b48ce93422d32eca5a4ff9afad5` |
| `vscode-extension/src/test/sidebar-wiring.test.ts` | `7c17598c83943f02d7b576b1b5e18141d61c1f7032fa8dd7028c221fbd6b0d87` |
| `vscode-extension/src/test/stream.test.ts` | `6d0264a556ffb3be85b32ea001347e38e33f37e812d6f9aaf0206a74ca3d2743` |
| `vscode-extension/src/test/webview-model.test.ts` | `ac6562e084387127dfa69420be35e8ec65686f55ca16209f876d82f48164bc15` |
| `vscode-extension/src/webview.ts` | `a47dd797b4f982def5f15e06ab454535cb2a72791a8f47afa8691ebb051412ae` |

## 2026-11-26 — Status correction and manual-verification handoff

Current snapshot supersedes applicability of earlier manifests without changing their historical evidence. Baseline HEAD dd407a92ef8933aa86d722a5f4b62c5f9f2a2c19; frozen contract unchanged. Only webview rejection-status guard, three focused protocol tests and append-only evidence/snapshot changed in this task.

Checks: Python 156 passed (one existing warning), TypeScript 137 passed, typecheck and git diff --check passed. Isolated Ollama initialization failed (HTTP 500/Metal context); actual inference termination remains UNVERIFIED. All real GUI scenarios await owner observations. No C07 acceptance/MS-01 closure, staging or commit. Self excluded from manifest.

| File | SHA256 |
|---|---|
| `backend/app/llm/base.py` | `df1d1bb3ed7e2f782274106f7e1c56e978c5f29297796f500fe0e17ba3f58583` |
| `backend/app/llm/ollama.py` | `a567bb2941dce57dc0433000ecd1a2fb7781c0e6c7e9af3ccbc4cb275d4a55cd` |
| `backend/app/main.py` | `4ea4b59a1c14c3c3251c2cbfc1d0b87aa99751dd30acc09fafeca6e4e7c5adf2` |
| `backend/app/streaming.py` | `181531bec5442812fbc3aea6b88ba5737be8f2a39dba86e988e4c8bfda79ad71` |
| `backend/tests/test_streaming.py` | `cf5b9b8a878b2107329f6ab53530d8640fe0f2614e1e2b77169cd230b1148c34` |
| `docs/ARCHITECTURE.md` | `f3396e7cb9a2c1eab10478d5e021553ee92d4259176f625dfc9818adbe88e2a7` |
| `docs/LIMITATIONS.md` | `3ad5684defe733b770893913ee248a37975f144edddaf3abf4709b620f348655` |
| `docs/tasks/C07_EVIDENCE.md` | `f365d2f741ea696aa4a39f037162ce13b428b4349ea3e91f279ccdff44497970` |
| `docs/tasks/C07_TASK_CONTRACT.md` | `81e81e3afba972aed0e0b0257b53f006ef0a871ccf217e88cb7a3b9331ab329e` |
| `vscode-extension/src/extension.ts` | `96a8ca8838e2d869d533a8c76ad0cfc23941be76816ee7c2d90532078565a293` |
| `vscode-extension/src/stream.ts` | `2c84375563c5434af48bde7917e61fde3a6c5b48ce93422d32eca5a4ff9afad5` |
| `vscode-extension/src/test/sidebar-wiring.test.ts` | `7c17598c83943f02d7b576b1b5e18141d61c1f7032fa8dd7028c221fbd6b0d87` |
| `vscode-extension/src/test/stream.test.ts` | `6d0264a556ffb3be85b32ea001347e38e33f37e812d6f9aaf0206a74ca3d2743` |
| `vscode-extension/src/test/webview-model.test.ts` | `46c56fc2e7d2e3e38b5ec983d34394e5a7896590bcd423f1b830ec1b62e9e06e` |
| `vscode-extension/src/webview.ts` | `eee25541613d4577eb3fd407995b507262dda3d73567675e1a82d2f3acbf1514` |

## B3 — Owner-reported GUI evidence documentation snapshot

Owner authority: “RISE C07 / MS-01 — B3 Evidence Documentation” in the ChatGPT conversation; documentation only. HEAD remains `dd407a92ef8933aa86d722a5f4b62c5f9f2a2c19`, with pre-existing dirty/untracked C07 work. This append identifies the updated evidence record and includes the existing GUI-08 verification record under policy §4 snapshot provenance. Prior manifests, source/test identities and historical results are preserved; this is not a new application test run or authenticated runtime identity.

The pre-B3 evidence hash was `80311fd0157725467999efe24a5ca52dc0b1d11728215025def7e9110f301f40`, which did not match the latest historical manifest's `f365d2f741ea696aa4a39f037162ce13b428b4349ea3e91f279ccdff44497970`. Cause/intervening provenance: UNVERIFIED. All 14 other entries of that manifest matched current bytes at inspection; their recorded identities remain applicable to that static comparison, not to the owner's unidentified GUI runtime.

| File | SHA256 |
|---|---|
| `docs/tasks/C07_EVIDENCE.md` | `45a8de46382a8708db1c3bd30e6c1c67f7d08225897ac73e33cb5b347bc6cca2` |
| `docs/tasks/C07_GUI08_LENGTH_VERIFICATION.md` | `0c2154379b9e04017a24174dd87a4d5f8f0a7aa051f6c5d11b5033443addfba4` |

This snapshot excludes itself to avoid self-reference; its final raw-file hash is reported separately in the B3 handoff. The GUI-08 record was not edited or rerun. Only C07_EVIDENCE.md and this snapshot are appended. Documentation-only verification: SHA256 comparison, preserved byte prefixes, actual appended-diff/scope inspection and git diff --check; no application tests, GUI operations, service/configuration changes or Git staging/commit/push.

Owner observations are OWNER_REPORTED, with screenshots not independently inspected and missing paths/hashes, timestamps, loaded build identity, request correlations and numerical GUI timing explicitly UNVERIFIED. No separate latest Claude reconciliation report or defined B4 criterion was available in the inspected records; no verdict or B4 disposition is inferred. B1 inference/GPU termination, B2 real Ollama interruption, actual C07 GUI-08 cutoff and missing GUI timings remain UNVERIFIED. Frozen contract and review/owner gates remain unchanged; the prohibited contract commit remains outstanding. Next gate: independent Claude read-only review, followed by owner approval. No C07/MS-01 closure or subsequent work is authorized by this snapshot.

## 2026-11-26 — Durable B1/B2 preservation and reviewed evidence addendum

Owner authority: “B1/B2 Evidence Preservation” and “Durable B1/B2 Evidence Preservation” instructions in the ChatGPT conversation. The owner confirms independent Claude PASS for B1/B2, and independent Claude PASS followed by OWNER-APPROVED B3. These verdicts/approval are OWNER_REPORTED; no separate reviewer signature, timestamp or review artifact is invented. No full C07 owner acceptance is inferred. HEAD remains `dd407a92ef8933aa86d722a5f4b62c5f9f2a2c19`, with pre-existing dirty/untracked C07 work. Frozen contract and prior source/test identities are unchanged; previous manifests remain historical.

Approved durable archive: `<PRIVATE_B1_B2_ARCHIVE>/`. Original `<PRIVATE_B1_B2_SOURCE_BUNDLE>/` remains untouched. All 49 original regular files and ten symlink strings match; the original 44-entry manifest and four separately recorded metadata hashes verify. Archive directories are 0700, regular files 0600, UID 501; no ACL entries found. The archive includes the incomplete first B2 attempt and completed retry. `_preservation/` contains supplemental records, separate from the unchanged original evidence.

The preceding B3 evidence hash was `45a8de46382a8708db1c3bd30e6c1c67f7d08225897ac73e33cb5b347bc6cca2`; its snapshot raw-file hash before this append was `3529809f94da00383594c9183d579b718897a4165657a197a412c74389f03020`. This addendum identifies new evidence bytes without rewriting those historical identities. Archive-relative labels below resolve only against the approved archive above.

| Input / record | SHA256 |
|---|---|
| `docs/tasks/C07_EVIDENCE.md` | `5d5f2846986728fae911fa6a328d6d2e5fde6a7c0635233d7830550a12540945` |
| `docs/tasks/C07_TASK_CONTRACT.md` | `81e81e3afba972aed0e0b0257b53f006ef0a871ccf217e88cb7a3b9331ab329e` |
| `docs/tasks/C07_GUI08_LENGTH_VERIFICATION.md` | `0c2154379b9e04017a24174dd87a4d5f8f0a7aa051f6c5d11b5033443addfba4` |
| `archive/artifact-hashes.json` | `5ccdeac7c65389d4d4cd386df7b8acd0fc2d9df325b3085d8d1431f28bb692bc` |
| `archive/REPORT.txt` | `70219153d8c9038af8f424ed91b254ba54ef9f058fc2f851bec3296e5b9c6c18` |
| `archive/results.json` | `55fcc3c723307a267cf56c6138fc6508afd1a4c6a88dd516023bb9d39c06c7d5` |
| `archive/_preservation/source-inventory.json` | `0d2529d51ece797b6fe70a496cb4e20a8feb5bd751ebef1f347195d7f4be0aca` |
| `archive/_preservation/metadata-sha256.json` | `82c412b95975e8e6a384624013a4e86b77edf7925a303cf1141f1ddbb65da353` |
| `archive/_preservation/preservation.json` | `4bcf77f92de07a31649c2a89a4c5c1d4ab0fd40608847955557f9f22424475e3` |

B1's reviewed isolated real-model sample on Ollama 0.40.4 showed task 5 cancellation and release, with single-sample observed upper bounds approximately ≤102 ms to task cancellation and ≤207 ms to slot release (log-receipt observations, not exact physical GPU-end timing). B2's reviewed real isolated interruption and recovery used the compiled C07 client and lifecycle helper; it did not directly observe complete VS Code GUI behavior. The runner reported GPU offload; effective CPU-only execution is not claimed. Detailed attribution, correlation and timing limits are appended in C07_EVIDENCE.md and preserved in the archive's original results/report.

Ten absolute symlinks depend on five external blobs under `<PRIVATE_MODEL_STORE>/blobs/`; those blobs are not independently archived, dereferenced or hash-verified by preservation. Future reproduction also depends on the recorded application/build/dependencies/runtime and original temporary paths; scripts are preserved unchanged, not rerun. Exact physical GPU kernel-end timing, shared-Ollama inference termination, C07 GUI-08 cutoff, B2 complete GUI behavior and missing GUI timing remain UNVERIFIED. No prior GUI evidence classification is silently expanded by B3 approval.

Repository scope is append-only C07_EVIDENCE.md and C07_SNAPSHOT.md; preservation adds records only in the approved private archive. Current snapshot excludes itself from its table to avoid self-reference; its final raw-file SHA256 and documentation/preservation checks are reported separately in the final handoff. No application code, tests, inference, GUI, services, permanent configuration, installed extension, Git staging/commit/push or model storage was changed/run. Contract commit, independent read-only Claude review of these preservation/documentation changes and subsequent owner decision remain gates. B4/next-card work remains unauthorized. C07/MS-01 remain OPEN.

## 2026-11-27 — P1/D1 publication-copy snapshot

Owner authority: “RISE C07 / MS-01 — P1 and D1 Minimal Corrections” in the ChatGPT conversation. Scope is only the four documentation files below. This dated record identifies publication derivatives separately from original private documents; it does not alter original test findings, runtime evidence, archived manifests, the frozen contract or source/test identities. The earlier B1/B2 archive and its incomplete first B2 attempt remain unchanged. Private original set `C07-P1D1-2026-11-27` contains byte-exact copies of all four pre-correction documents, its original-hash manifest and the private source-locator context.

| Private-original document | SHA256 before P1/D1 correction |
|---|---|
| `docs/LIMITATIONS.md` (private-original revision) | `3ad5684defe733b770893913ee248a37975f144edddaf3abf4709b620f348655` |
| `docs/tasks/C07_EVIDENCE.md` (private-original revision) | `5d5f2846986728fae911fa6a328d6d2e5fde6a7c0635233d7830550a12540945` |
| `docs/tasks/C07_GUI08_LENGTH_VERIFICATION.md` (private-original revision) | `0c2154379b9e04017a24174dd87a4d5f8f0a7aa051f6c5d11b5033443addfba4` |
| `docs/tasks/C07_SNAPSHOT.md` (private-original revision) | `14d5313efc3461b1102fc71a4eff38b609b10354eab4dc07e2b16216f66c6d8f` |

The table below hashes **current publication copies**, not the private originals. Historical document digests above must not be compared as if they described these redacted/current-status derivatives.

| Current publication copy / unchanged contract | SHA256 |
|---|---|
| `docs/LIMITATIONS.md` | `49529daddace16a6c23a80fe5dbd54fc0bdd2fb01c44f820989493498c37811e` |
| `docs/tasks/C07_EVIDENCE.md` | `a3d4671a85954eb0dab7d8dc593120edbabd2747080171b3c4fe6f3a4b8652dd` |
| `docs/tasks/C07_GUI08_LENGTH_VERIFICATION.md` | `1a1e2ec9f896b3ae77b3b7298e56decdc3fc70a3c370de08919d3e2947cd4fe7` |
| `docs/tasks/C07_TASK_CONTRACT.md` | `81e81e3afba972aed0e0b0257b53f006ef0a871ccf217e88cb7a3b9331ab329e` |

Current C07_SNAPSHOT.md is excluded from its own table to avoid self-reference; its final raw-file SHA256 is recorded in the correction handoff and private verification record. The same private record maps all four private-original hashes to all four publication-copy hashes. Private-original file bytes and the existing B1/B2 archive are independently rechecked during correction verification; new hashes do not retroactively relabel the original records.

B4-1 is committed as `4db39829b7b680634928cee1806df1fe2656db60`; B4-2 remains uncommitted. B1/B2 have owner-confirmed independent PASS within their isolated server-task and compiled-client/lifecycle-helper boundaries. B3 and durable B1/B2 evidence preservation are independently reviewed PASS and OWNER-APPROVED. These review/approval attributions remain OWNER_REPORTED. Exact physical GPU kernel-end timing, shared-instance inference termination, full B2 GUI behavior, real C07 GUI-08 cutoff and missing numerical GUI timings remain UNVERIFIED. The historical timing samples and limitations are preserved; no new application tests or runtime observations are claimed.

P1 redacts only personal/private location components; D1 reconciles current summaries. This task makes no application, test, architecture, policy, contract, Git index/history or service change. Next gate: independent Claude read-only review of the P1/D1 derivatives and private-original traceability, then explicit owner approval before B4-2 commit. C07/MS-01 remain OPEN, not finally accepted; no next card is authorized.
