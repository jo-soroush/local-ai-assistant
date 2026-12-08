# RISE Local AI Coding Assistant (prototype)

This Local AI Coding Assistant began as an **independently developed, personally owned prototype**, distinct from the separate Personal AI Coding Agent project. The owner now requests planning for a RISE team of John, Sahar and Philip. That transition is documentation-only at this stage; organizational deployment, data permissions and ownership/IP decisions are not inferred. Existing names and codebase are retained.

The owner has final roadmap authority and has adopted the [Master Plan](docs/development-plan/00_MASTER_PLAN.md) as the working development roadmap. **CI is mandatory for V1 completion**; adoption does not authorize starting another milestone. RISE organizational requirements apply only if future RISE adoption is proposed.

The current prototype runs **entirely on your own Mac**. It has three parts:

- a **VS Code extension** (the chat window you use),
- a **backend** (a small FastAPI program you start in a terminal),
- **Ollama** (runs the AI model locally).

The application sends prompts and code only to the local backend and Ollama. There is no cloud inference or external fallback.

> **Prototype only.** This is a learning prototype. It is **not production ready**. Any future proposal for RISE adoption or deployment would require separate organizational approval. It has no login or TLS transport encryption, and is meant for one developer on one machine. See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). The owner has not selected a final model/server beyond the current local Ollama prototype; no RISE infrastructure is assumed.

## Team development planning — draft

