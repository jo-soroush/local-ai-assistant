export function getWebviewHtml(nonce: string, cspSource: string): string {
  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src ${cspSource} 'nonce-${nonce}'; script-src 'nonce-${nonce}';">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>RISE Assistant</title>
<style nonce="${nonce}">
  body { font-family: var(--vscode-font-family); padding: 8px; }
  #log { white-space: pre-wrap; margin-bottom: 12px; }
  .msg { margin: 6px 0; padding: 6px 8px; border-radius: 4px; background: var(--vscode-editor-inactiveSelectionBackground); }
  .user { font-weight: bold; }
  .note { opacity: 0.75; font-size: 0.9em; }
  #model { margin: 0 0 8px; font-size: 0.9em; white-space: pre-line; }
  #model.warn { color: var(--vscode-errorForeground); }
  #ctx { margin: 6px 0; font-size: 0.9em; }
  #att { margin: 6px 0; font-size: 0.9em; }
  #ctx.warn { color: var(--vscode-errorForeground); }
  .error { color: var(--vscode-errorForeground); border: 1px solid var(--vscode-errorForeground); }
  textarea { width: 100%; box-sizing: border-box; min-height: 60px; }
</style>
</head>
<body>
<div id="model" title="Configured in the backend. Not checked against the model server.">Checking backend…</div>
<div id="log"></div>
<div id="ctx"></div>
<label><input type="checkbox" id="useContext" checked> Include editor context</label>
<div id="att"><button id="attach">Attach workspace file…</button> <span id="attText"></span> <button id="detach" hidden>Remove</button></div>
<textarea id="input" placeholder="Ask the assistant (Ctrl/Cmd+Enter to send)"></textarea>
<button id="send">Send</button>
<button id="stop" hidden>Stop</button>
<span id="status" role="status"></span>
<script nonce="${nonce}">
  const vscode = acquireVsCodeApi();
  const log = document.getElementById('log');
  const input = document.getElementById('input');
  const useContext = document.getElementById('useContext');
  const ctx = document.getElementById('ctx');
  const model = document.getElementById('model');
  function renderModel(m) {
    model.className = '';
    if (m.state === 'ok') {
      model.textContent = 'Model: ' + m.model + '\\nProvider: ' + m.provider;
    } else if (m.state === 'offline') {
      model.className = 'warn';
      model.textContent = 'Backend offline';
    } else if (m.state === 'unavailable') {
      model.className = 'warn';
      model.textContent = 'Model info unavailable';
    } else {
      model.textContent = 'Checking backend…';
    }
  }
  let ctxState = { ok: false, text: 'Checking editor…' };
  function renderCtx() {
    if (!useContext.checked) {
      ctx.className = '';
      ctx.textContent = 'No editor content will be sent.';
    } else if (ctxState.ok) {
      ctx.className = '';
      ctx.textContent = 'Will send: ' + ctxState.text;
    } else {
      ctx.className = 'warn';
      ctx.textContent = 'Context unavailable: ' + ctxState.text;
    }
  }
  useContext.addEventListener('change', renderCtx);
  renderCtx();
  const attText = document.getElementById('attText');
  const detach = document.getElementById('detach');
  document.getElementById('attach').addEventListener('click', () => vscode.postMessage({ type: 'attachFile' }));
  detach.addEventListener('click', () => vscode.postMessage({ type: 'clearAttachment' }));
  function add(cls, label, text) {
    const d = document.createElement('div');
    d.className = 'msg ' + cls;
    d.textContent = label + ': ' + text;
    log.appendChild(d);
  }
  let busy = false;
  let activeId;
  let partial;
  const sendButton = document.getElementById('send');
  const stopButton = document.getElementById('stop');
  const status = document.getElementById('status');
  stopButton.addEventListener('click', () => vscode.postMessage({ type: 'stop' }));
  function setBusy(value) {
    busy = value; sendButton.disabled = value; stopButton.hidden = !value;
  }
  function send() {
    if (busy) { return; }
    const text = input.value;
    if (!text.trim()) { return; }
    setBusy(true);
    add('user', 'You', text);
    vscode.postMessage({ type: 'ask', text, useContext: useContext.checked });
    input.value = '';
  }
  document.getElementById('send').addEventListener('click', send);
  input.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && (e.metaKey || e.ctrlKey)) { send(); }
  });
  window.addEventListener('message', (e) => {
    if (!e.data) { return; }
    if (e.data.type === 'requestRejected') {
      if (busy && activeId === undefined) { setBusy(false); status.textContent = 'Request not accepted'; }
    }
    else if (e.data.type === 'streamBegin') {
      activeId = e.data.id; setBusy(true); status.textContent = 'Connecting';
      partial = document.createElement('div'); partial.className = 'msg assistant';
      partial.textContent = 'Assistant: '; log.appendChild(partial);
    }
    else if (e.data.type === 'streamState' && e.data.id === activeId) { status.textContent = 'Streaming'; }
    else if (e.data.type === 'streamToken' && e.data.id === activeId) { partial.textContent += e.data.text; }
    else if (e.data.type === 'streamEnd' && e.data.id === activeId) {
      if (e.data.state !== 'completed') { partial.textContent += e.data.state === 'cancelled' ? ' [Stopped]' : ' [Failed]'; }
      else if (e.data.finishReason === 'length') { partial.textContent += ' [Response cut off at token limit]'; }
      status.textContent = e.data.state === 'cancelled' ? 'Stopped' : e.data.state === 'failed' ? 'Failed' : 'Completed';
      activeId = undefined; setBusy(false);
    }
    else if (e.data.type === 'reply') { add('assistant', 'Assistant', e.data.text); }
    else if (e.data.type === 'error') { add('error', 'Error', e.data.text); }
    else if (e.data.type === 'note') { add('note', 'Sent', e.data.text); }
    else if (e.data.type === 'attachment') {
      attText.textContent = e.data.text ? 'Will send file: ' + e.data.text : '';
      detach.hidden = !e.data.text;
    }
    else if (e.data.type === 'modelInfo') { renderModel(e.data); }
    else if (e.data.type === 'context') { ctxState = { ok: !!e.data.ok, text: String(e.data.text) }; renderCtx(); }
  });
</script>
</body>
</html>`;
}
