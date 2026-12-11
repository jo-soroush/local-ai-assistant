# RISE Local AI Assistant — VS Code extension

[Back to Main README](../README.md)

Prototype extension: a chat view behind its own Activity Bar icon, editor context and user-attached workspace files. Not production ready and not approved for deployment (see Limitations below). Messages go to the local backend (`riseAssistant.backendUrl`, loopback only, default `http://127.0.0.1:8765`); `riseAssistant.requestTimeoutMs` defaults to 130000 ms (1000–180000) and bounds streaming inactivity, including the initial wait. It resets only on complete accepted SSE events, not partial bytes; a progressing stream has no fixed total deadline. A smaller setting can expire during model loading or context checks.

## Install and use
Installation is described once, in the repository's [root README](../README.md): install Ollama and the model, start the backend, build the VSIX, install it in your normal VS Code window and run **Developer: Reload Window**. Then click the **RISE Assistant** icon in the Activity Bar (the strip of icons at the far left of the window), or run **RISE Assistant: Ask** from the Command Palette, which only reveals the chat view. Ollama and the backend are not started by the extension; start them yourself each time (see "Every time you want to use the assistant" in the root README).

The chat log and any attached file survive hiding and re-showing the same view, and replies that arrive while it is hidden are shown, in order, when it is shown again. The transcript lives in the webview: disposal/replacement or a window reload loses it; disposal of the active view also clears its pending attachment. It is not sent as conversation history or persisted. To keep the chat on the right, drag the icon to the Secondary Side Bar or set `workbench.sideBar.location` to `right`.

**Model and Provider.** The top of the chat shows `Model:` and `Provider:` from the backend's `GET /v1/model-info`. They are the backend's *configured* values, not a health check: they do not confirm that Ollama is running or the model is installed. `Backend offline` means the extension could not reach the backend.

## Architecture and streaming
`extension.ts` owns the view, context/attachment validation and one active request per view. `stream.ts` posts to `/v1/chat/stream`, parses bounded version-1 SSE and manages cancellation/lifecycle; `client.ts` supplies URL policy and model-info access and retains the legacy whole-response client. `webview.ts` renders incremental text; `view.ts` queues hidden-view updates.

The UI moves through **Connecting** and **Streaming**, then **Completed**, **Stopped** or **Failed**. Send is disabled and Stop is visible while active. Stop is idempotent, aborts the HTTP request and preserves partial text marked `[Stopped]`. Errors, idle timeouts, malformed/oversized events and premature disconnect preserve partial text marked `[Failed]`. A successful `done` with `finish_reason=length` keeps **Completed** and adds `[Response cut off at token limit]`; there is no automatic continuation. Completed describes transport completion, not answer correctness.