The [Master Plan team revision](docs/development-plan/00_MASTER_PLAN.md#18-rise-team-delivery-revision--draft) contains the capability-to-card map, proposed backlog, dependencies and rotating assignments for John, Sahar and Philip. The owner reports that the latest independent Claude audit found the team baseline ready for owner acceptance, with FA-01–FA-17 resolved. It remains a **reviewed proposal — NOT OWNER-ACCEPTED**. All 30 team card IDs remain **PLANNED / NOT AUTHORIZED**; accepting the baseline would still require separate card authorization. Existing application behavior and C07/MS-01 closure are unchanged; G01–G11 remain outstanding below.

Proposed work extends this codebase with an Extension Host Agent Engine, conversation/session management, protected model-driven tools and edit proposals with native Diff and explicit Apply/Reject/Undo. The backend would add authentication, project/tool authorization and resource limits behind model-independent provider capability contracts. Diagnostics, GitLab CI, actual RISE/GX10 integration, multi-user verification and release gates are planned, not implemented or deployment-approved. The [team API contract](docs/contracts/RISE_TEAM_API_V1.md) and [engineering harness](harness/README.md) define the proposed interfaces and governance; the RISE model/runtime and access remain undecided.

## What it does
- **Ask** a coding question in the **RISE Assistant** chat view and watch the local model’s reply stream into the view.
- **Stop** an active request and keep the partial reply labelled **Stopped**.
- **Editor context:** optionally send your current selection (or the whole open file) with the question. The chat shows what will be sent before you send it.
- **Attach a workspace file:** optionally pick one file from the open folder to send with the question.
- **Model and Provider display:** the top of the chat shows which model the backend is configured to use.

It cannot edit files or run commands. There is no autonomous Agent Engine, model-driven tool calling, authentication, remote/multi-user mode or native Diff/Apply workflow. The model never chooses what to read; you do. The temporary visible chat log is not sent as multi-turn history or persisted.

```
VS Code extension ──(HTTP, this Mac only)──▶ Backend (FastAPI) ──▶ LLM adapter ──▶ Ollama (this Mac only)
```
Model-specific formats stay in the adapter. More detail: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

---

## 1. Prerequisites

| You need | Version | Notes |
|---|---|---|
| macOS | — | The only system this has been run on. Windows and Linux are untested. |
| [VS Code](https://code.visualstudio.com) | 1.141.0 or newer (below 2.0) | Required by the extension (`engines.vscode`). |
| `code` command in your terminal | — | In VS Code: Command Palette → **Shell Command: Install 'code' command in PATH**. |
| Python | 3.13 | Developed and tested with 3.13.12. Other versions have not been tried. |
| Node.js and npm | Node 24 tested | Used only to build the extension. The minimum version has not been checked. |
| [Ollama](https://ollama.com) | recent | Runs the model. |
| Free disk space | several GB | For the model download. |

Internet is needed only for setup (cloning, installing packages, downloading the model). Once set up, the assistant works without sending anything outside your Mac.

Check what you have:
```bash
code --version
python3.13 --version
node --version && npm --version
git --version
```

## 2. Get the code
Replace the placeholder with the repository URL your team gives you:
```bash
git clone <REPOSITORY_URL> rise-local-ai-assistant
cd rise-local-ai-assistant
```
All commands below start from this folder (the **repository root**), unless stated otherwise.

## 3. Install Ollama and the model
1. Install Ollama from [ollama.com](https://ollama.com), or with Homebrew: `brew install ollama`.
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
The current `package.json` version is `0.0.1`, so this builds `rise-local-ai-assistant-0.0.1.vsix` and installs it in your normal VS Code. `--force` replaces an installed copy with the same version; the version alone does not identify the loaded code. If the package version changes, use the matching VSIX filename. (`vsce` is downloaded temporarily by `npx`; it is not a project dependency.)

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

**Update the installed extension.** First obtain the newer owner-approved source, for example by running `git pull` from the repository root when the working tree is clean and the configured branch/remote is the intended update source. Preserve local changes before updating. Then repeat the corrected [Section 6 build and packaging procedure](#6-build-and-install-the-extension-once-then-after-updates) from the repository root and run **Developer: Reload Window**. Rebuild and reinstall even when the package version is still `0.0.1`. If backend dependencies changed, repeat section 4's dependency installation in the existing environment, then restart the backend (section 5). The installed extension is a snapshot of the packaged code.

**Uninstall the extension.**
```bash
code --uninstall-extension local.rise-local-ai-assistant
```
Then run **Developer: Reload Window**. To remove everything else, delete the cloned folder and (optionally) the model with `ollama rm qwen2.5-coder:7b`.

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
| `riseAssistant.backendUrl` | `http://127.0.0.1:8765` (http, this Mac only) | VS Code settings |
| `riseAssistant.requestTimeoutMs` | `130000` (1000–180000) | VS Code settings |

The extension timeout is an **inactivity budget** for streaming: it starts at the request and resets on complete accepted events, not partial bytes. A progressing stream has no fixed total deadline. Backend preparation and idle timeouts are separate; see [backend configuration](backend/README.md#configuration) for environment variables, model selection and token limits.

Both component URLs must use `http` loopback addresses (127.0.0.1, localhost or ::1). Backend binding is a launch convention, not enforced by the application: always use section 5's loopback command. There is no authentication or TLS.

---

## Developer section

Only needed if you are changing the code. Everyday users should use the installed extension above.

### Run with F5 (Extension Development Host)
Before the first development build, run `npm install` in `vscode-extension` as described in [section 6](#6-build-and-install-the-extension-once-then-after-updates). Then follow the [extension F5 workflow](vscode-extension/README.md#developer-notes). It opens the [sample workspace](dev-workspace/README.md); F5 runs the development copy even when a VSIX is installed.

### Tests
From the repository root:
```bash
(cd backend && .venv/bin/python -m pytest -q)
(cd vscode-extension && npm run typecheck && npm test)
```
Some tests open local sockets. In a restricted sandbox that forbids this they fail with `EPERM`/`PermissionError`; run them in a normal terminal. Recorded baseline results: [docs/VERIFICATION.md](docs/VERIFICATION.md); streaming checks and their limits: [C07 evidence](docs/tasks/C07_EVIDENCE.md).

## More
- [backend/README.md](backend/README.md): API reference and error codes.
- [vscode-extension/README.md](vscode-extension/README.md): extension features, context and file rules, developer notes.
- [harness/README.md](harness/README.md): development workflow, independent review and owner gates.
- [dev-workspace/README.md](dev-workspace/README.md): short manual test.
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): component boundaries and request flow.
- [docs/LIMITATIONS.md](docs/LIMITATIONS.md): known limitations and risks.
- [Master Plan](docs/development-plan/00_MASTER_PLAN.md): owner-adopted working roadmap and separately gated later work.

## Pending Manual GUI Tests — G01–G11

All eleven checks remain **UNVERIFIED** and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-01 closure does not mark them completed.

Use the [authoritative G01–G11 checklist](docs/tasks/C07_CLOSURE_AMENDMENT_PROPOSED.md#exhaustive-pending-manual-gui-subchecks-in-the-inspected-records) for each check’s exact scope, and the [execution instructions, expected behavior and evidence-recording location](docs/VERIFICATION.md#12-pending-g01g11-manual-gui-execution) to run and report them. Full setup remains in this README; no GUI tests were performed for closure.

Early GUI results are baseline evidence only. Repeat affected checks after the planned T05, T18 and T22 UI changes; [T25](docs/tasks/team/RISE-T25.md) and [T27](docs/tasks/team/RISE-T27.md) require applicable final-build evidence before pilot/release acceptance. Planned work cannot supply a PASS.

## Milestone status

**MS-00: COMPLETE (closed).** Independent Claude Code PASS and project-owner closure approval are recorded in [docs/VERIFICATION.md §5.10](docs/VERIFICATION.md). Its historical evidence and supplementary limitations remain unchanged.

**C07/MS-01: CLOSED — Owner-approved, 2026-11-27.** The owner reports final independent Claude PASS and confirms every mandatory MS-01 criterion is satisfied under approved C07-REV-GUI-01, including the automated regression correction. This supersedes earlier BLOCKED/pending assessments; their original evidence remains historical. G01–G11 remain UNVERIFIED and mandatory before MS-11/V1 closure, any pilot or organizational deployment. MS-00 remains closed. The project remains personally owned, the Master Plan owner-adopted, and CI mandatory for V1. MS-02 and later development remain unauthorized. See [closure record](docs/VERIFICATION.md#11-c07ms-01-closure-2026-11-27).
