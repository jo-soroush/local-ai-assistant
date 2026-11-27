# C07 GUI-08 — Controlled length-cutoff verification

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](../VERIFICATION.md#11-c07ms-01-closure-2026-11-27). The dated record below remains verbatim historical evidence, including then-current OPEN/uncommitted statements, results and UNVERIFIED limits.

Publication-safe derivative — 2026-11-27. The byte-exact original is preserved in private original set `C07-P1D1-2026-11-27`. Only private path components are redacted below; angle-bracket labels are placeholders, not actual paths or URLs. The historical command list is therefore not a verbatim runnable reproduction; original commands remain in the private original. Harness/results/baseline hashes still identify the original private artifacts, not sanitized substitutes. Measurements and test classifications are unchanged. The following is the 2026-11-26 verification record; **actual C07 GUI-08 cutoff remains UNVERIFIED**. No test or GUI action was repeated for this correction.

2026-11-26. Owner GO: verification only, as specified in the current request. No application-code changes, permanent configuration changes, shared-service restart/reconfiguration, GUI automation, staging, commits or pushes. Frozen C07 contract unchanged. This is execution evidence and an owner-manual handoff, not independent review, acceptance or C07/MS-01 completion.

## Scope and inspected settings

Read the six cards, engineering policy, Codex role, current MS-00 verification status, frozen C07 contract, C07 evidence/snapshot, actual provider/configuration/FastAPI/SSE/extension source and relevant tests. MS-00 history was not edited. Existing dirty/untracked work was preserved.

- `backend/app/config.py`: default Ollama URL `http://127.0.0.1:11434`, model `qwen2.5-coder:7b`, context 8192, response allowance 2048. Process environment can override these. Minimum allowed response allowance is **16**; at most half the configured context.
- `backend/app/llm/ollama.py`: sends `options.num_ctx` and `options.num_predict`; streaming uses the configured response allowance. Overflow rejection and exact prompt-count preflight still run. Provider terminal `done_reason` must be `stop` or `length`; its value is yielded as `StreamPart.finish_reason`.
- `backend/app/streaming.py`: emits that value in the terminal SSE `done.finish_reason`. No synthetic cutoff notice or invented reason is inserted in the streaming text.
- `vscode-extension/src/extension.ts` passes the done reason to `streamEnd.finishReason`. `webview.ts` appends **`[Response cut off at token limit]`** when it is `length`. Status is still **Completed**; Send is enabled and Stop is hidden. A distinct “Cut off” status or popup is not expected.
- Live shared `/v1/model-info` identified `Ollama / qwen2.5-coder:7b`; Ollama `/api/version` reported **0.40.4**. `/api/show` reported `qwen2.context_length: 32768`, with no `parameters` field value. Shared backend process-specific response/context overrides are **UNVERIFIED**: those are not exposed by model-info, and no process environment or secret files were inspected.

## Isolated test method and actual observations

Only the backend/configuration/profile are isolated; inference uses the existing shared Ollama through ordinary sequential, bounded local requests. This is not a separate inference server or a controlled cold-start benchmark. Shared backend PID **11487** on `127.0.0.1:8765` and Ollama PID **66650** on `127.0.0.1:11434` were not stopped or reconfigured. The previous separate-runner Metal initialization failure was not retried or treated as success.

Temporary harness `<PRIVATE_GUI08_ARTIFACTS>/verify.py` binds **127.0.0.1:8767**, failing if occupied. It imports the existing FastAPI application and uses process-local settings: Ollama URL/model above, `RISE_MAX_RESPONSE_TOKENS=16`, `RISE_OLLAMA_NUM_CTX=1024`, timeout 120 seconds. No request schema/contract was changed. An in-memory HTTPX transport wrapper observes and forwards real provider bytes unchanged; only stream flag, token/context limits, HTTP status, terminal reason and token count are printed. Preflight responses are excluded from terminal evidence. It does not replace the model/provider, mock output, log prompt/reply content or change application files.

Each HTTP run uses a real TCP request to FastAPI; the wrapper captures the provider terminal for that same generation. Requests are sequential, so each provider terminal is paired with exactly one SSE request. Every stream had nonempty text before one terminal `done`, one consistent request ID, no `error`, and the same provider/SSE reason.

Cutoff prompt: `List integers 1 to 1000, one per line, with no explanation.`

Control prompt: `Reply with exactly OK and nothing else.`

| Run / request ID | Actual provider reason / eval_count | Actual SSE reason / token events | First token / total seconds |
|---|---|---|---|
| 1 / `c637411c-3134-4a4a-adf2-e9b2673e5e27` | length / 16 | length / 16 | 3.268674 / 4.052004 |
| 2 / `bc8bd307-0802-47e8-ae45-28dd4d82e3b8` | length / 16 | length / 16 | 0.140687 / 1.737665 |
| 3 / `cabcf3d9-1b6d-4856-9b14-0a9c57dfd73b` | length / 16 | length / 16 | 0.182635 / 1.128648 |
| 4 (control) / `a5d77fce-907a-4fb6-bd3d-60d4f8d1c3ac` | stop / 2 | stop / 1 | 0.282391 / 0.344185 |

A fifth real generation used the actual TypeScript `postChatStream`, freshly compiled into a temporary directory: request `af3d436d-b9f3-4431-91d6-d1a8c31c77e1`, provider `done_reason=length`, `eval_count=16`; client received `finish_reason=length`, 16 token events, one done. This verifies the transport/parser, not the VS Code host/webview.

**VERIFIED by execution:** controlled cutoff reproduced 3/3 HTTP runs and 1/1 compiled-client run; provider → adapter → FastAPI SSE → compiled client propagation in these samples. Normal stop also propagated in the control. Reliability outside this model/configuration/sample is **UNVERIFIED**. GUI notification, visible timing, actual GUI controls and GUI recovery remain **UNVERIFIED**. Actual inference cancellation was not tested here and remains **UNVERIFIED**.

Shared backend `/health` returned `{"status":"ok"}` before and after. The harness shut down its own backend in `finally` and exited 0; the 8767 listener was absent afterward. Shared listeners retained their original PIDs. These observations do not claim zero transient resource contention from local inference.

## Executed commands and checks

Repository root unless stated otherwise:

```sh
./vscode-extension/node_modules/.bin/tsc -p vscode-extension --outDir <PRIVATE_GUI08_ARTIFACTS>/build
PYTHONDONTWRITEBYTECODE=1 backend/.venv/bin/python -B <PRIVATE_GUI08_ARTIFACTS>/verify.py > <PRIVATE_GUI08_ARTIFACTS>/results.txt 2>&1
node --test <PRIVATE_GUI08_ARTIFACTS>/build/test/stream.test.js
```

All exit 0. Compilation succeeded; live assertions succeeded; extension transport tests **9 passed**, 0 failed/skipped/cancelled. No GUI/protocol-message simulation was used as GUI acceptance evidence.

From `backend`:

```sh
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -B -m pytest -q -p no:cacheprovider tests/test_streaming.py tests/test_config.py tests/test_ollama_provider.py
```

Exit 0: **77 passed**, one existing Starlette/httpx deprecation warning, 1.46 seconds. Shell startup printed `pyenv: cannot rehash: <PRIVATE_PYENV_SHIMS> isn't writable`; existing venv tests still completed successfully. No dependency changes. Full regression suites were not rerun for this verification-only task: **UNVERIFIED for this run**, historical results unchanged.

Read-only HTTPX inspection of shared model-info, Ollama version/show and health succeeded, with proxies disabled. Listener inventory used `lsof -nP -iTCP:11434 -iTCP:8765 -iTCP:8767 -sTCP:LISTEN`; final exit 1 accompanied the two shared listeners and no test listener (not a test failure).

## Owner's next manual action — real Extension Development Host

These steps are provided, **not executed**. They need no shared-service stop or reconfiguration. Use only the synthetic prompts above, with editor context unchecked and no attachment. If 8767 is occupied or another prerequisite fails, stop and report it; do not kill an existing service.

1. In a terminal at the repository root, start the same observed test backend:

   ```sh
   PYTHONDONTWRITEBYTECODE=1 backend/.venv/bin/python -B <PRIVATE_GUI08_ARTIFACTS>/verify.py --serve
   ```

   Wait for `READY http://127.0.0.1:8767; 16-token limit`. Leave this terminal running. It will print `PROVIDER_TERMINAL` for each completed streaming generation, including the actual `done_reason` and `eval_count`. No automated test prompts run in `--serve` mode.

2. In a second terminal at the repository root, compile the current extension and launch it with a temporary, separate VS Code profile/workspace. The settings write below affects only the newly created temporary profile:

   ```sh
   npm run compile --prefix vscode-extension
   GUI08_DIR=$(mktemp -d <PRIVATE_GUI08_HOST_TEMPLATE>)
   mkdir -p "$GUI08_DIR/profile/User" "$GUI08_DIR/extensions" "$GUI08_DIR/workspace"
   cat > "$GUI08_DIR/profile/User/settings.json" <<'JSON'
   {
     "riseAssistant.backendUrl": "http://127.0.0.1:8767",
     "riseAssistant.requestTimeoutMs": 130000
   }
   JSON
   /opt/homebrew/bin/code --new-window \
     --user-data-dir "$GUI08_DIR/profile" \
     --extensions-dir "$GUI08_DIR/extensions" \
     --extensionDevelopmentPath="$PWD/vscode-extension" \
     "$GUI08_DIR/workspace"
   ```

   Run the launch only after compilation succeeds. This opens an actual Extension Development Host using the current development extension; it does not alter the normal VS Code profile or repository settings. VS Code launch/profile behavior has not been exercised by Codex in this task.

3. Open **RISE Assistant** (or run **RISE Assistant: Ask**). Uncheck editor context; keep attachments empty. Send the cutoff prompt exactly. Do not click Stop. Confirm partial text remains, then **`[Response cut off at token limit]`** appears, status is **Completed**, Send is usable and Stop is hidden. In the backend terminal, confirm the corresponding `PROVIDER_TERMINAL` reports **`done_reason: "length"`, `eval_count: 16`**. With no concurrent test requests, the next terminal line corresponds to this send.

4. Send the control prompt. Confirm its provider terminal is **`stop`**, the answer finishes without the cutoff marker, and controls remain usable. If it unexpectedly hits `length`, record that actual result; do not call it a normal-stop check. Record observer/date, exact input, provider metadata, visible marker/status/controls, and PASS/FAIL for each case. A screenshot may supplement the owner's written observation.

5. Close only the temporary Development Host. Press Ctrl+C in the test-backend terminal. Normal shared backend/Ollama and normal VS Code settings remain untouched. Keep the temporary artifacts until evidence has been reviewed; no destructive cleanup is required.

The `/private/tmp` harness/build/output are temporary, not durable recovery or a permanent feature. If they are missing, do not substitute an unobserved backend for a verified provider-reason claim; recreate/review the harness before repeating. No GUI action has been performed by Codex.

## Snapshot and review limits

HEAD: `dd407a92ef8933aa86d722a5f4b62c5f9f2a2c19`, with pre-existing dirty C07 work. Before/after SHA256 comparison of **28** relevant backend Python/extension TypeScript source/test files and frozen contract found **zero changes**. Only this new verification record was added inside the repository; generated test build/harness/results are outside it. Existing C07 evidence/snapshot and MS-00 record were not rewritten. Current webview hash below identifies the actual tested source rather than assuming a historical manifest identifies it.

| Input/artifact | SHA256 |
|---|---|
| `backend/app/config.py` | `91841aca0614d039b6b15aae21619752b942d6a38e8a27125d9f6e8bf3dc66b3` |
| `backend/app/llm/ollama.py` | `a567bb2941dce57dc0433000ecd1a2fb7781c0e6c7e9af3ccbc4cb275d4a55cd` |
| `backend/app/main.py` | `4ea4b59a1c14c3c3251c2cbfc1d0b87aa99751dd30acc09fafeca6e4e7c5adf2` |
| `backend/app/streaming.py` | `181531bec5442812fbc3aea6b88ba5737be8f2a39dba86e988e4c8bfda79ad71` |
| `vscode-extension/src/stream.ts` | `2c84375563c5434af48bde7917e61fde3a6c5b48ce93422d32eca5a4ff9afad5` |
| `vscode-extension/src/extension.ts` | `96a8ca8838e2d869d533a8c76ad0cfc23941be76816ee7c2d90532078565a293` |
| `vscode-extension/src/webview.ts` | `eee25541613d4577eb3fd407995b507262dda3d73567675e1a82d2f3acbf1514` |
| `docs/tasks/C07_TASK_CONTRACT.md` | `81e81e3afba972aed0e0b0257b53f006ef0a871ccf217e88cb7a3b9331ab329e` |
| `<PRIVATE_GUI08_ARTIFACTS>/verify.py` | `2f37c87a425a27f26201a24aa0a8cc2c61e1c82572cafaf579800a545109be9b` |
| `<PRIVATE_GUI08_ARTIFACTS>/results.txt` | `c225e3a7a4c29b308c89e2236d0a04c09cbeb3cfa87856acd403d711923b43ab` |
| `<PRIVATE_GUI08_ARTIFACTS>/baseline.json` | `9c2bf6f4f2a6f9fa2b90c770595d186923a448387c104ffa2706dfe8b514892d` |

Independent Claude review and owner GUI observation/acceptance remain outstanding. No fixes or further card work authorized or started. **GUI-08 remains UNVERIFIED pending the owner procedure; C07/MS-01 are not declared complete.**
