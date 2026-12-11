import * as vscode from "vscode";
import { streamChat } from "./client";

export function activate(ctx: vscode.ExtensionContext) {
  ctx.subscriptions.push(
    vscode.commands.registerCommand("localAssistant.setToken", async () => {
      const t = await vscode.window.showInputBox({ prompt: "Backend token", password: true });
      if (t) await ctx.secrets.store("localAssistant.token", t);   // SecretStorage, not settings
    }),
    vscode.commands.registerCommand("localAssistant.open", () => openChat(ctx))
  );
}

function openChat(ctx: vscode.ExtensionContext) {
  const panel = vscode.window.createWebviewPanel("localAssistant", "Local Assistant", vscode.ViewColumn.Beside, { enableScripts: true });
  const nonce = Math.random().toString(36).slice(2);
  panel.webview.html = html(nonce);
  const history: { role: string; content: string }[] = [];

  panel.webview.onDidReceiveMessage(async (m) => {
    if (m.type !== "send") return;
    const token = await ctx.secrets.get("localAssistant.token");
    if (!token) { panel.webview.postMessage({ type: "error", text: "No token. Run 'Local Assistant: Set token'." }); return; }
    const ed = vscode.window.activeTextEditor;           // step 3 in miniature: editor context
    const sel = ed && !ed.selection.isEmpty ? ed.document.getText(ed.selection) : "";
    const content = sel ? `${m.text}\n\nSelected code:\n${sel}` : m.text;
    history.push({ role: "user", content });
    const url = vscode.workspace.getConfiguration("localAssistant").get<string>("backendUrl")!;
    let reply = "";
    try {
      await streamChat(url, token, history, (piece) => { reply += piece; panel.webview.postMessage({ type: "chunk", text: piece }); });
      history.push({ role: "assistant", content: reply });
      panel.webview.postMessage({ type: "done" });
    } catch (e) { panel.webview.postMessage({ type: "error", text: String(e) }); }
  });
}

function html(nonce: string) {
  // Strict CSP: no external scripts, only our nonce'd inline script.
  return `<!DOCTYPE html><html><head><meta charset="UTF-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'nonce-${nonce}';">
<style>body{font-family:var(--vscode-font-family);padding:8px}#log{white-space:pre-wrap;margin-bottom:8px}input{width:80%}</style></head>
<body><div id="log"></div><input id="in" placeholder="Fråga..."><button id="go">Skicka</button>
<script nonce="${nonce}">
const vs = acquireVsCodeApi(), log = document.getElementById('log'), inp = document.getElementById('in');
function send(){ if(!inp.value) return; log.textContent += '\\n\\nDu: ' + inp.value + '\\nAI: '; vs.postMessage({type:'send', text: inp.value}); inp.value=''; }
document.getElementById('go').onclick = send; inp.onkeydown = e => { if(e.key==='Enter') send(); };
window.addEventListener('message', e => { const m=e.data; if(m.type==='chunk') log.textContent += m.text; if(m.type==='error') log.textContent += '[fel] '+m.text; });
</script></body></html>`;
}
