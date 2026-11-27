// Runs the real chat page script against a tiny fake DOM to check how the model line is drawn.
import { test } from "node:test";
import * as assert from "node:assert/strict";
import * as vm from "node:vm";
import { getWebviewHtml } from "../webview";

function loadPage() {
  const html = getWebviewHtml("n0nce", "vscode-resource:");
  const script = /<script nonce="n0nce">([\s\S]*)<\/script>/.exec(html)?.[1];
  assert.ok(script, "page script found");
  const elements: Record<string, { textContent: string; className: string; hidden: boolean; value: string; checked: boolean; disabled?: boolean }> = {};
  const el = (id: string) =>
    (elements[id] ??= { textContent: html.includes(`id="${id}">`) ? "" : "", className: "", hidden: false, value: "", checked: true });
  const clicks: Record<string, () => void> = {};
  let onMessage: (e: { data: unknown }) => void = () => {};
  const sandbox = {
    acquireVsCodeApi: () => ({ postMessage() {} }),
    document: {
      getElementById: el,
      createElement: () => ({ className: "", textContent: "" }),
    },
    window: { addEventListener: (_t: string, cb: typeof onMessage) => (onMessage = cb) },
  };
  // Elements need addEventListener / appendChild too.
  for (const id of ["useContext", "attach", "detach", "send", "stop", "input", "log"]) {
    Object.assign(el(id), { addEventListener(type: string, cb: () => void) { if (type === "click") { clicks[id] = cb; } }, appendChild() {} });
  }
  new vm.Script(script).runInNewContext(sandbox); // throws on a syntax error in the page script
  return { elements, clicks, model: el("model"), post: (data: unknown) => onMessage({ data }), html };
}

test("the page script is valid and the model line starts as 'Checking backend…'", () => {
  const { html } = loadPage();
  assert.match(html, /<div id="model"[^>]*>Checking backend…<\/div>/);
});

test("model and provider are shown on two lines from the backend's answer", () => {
  const { model, post } = loadPage();
  post({ type: "modelInfo", state: "ok", provider: "Ollama", model: "qwen2.5-coder:7b" });
  assert.equal(model.textContent, "Model: qwen2.5-coder:7b\nProvider: Ollama");
  assert.equal(model.className, "");
});

test("offline replaces the model text, so no stale model remains", () => {
  const { model, post } = loadPage();
  post({ type: "modelInfo", state: "ok", provider: "Ollama", model: "qwen2.5-coder:7b" });
  post({ type: "modelInfo", state: "offline" });
  assert.equal(model.textContent, "Backend offline");
  assert.doesNotMatch(model.textContent, /qwen/);
  assert.equal(model.className, "warn");
});

test("'unavailable' and 'checking' states never show a model name", () => {
  const { model, post } = loadPage();
  post({ type: "modelInfo", state: "unavailable" });
  assert.equal(model.textContent, "Model info unavailable");
  post({ type: "modelInfo", state: "checking" });
  assert.equal(model.textContent, "Checking backend…");
});

test("the page does not claim the model is loaded, healthy or generating", () => {
  const { html } = loadPage();
  assert.doesNotMatch(html, /\b(loaded|healthy|generating|online|ready)\b/i);
});


test("stream UI appends safely, restores controls and marks partial Stop/failure/cutoff", () => {
  const { elements, post } = loadPage();
  post({ type: "streamBegin", id: 1 });
  assert.equal(elements.send.disabled, true); assert.equal(elements.stop.hidden, false);
  post({ type: "streamToken", id: 1, text: "<script>untrusted</script>" });
  post({ type: "streamToken", id: 0, text: "STALE" });
  post({ type: "streamEnd", id: 1, state: "cancelled" });
  assert.equal(elements.send.disabled, false); assert.equal(elements.stop.hidden, true);
  post({ type: "streamBegin", id: 2 });
  post({ type: "streamEnd", id: 1, state: "failed" });
  assert.equal(elements.send.disabled, true);
  post({ type: "streamEnd", id: 2, state: "completed", finishReason: "length" });
  assert.equal(elements.send.disabled, false);
});


test("host rejection releases pending send without ending an acknowledged active stream", () => {
  const { elements, clicks, post } = loadPage();
  elements.input.value = "synthetic"; clicks.send();
  assert.equal(elements.send.disabled, true);
  post({ type: "requestRejected" });
  assert.equal(elements.send.disabled, false); assert.equal(elements.stop.hidden, true);
  elements.input.value = "next"; clicks.send(); post({ type: "streamBegin", id: 7 });
  post({ type: "requestRejected" });
  assert.equal(elements.send.disabled, true); assert.equal(elements.stop.hidden, false);
  post({ type: "streamEnd", id: 7, state: "completed" });
  assert.equal(elements.send.disabled, false);
});


// Protocol-message unit checks only; not real Extension Host GUI evidence.
for (const [state, expected] of [["failed", "Failed"], ["cancelled", "Stopped"], ["completed", "Completed"]]) {
  test(`late rejection acknowledgement preserves accepted request ${state} status`, () => {
    const { elements, post } = loadPage();
    post({ type: "streamBegin", id: 42 });
    post({ type: "streamEnd", id: 42, state });
    post({ type: "requestRejected" });
    assert.equal(elements.status.textContent, expected);
    assert.equal(elements.send.disabled, false);
    assert.equal(elements.stop.hidden, true);
  });
}
