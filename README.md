# RISE Local AI Coding Assistant

**Status (2026-12-11): working local prototype; proposed team development baseline pending acceptance.**

The current documented prototype has three parts: a **VS Code extension**, a **FastAPI backend**, and a local **Ollama model**, reached through a provider adapter. Its intended local configuration uses loopback HTTP only, with no cloud inference or external fallback. This is not a general network-isolation certification.

> **Prototype only — not production ready.** The current application is single-user and unauthenticated, without TLS. Keep both services on loopback; the current launch convention is not an enforced network boundary. Do not expose the prototype to a LAN or remote users, or use confidential data without the applicable permission. See [known limitations](docs/LIMITATIONS.md). The final RISE model, endpoint and target hardware/profile have not been accepted.

## Team development baseline

The proposed development baseline consists of:

| Document | Purpose |
|---|---|
| [Master Plan v4](docs/development-plan/RISE_MASTER_PLAN_v4.md) | Product scope, architecture, dependencies, security gates and roadmap (RISE-MASTER-00). |
| [Development Cards v3](docs/development-plan/RISE_DEVELOPMENT_CARDS_v3.md) | Technical work and acceptance criteria (RISE-DEVELOPMENT-CARDS-01). |
| [Team API v3](docs/contracts/RISE_TEAM_API_V1_v3.md) | Shared interface and identity/tool contracts (RISE-TEAM-API-V1). |
| [Engineering Harness](harness/README.md) | Development, review, evidence and integration controls. |

The 37 executable-card decomposition (35 first-release cards and two separately gated later cards, T29 Auto Mode and T30 Web Search) was accepted by the team as reported on 2026-12-10; seven parent IDs are aggregate-only. Exact-revision acceptance and an authorized baseline commit are still pending. All cards remain PLANNED; this README does not authorize implementation.

The first release plans host-owned sessions/history and a bounded read-only Agent Engine, protected model-driven tools, and single-existing-file edit proposals with native Diff and explicit Apply/Reject/Undo. The backend plans individual authentication, project/tool policy, readiness, admission limits, safe diagnostics and provider-neutral model integration. GitLab CI, actual RISE/GX10 compatibility, multi-user isolation and release verification are also planned. None of these planned capabilities is claimed as implemented merely because its design exists. See the Master Plan and Cards for the exact scope and prerequisites.

## What it does
- **Ask** a coding question in the **RISE Assistant** chat view and watch the local model’s reply stream into the view.
- **Stop** an active request and keep the partial reply labelled **Stopped**.
- **Editor context:** optionally send your current selection (or the whole open file) with the question. The chat shows what will be sent before you send it.
- **Attach a workspace file:** optionally pick one file from the open folder to send with the question.
- **Model and Provider display:** the top of the chat shows which model the backend is configured to use.

It cannot edit files or run commands. There is no autonomous Agent Engine, model-driven tool calling, authentication, remote/multi-user mode or native Diff/Apply workflow. The model never chooses what to read; you do. The temporary visible chat log is not sent as multi-turn history or persisted.

```
VS Code extension ──(loopback HTTP)──▶ Backend (FastAPI) ──▶ LLM adapter ──▶ Ollama (local)
```
Model-specific formats stay in the adapter. More detail: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

---

## 1. Prerequisites

Sections 1–10 describe the documented macOS setup. Windows onboarding is provisional and based on contributor-reported results; it is not a validated installation guide. Check the commands and version requirements against your checked-out revision.