The parser handles split UTF-8 and frames, enforces a 65,536-byte event limit including framing and rejects invalid ordering or request IDs. Disposal/replacement cancels old work; stale callbacks cannot update a newer request/view. Hiding alone preserves the request and uses the existing outbox. Model output uses `textContent`, with nonce CSP and no external webview assets; redirects are refused. Stop propagates cancellation to the backend/upstream transport, but does not establish exact GPU-stop timing. See [backend SSE behavior](../backend/README.md#sse-and-cancellation) and [C07 evidence](../docs/tasks/C07_EVIDENCE.md) for tested boundaries. See the [Preserved evidence and current status](../docs/VERIFICATION.md#132-preserved-evidence-and-current-status).

## Editor context
The chat view has an **Include editor context** checkbox (on by default) and a line showing exactly what will be sent.
- Non-empty selection: the selected text. Otherwise the whole active file.
- Only existing `file:` documents inside the open workspace (symlinks resolved) are eligible. Text comes from the editor buffer, including unsaved edits; untitled and virtual documents are refused. Max 16,000 characters; nothing is clipped.
- Protected names (case-insensitive): `.env`, `.env.*`, `*.pem`, `*.key`, `*.ppk`, `*.p12`, `*.pfx`, and `id_rsa`, `id_dsa`, `id_ecdsa`, `id_ed25519`, each optionally followed by `_` and any suffix. Files under `.ssh/` are blocked unless their name ends in `.pub`. Private-key text is also blocked.
- If context is requested but unusable, the question is **not** sent and the reason is shown. Uncheck the box to ask without code.

**Current protection gap.** Editor context (`context.ts`) does not apply the attachment-only `.git`/`.aws` directory and `.npmrc`/`.netrc`/`.pypirc` exclusions. It reads the editor buffer, not through the attachment reader's 64 KiB disk cap or descriptor/race checks. Its own resolved-workspace, sensitive-name/private-key and selected-text limits still apply. Inspect context before sharing it. [T04](../docs/development-plan/RISE_DEVELOPMENT_CARDS_v3.md#t04--workspace-context-and-protected-reads) proposes parity before remote code sharing; those stronger protections are not already implemented for editor context.

## Workspace file tools

Click **Attach workspace file…** in the chat view, type part of a file name, pick a file from the list, and ask your question. The extension runs two read-only tools **on your request**:

- `search_files` — finds file names in the open workspace (names only, max 50 results, `node_modules`, `.git`, `out`, `dist`, `.venv`, `__pycache__` skipped).
- `read_file` — reads the file you picked and sends its text with your question to the local backend.

**Tool initiation is user-driven, not model-driven.** The model is never given tools and does not decide what to read; this is not autonomous agent tool calling. The backend never opens files; it only receives the text.

Limits and refusals: one file per message, max 64 KiB on disk and 16,000 characters, nonempty UTF-8 text only. Refused: paths outside the workspace (including `..` and symlinks that resolve outside), binary files, the protected names listed under Editor context, files with private-key text, and anything under `.git`/`.aws` or named `.npmrc`/`.netrc`/`.pypirc`. The file is re-read when you send; if that fails, nothing is sent and the attachment remains until you remove or replace it. Once validation succeeds, the attachment is consumed before contacting the backend, even if that transport attempt or backend request fails; reattach the file to retry with its content. The chosen file is shown before sending and noted in the chat log. There is no write, edit or shell capability.

**Attachment race and platform limits.** Node has no `openat()`, so a path check alone cannot stop someone with write access to the workspace from swapping a file or parent folder for a symlink between checking and opening. The attachment read therefore opens with `O_NOFOLLOW`/`O_NONBLOCK`, then requires the opened file (device + inode) to be the file the path resolves to, both after opening and after reading; anything else returns nothing ("changed"). A residual window remains for an attacker who can flip the filesystem several times between those checks in precise order; it is not closed by this design. Special files (FIFO, device, socket) are never read. Name checks for `.ssh`, `.git`, `.aws`, `.env`, `.env.*`, the listed key names and credential files ignore case. The attachment is bound to the workspace folders and real file selected. A workspace-folder change clears it with a visible message. If its path is retargeted, send-time validation fails, nothing is sent, and the attachment remains until you remove or replace it.

## Proposed team extension — not implemented
Under [Master Plan §9](../docs/development-plan/RISE_MASTER_PLAN_v4.md#9-development-roadmap-and-dependencies) and the [team contract](../docs/contracts/RISE_TEAM_API_V1_v3.md), T05/T12 would add host-managed New Chat, sessions and bounded multi-turn history; T13–T18/T28 would add protected model-driven tools, an Extension Host Agent Engine and Activity UI. T09 would add authenticated internal-server connectivity; T19–T22 would add validated proposals, native Diff and explicit guarded Apply/Reject/Undo. Current user-driven tools, temporary UI transcript, local-only connection and no-edit behavior remain as described above. The exact team baseline still requires team acceptance and Harness activation. Until then, the [existing owner-led authorization and review controls](../AGENTS.md#1-authority-and-transition) remain binding. All cards remain PLANNED / NOT AUTHORIZED and require separate authorization. Native file application would still require its separate security gate and explicit user approval.

## Developer notes
Complete dependency installation and service setup are in the [Main README](../README.md). The commands below assume that setup is complete.

The extension's [package manifest](package.json) and [lockfile](package-lock.json) define its dependencies and scripts for local development and future CI. Run the npm commands in `vscode-extension/`.

**Build and test** (from the repository root)
```bash
cd vscode-extension
npm run compile      # tsc -p ./
npm test             # compile + node --test
npm run typecheck
```

**Run in the Extension Development Host (F5).**
1. Open the repository root in VS Code `^1.141.0` (>=1.141.0 and <2.0.0) and start Ollama and the backend (see the root README).
2. Press **F5** and choose "Run RISE Assistant Extension" (compiles first). The new window opens on `dev-workspace/` (not the repository root, because VS Code will not open an already-open folder in a second window).
3. In the new window click the RISE Assistant icon, then open `sample.py` or untick **Include editor context**.
4. End the debug session with **Shift+F5** in the original window. Service stop instructions are in the Main README.

Set breakpoints in `src/*.ts` in the original window; source maps are generated. While the VSIX is installed, F5 still runs the development copy inside the Extension Development Host window.

**Packaging.** Follow the [Main README build/install steps](../README.md#6-build-and-install-the-extension-once-then-after-updates). `@vscode/vsce` is downloaded by `npx` and is not a project dependency. `.vscodeignore` excludes source, tests, source maps and development dependencies; runtime files are the manifest, README, media and compiled `out/*.js`. There are no runtime dependencies. The package version is currently `0.0.1`, the VSIX is `rise-local-ai-assistant-0.0.1.vsix` and the extension ID is `local.rise-local-ai-assistant`. Rebuild, reinstall with `--force` when replacing the same version, and reload the window after updates; the version number alone does not identify the installed build.

Tests cover context/read restrictions, attachment lifecycle, client policy, SSE parsing, cancellation, stale events, hidden views and controls in a fake DOM. They do not replace real Extension Host observations. Results: [baseline verification](../docs/VERIFICATION.md) and [C07 evidence](../docs/tasks/C07_EVIDENCE.md).

## Limitations
This is an independently developed personal project, **not production ready** and not an official or sponsored RISE project. RISE organizational approval is relevant only to a proposed future RISE adoption. Existing extension/UI branding is retained.
- It talks only to a local backend and a local Ollama model, both on loopback. The backend has no authentication or TLS, so any local process can call it; never expose it on a network interface. The extension does not start the backend or Ollama.
- Tools are user-driven, not model-driven: there is no agent, no file editing and no terminal access.
- Secret detection is by file name and private-key text only. Other secrets inside ordinary files can be attached and sent to the local model.
- File reads have a residual race window (Node has no `openat()`), described above.
- Prompt injection from file content is mitigated, not eliminated.
- Historical independent verification covered the tested macOS configuration. Philip reported Windows test results, which have not been independently verified. Linux remains untested. Cross-platform acceptance has not been established. Inference backends other than Ollama are not implemented. Full interruption/recovery GUI behavior, real GUI cutoff display and some numerical GUI timings remain unverified; see the C07 evidence above.
- The visible chat log is not sent as conversation history and is not persisted; disposal/re-resolution loses it.