| You need | Version | Notes |
|---|---|---|
| macOS | — | Documented prototype setup. Windows has partial contributor-reported evidence; Linux remains unverified. |
| [VS Code](https://code.visualstudio.com) | 1.141.0 or newer (below 2.0) | Required by the extension (`engines.vscode`). |
| `code` command in your terminal | — | In VS Code: Command Palette → **Shell Command: Install 'code' command in PATH**. |
| Python | 3.13 | Documented macOS environment: 3.13.12. Philip reported Windows tests with Python 3.14; supported versions remain to be verified. |
| Node.js and npm | Node 24 tested | Used to build and test the extension. Philip reported Node 26 on Windows; the minimum supported version has not been established. |
| [Ollama](https://ollama.com) | recent | Runs the model. |
| Free disk space | several GB | For the model download. |

Setup may require network access for repository checkout, dependencies, packaging tools and model download. Use approved sources in authorized environments. Runtime inference is local, with no external AI fallback; this is not an offline certification of VS Code, dependencies or the operating system. Never automatically download models or switch to external inference if the configured model is unavailable.

Check what you have:
```bash
code --version
python3.13 --version
node --version && npm --version
git --version
```

## 2. Get the code
Use the approved repository URL and source revision supplied by the team. GitLab migration is planned, not assumed complete. Replace the placeholder:
```bash
git clone <REPOSITORY_URL> rise-local-ai-assistant
cd rise-local-ai-assistant
```
All commands below start from this folder (the **repository root**), unless stated otherwise.

## 3. Install Ollama and the model
1. If approved and not already installed, install Ollama from [ollama.com](https://ollama.com), or with Homebrew: `brew install ollama`. This is the documented local development provider, not a selected RISE deployment model.
2. Start it. The Ollama app starts the server for you when opened. If you installed only the command line tool, run this in its own terminal window and leave it open:
   ```bash
   ollama serve
   ```
   Keep Ollama on loopback; do not configure a LAN bind. If the address is already in use, check the existing server in step 4.
3. Download the model (several GB, once only):
   ```bash
   ollama pull qwen2.5-coder:7b
   ```
4. Check that Ollama is running and the model is installed:
   ```bash
   ollama list
   curl http://127.0.0.1:11434/api/tags
   ```
   `qwen2.5-coder:7b` must appear in both outputs. If `curl` cannot connect, Ollama is not running.

The application never downloads models by itself.

## 4. Set up the backend (once)
Create a fresh virtual environment and install the dependencies:
```bash
cd backend
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
cd ..
```
`requirements-dev.txt` includes the runtime packages (`fastapi`, `uvicorn`, `httpx`) plus `pytest` for the tests. You do not need to "activate" the environment; the commands below call it directly.

## 5. Start the backend
Working directory: the `backend` folder inside the repository. Run:
```bash
cd backend
.venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8765
```
Leave this terminal open. The backend is running while you see `Uvicorn running on http://127.0.0.1:8765`. Always keep `--host 127.0.0.1`; never use `0.0.0.0`.

Check it from a **second** terminal:
```bash
curl http://127.0.0.1:8765/health
curl http://127.0.0.1:8765/v1/model-info
```
Expected:
```json
{"status":"ok"}
{"provider":"Ollama","model":"qwen2.5-coder:7b"}
```
- `/health` only says the backend itself is up. It does not check Ollama.
- `/v1/model-info` only repeats the backend's **configuration**. It does not contact Ollama, so it does not prove the model is installed or working.

## 6. Build and install the extension (once, then after updates)
From the repository root:
```bash
cd vscode-extension
npm install
npm run compile
npx --yes @vscode/vsce@3 package --no-dependencies --allow-missing-repository --no-rewrite-relative-links
code --install-extension rise-local-ai-assistant-0.0.1.vsix --force
```
The documented prototype `package.json` version is `0.0.1`, so this builds `rise-local-ai-assistant-0.0.1.vsix` and installs it in your normal VS Code. `--force` replaces an installed copy with the same version; the version alone does not identify the loaded code. If the package version changes, use the matching VSIX filename. (`vsce` is downloaded temporarily by `npx`; it is not a project dependency.)

`--no-rewrite-relative-links` allows packaging without a repository URL, but relative links in the packaged extension README may not work inside VS Code. The generated VSIX is currently a local build artifact; building it does not automatically commit it to Git.

Then, in VS Code, open the Command Palette (**Cmd+Shift+P**) and run **Developer: Reload Window**. This restarts the VS Code window so it loads the newly installed extension. If you had no VS Code window open when you installed, just open one.

Confirm the install:
```bash
code --list-extensions --show-versions | grep rise
```
You should see `local.rise-local-ai-assistant@0.0.1`.

## 7. Use the assistant
1. Make sure Ollama and the backend are running (see "Every time" below).
2. In VS Code, open a **folder** (File → Open Folder…) containing the code you want to ask about.
3. Find the **RISE Assistant** icon in the **Activity Bar**, the vertical icon strip at the far left edge of the window. Click it to open the **Chat** view. If you cannot see it, see Troubleshooting. You can also run **RISE Assistant: Ask** from the Command Palette, which only reveals the chat view.
4. Look at the top of the chat. It shows `Model:` and `Provider:` (see below).
5. Type a question and click **Send** (or press **Cmd+Enter**). The first reply can be slow while the model loads and context checks run. Text then appears incrementally; **Send** is disabled while a request is active.

**Reply outcomes.** **Completed** means the stream ended successfully, not that the answer is correct. **Stop** cancels the active request, restores Send and keeps partial text marked **Stopped**. A timeout, interrupted connection or invalid stream marks partial output **Failed**. If the model reaches its output-token limit, the reply stays **Completed** and adds `[Response cut off at token limit]`; it is an incomplete answer, not a Stop or transport failure. Stop propagates cancellation and closes the upstream transport; it does not establish exact GPU-stop timing. See the [C07 evidence](docs/tasks/C07_EVIDENCE.md) for tested boundaries.

**Using editor context.** The checkbox **Include editor context** is on by default.
- If you have text selected in an open editor, that selection is sent. If nothing is selected, the whole file is sent.
- Only existing `file:` documents inside the open folder qualify, up to 16,000 characters. Text comes from the editor buffer, including unsaved edits; untitled and virtual documents are refused. Nothing is clipped.
- Files that look secret (for example `.env`, `*.pem`, `*.key`, SSH keys) are refused.
- A line in the chat shows exactly what will be sent.
- To ask a general question with no code, **untick** the checkbox.

**Protection gap:** editor context does not yet enforce the stronger attachment-only directory/credential-file exclusions or disk-read safeguards. Inspect the buffer before including it; [extension security details](vscode-extension/README.md#editor-context) distinguish the current rules. T04 proposes protection parity before remote code sharing; it is not implemented.

**Attaching a file.** Click **Attach workspace file…**, type part of a file name, pick the file, then ask. One file per message. Click **Remove** to detach it. Details and limits: [vscode-extension/README.md](vscode-extension/README.md).

**What Model and Provider mean.** The top of the chat shows, for example, `Model: qwen2.5-coder:7b` and `Provider: Ollama`. These are the **backend's configured settings**, not a health check. They do **not** confirm that Ollama is running or that the model is installed. They are read when the chat view opens or is shown again, and after a failed question. `Backend offline` means the extension could not reach the backend at all.

### Every time you want to use the assistant
1. **Ollama is running** (open the Ollama app, or `ollama serve`).
2. **Start the backend** (section 5) and keep its terminal open.
3. **Open VS Code** and click the RISE Assistant icon.

The extension does not start Ollama or the backend for you. The extension stays installed between sessions; you do not rebuild it.

## 8. Stop, restart, update, uninstall

**Stop the backend.** Click its terminal and press **Ctrl+C**. To check nothing is left running: `lsof -iTCP:8765 -sTCP:LISTEN` (no output means it has stopped). Ollama keeps running until you quit it from its menu bar icon (or press Ctrl+C in the `ollama serve` terminal).

**Restart the backend.** Stop it as above, then run the start command from section 5 again. Do this after changing any `RISE_…` setting.

**Update the installed extension.** First obtain the newer authorized source, for example by running `git pull` from the repository root when the working tree is clean and the configured branch/remote is the intended update source. Preserve local changes before updating. Then repeat the corrected [Section 6 build and packaging procedure](#6-build-and-install-the-extension-once-then-after-updates) from the repository root and run **Developer: Reload Window**. Rebuild and reinstall even when the package version is still `0.0.1`. If backend dependencies changed, repeat section 4's dependency installation in the existing environment, then restart the backend (section 5). The installed extension is a snapshot of the packaged code.

**Uninstall the extension.**
```bash
code --uninstall-extension local.rise-local-ai-assistant
```
Then run **Developer: Reload Window**. To remove the local checkout, first preserve all uncommitted and untracked work and any required recovery evidence. Remove the folder only when it is safe to do so. Optionally remove the local model with `ollama rm qwen2.5-coder:7b` if no other user or project needs it.

## 9. Troubleshooting

**npm fails with `EPERM` while packaging.**
Its cache may not be writable. The successful workaround uses a temporary writable cache only for the packaging command, without permanent npm settings or sudo. From `vscode-extension/`, after compilation:
```bash
(
  TEMP_NPM_CACHE=$(mktemp -d /private/tmp/rise-vsix-npm.XXXXXX) || exit 1
  trap 'rm -rf -- "$TEMP_NPM_CACHE"' EXIT
  npm_config_cache="$TEMP_NPM_CACHE" npx --yes @vscode/vsce@3 package --no-dependencies --allow-missing-repository --no-rewrite-relative-links
)
```
The subshell removes only its newly created temporary cache when it exits.

**The chat shows "Backend offline".**
The backend is not running or not reachable. Start it (section 5) and check `curl http://127.0.0.1:8765/health`. Then close and reopen the chat view (or click away and back) to refresh. If you started it on a different port, set `riseAssistant.backendUrl` in VS Code settings to match.

**Error code `llm_unavailable`.**
The backend could not reach Ollama, or the connection was interrupted. Check that Ollama is running (open its app or run `ollama serve`), then check `curl http://127.0.0.1:11434/api/tags`. Try your question again; no backend restart is needed.

**Error code `llm_model_not_found`.**
The configured model was not found. Check `ollama list` against `RISE_OLLAMA_MODEL`; install the intended model using section 3, or correct the backend configuration and restart.

**Failed reply, timeout or response cut-off.**
The chat reports safe error codes and a request ID when available. `llm_timeout` is a backend/model timeout; “Backend stream inactivity timeout expired” is the extension’s timeout. A smaller client timeout can expire during model loading or context checks. For a cut-off answer, ask for a shorter response or adjust the backend response allowance within its context budget; see [backend configuration](backend/README.md#configuration). There is no automatic retry or continuation.

**The RISE Assistant icon is missing.**
1. Confirm the install: `code --list-extensions --show-versions | grep rise`. If nothing is printed, repeat section 6.
2. Run **Developer: Reload Window**.
3. The icon may be hidden: right-click the Activity Bar and tick **RISE Assistant**, or run **RISE Assistant: Ask** from the Command Palette.
4. Make sure you installed into the same VS Code that you are looking at, and that its version is at least 1.141.0 and below 2.0.0.

**"Context unavailable", or a file or attachment is rejected.**
The question is not sent, and the chat gives the reason. Common causes: the document is untitled or virtual; it is outside the open folder; it is over 16,000 characters (select a smaller part); it is a protected or secret-looking file; or no folder is open. Untick **Include editor context** to ask without code. An attached file that fails to read stays attached until you click **Remove** or attach it again. A `context_too_large` error means: select less code or ask without context.

**The Model line shows a wrong model name.**
The name comes from the backend's `RISE_OLLAMA_MODEL` setting. Stop the backend and restart it with the model you want (it must already be in `ollama list`):
```bash
cd backend
RISE_OLLAMA_MODEL="qwen2.5-coder:7b" .venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8765
```
Then reopen the chat view and check `curl http://127.0.0.1:8765/v1/model-info`.

## 10. Configuration
Defaults work without any changes.

| Setting | Default | Where |
|---|---|---|
| `riseAssistant.backendUrl` | `http://127.0.0.1:8765` (HTTP, local loopback only) | VS Code settings |
| `riseAssistant.requestTimeoutMs` | `130000` (1000–180000) | VS Code settings |

The extension timeout is an **inactivity budget** for streaming: it starts at the request and resets on complete accepted events, not partial bytes. A progressing stream has no fixed total deadline. Backend preparation and idle timeouts are separate; see [backend configuration](backend/README.md#configuration) for environment variables, model selection and token limits.

In this prototype, both component URLs must use `http` loopback addresses (127.0.0.1, localhost or ::1). Backend binding is a launch convention, not enforced by the application: always use section 5's loopback command. There is no authentication or TLS.

---

## Windows onboarding — provisional

This is the procedure Philip used on a personal Windows 11 machine (PowerShell, Python 3.14, Node 26, Ollama 0.40.21, model `qwen2.5-coder:7b`). It is contributor-reported, not independently verified, and does not establish full Windows support (D-17). Building and installing the VSIX on Windows has not been tested.

### 1. One-time machine setup

- Install Python, Node.js LTS, VS Code and Ollama. Check with `python --version`, `node --version`, `npm --version`, `code --version` and `ollama --version`.
- If PowerShell blocks `npm`/`npx` scripts, Philip’s procedure uses this user-scoped setting:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

- To run the full extension test suite, turn on **Developer Mode** (Windows 11: *Settings → System → Advanced → For developers*). Without it, Windows refuses to create the symlinks the tests use. Only enable it if your organization allows it. It is not needed to use the assistant.

### 2. Open the right folder

Open the repository root folder itself in VS Code (*File → Open Folder…*). Do not open a parent folder or a multi-root workspace: the launch configuration in `.vscode/` is only found when the repository root is the opened folder.

### 3. Model

```powershell
ollama pull qwen2.5-coder:7b
ollama list
curl.exe http://127.0.0.1:11434/api/tags
```

Use `curl.exe`, not `curl`, because `curl` is an alias for another command in PowerShell.

### 4. Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8765
```

Starting uvicorn through `python -m` also works where application-control policies (such as AppLocker) block `.venv\Scripts\uvicorn.exe`. Keep this terminal open and check from a second terminal:

```powershell
curl.exe http://127.0.0.1:8765/health
curl.exe http://127.0.0.1:8765/v1/model-info
```

**Known issue with newer Ollama versions (until T06 is completed):** With Ollama 0.40.19 and 0.40.21, the backend's context-overflow check does not recognize the reported error message, and chat fails with "This Ollama server does not reject oversized prompts…". For local testing only, Philip temporarily changed the check in `backend/app/llm/ollama.py` (around line 215) from `if response.status_code == 400 and _OVERFLOW_RE.search(response.text):` to `if response.status_code == 400:`. This records Philip's original test procedure. **Project guidance:** Do not apply or commit this workaround because it weakens the overflow-rejection check. T06 covers the complete fix for all four overflow paths.

### 5. Extension

```powershell
cd vscode-extension
npm install
npm run compile
```

### 6. Start the Extension Development Host

On Philip's machine, F5 opened the Extension Development Host and closed it immediately, with an empty Debug Console. Starting it from a terminal in the repository root works:

```powershell
code --extensionDevelopmentPath="$PWD\vscode-extension" "$PWD\dev-workspace"
```

Open the RISE Assistant view in the new window, check that the model line shows the configured model, open `sample.py` and ask a question. After changing extension code, run `npm run compile` and reload the development window (Ctrl+R). Breakpoints are not available with this method.

### 7. Tests

```powershell
cd backend
.\.venv\Scripts\python.exe -m pytest -q
cd ..\vscode-extension
npm run typecheck
npm test
```

Results reported by Philip:

| Suite | Result |
|---|---|
| Backend (pytest) | 156/156 passed |
| Extension, without Developer Mode | 88/96 passed; `workspace.test.js` failed at load (symlink EPERM), so its tests did not run |
| Extension, with Developer Mode | 137/139 passed |

The two remaining extension failures are POSIX-only test setups (renaming a file that is still open, and a FIFO). They should be skipped on Windows with a documented reason, keeping equivalent Windows security checks (T04). The Harness test suite has not been run on Windows. D-17, T04, T24 and T25 keep the platform, security and GUI verification obligations. See [verification §13](docs/VERIFICATION.md#13-team-development-baseline-reconciliation--2026-12-10) and Master Plan §§2.1 and 11.3.

---

## Developer section

For authorized development and verification only. Everyday users should use the installed extension above. The proposed team Harness has passed technical review but is not yet activated. Follow the currently effective authorization controls.

### Run with F5 (Extension Development Host)
Before the first development build, run `npm install` in `vscode-extension` as described in [section 6](#6-build-and-install-the-extension-once-then-after-updates). Then follow the [extension F5 workflow](vscode-extension/README.md#developer-notes). It opens the [sample workspace](dev-workspace/README.md); F5 runs the development copy even when a VSIX is installed.

### Tests
From the repository root:
```bash
(cd backend && .venv/bin/python -m pytest -q)
(cd vscode-extension && npm run typecheck && npm test)
python3 -B -m unittest discover -s harness/tests -v
(cd harness && shasum -a 256 -c SHA256SUMS.txt)
```
Some tests open local sockets. In a restricted sandbox that forbids this they fail with `EPERM`/`PermissionError`; run them in a normal terminal. Recorded baseline results: [docs/VERIFICATION.md](docs/VERIFICATION.md); streaming checks and their limits: [C07 evidence](docs/tasks/C07_EVIDENCE.md).

The last reported independent final Harness audit (2026-12-11) verified 14/14 content hashes and 99/99 Harness tests, exit 0. This is a technical PASS for the reviewed Harness candidate, not a fresh product regression run, CI result, team acceptance or activation. The recorded product baseline is 156 Python and 139 TypeScript tests with successful typechecking as reported; actual results must be recorded for the tested snapshot. The optional JSON Evidence Checker is diagnostic only and is not an approval mechanism. See [Harness README](harness/README.md). GitLab CI and its approved runner configuration remain T02 work; no functioning pipeline is claimed.

## Contributor inputs and evidence

| Contribution | Evidence and integration boundary |
|---|---|
| Sahar — authentication/logging prototype | Separate `prototypeRiSE` commit `2f7e179`, tested against a loopback fake-model backend in an isolated environment. Six of seven original scenarios passed; Selected Code failed twice (saved and unsaved). Token issuance/valid-token HTTP checks and extension compilation also passed. This is reuse evidence, not proof of product authentication or security. |
| Philip — Windows verification | Contributor-reported results described in Windows onboarding above. Remaining test/setup and GUI issues require qualifying platform evidence. |
| Philip — model research | Four notebooks were reviewed as stored research results; v4 is the primary research baseline, v1–v3 historical. V4 Test 1 used 40 synthetic task runs on Kaggle T4. This is not actual RISE/GX10 or product acceptance evidence and does not select a final model. |

Sahar's reference source is available in
[references/sahar-prototype/](references/sahar-prototype/).

It is preserved for reuse in T03 and T07 and is not
yet integrated into the main application.

Philip's research notebooks are available in
[references/philip-research/](references/philip-research/).
All four versions are preserved, with v4 serving as the
primary research baseline and v1–v3 retained for
historical reference.

T03 and T07 may reuse compatible authentication/logging components from Sahar's prototype only after the applicable contract, security/contribution review and card authorization. The agreed D-03 direction replaces the prototype admin HTTP interface with a local operator CLI; do not copy the admin route or key. The shared application's existing context safeguards remain authoritative; T04 addresses context protection parity. Philip's research informs T14a/T14b evaluation and finite-limit decisions; actual approved RISE evidence is still required. Separate deterministic/mock, real local-model and actual RISE-target evidence. Neither contributor's separate work is represented as already merged into this product. See [Master Plan v4](docs/development-plan/RISE_MASTER_PLAN_v4.md) §§2.1, 4 and 11 and [Verification §13](docs/VERIFICATION.md#13-team-development-baseline-reconciliation--2026-12-10).

## More
- [backend/README.md](backend/README.md): API reference and error codes.
- [vscode-extension/README.md](vscode-extension/README.md): extension features, context and file rules, developer notes.
- [harness/README.md](harness/README.md): proposed development workflow, independent review, evidence and authorization gates (pending activation).
- [dev-workspace/README.md](dev-workspace/README.md): short manual test.
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): component boundaries and request flow.
- [docs/LIMITATIONS.md](docs/LIMITATIONS.md): known limitations and risks.
- [Verification](docs/VERIFICATION.md): historical results, contributor evidence and pending acceptance checks.
- [Master Plan v4](docs/development-plan/RISE_MASTER_PLAN_v4.md), [Development Cards v3](docs/development-plan/RISE_DEVELOPMENT_CARDS_v3.md), [Team API v3](docs/contracts/RISE_TEAM_API_V1_v3.md): proposed governing baseline; exact-revision acceptance pending.
- Technical domain documents in `docs/development-plan/` (01–09): UI, workspace context, conversation memory, API communication, agent orchestration, tools/code editing, model inference, security/governance and operations/reliability. Their source alignment and installed paths are subject to final integrated review.

## Pending Manual GUI Tests — G01–G11

All eleven checks remain **UNVERIFIED** and mandatory before first-release closure (T25/T27, previously MS-11/V1), any pilot or organizational deployment. MS-01 closure does not mark them completed.

Use the [authoritative G01–G11 checklist](docs/tasks/C07_CLOSURE_AMENDMENT_PROPOSED.md#exhaustive-pending-manual-gui-subchecks-in-the-inspected-records) for each check’s exact scope, and the [execution instructions, expected behavior and evidence-recording location](docs/VERIFICATION.md#12-pending-g01g11-manual-gui-execution) to run and report them. Full setup remains in this README; no GUI tests were performed for closure.

Early GUI results are baseline evidence only. Repeat affected checks after the planned T05, T18 and T22 UI changes; T25 and T27 in the [Development Cards v3](docs/development-plan/RISE_DEVELOPMENT_CARDS_v3.md) require applicable final-build evidence before pilot/release acceptance. Planned work cannot supply a PASS.
