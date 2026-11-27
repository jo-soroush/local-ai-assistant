// Version-1 SSE transport and per-view lifecycle; independent of editor APIs.
import { BackendError, DEFAULT_TIMEOUT_MS, normalizeTimeout, validateBackendUrl } from "./client";
import type { EditorContextPayload } from "./context";
import type { ReadFilePayload } from "./workspace";

export const MAX_SSE_EVENT_BYTES = 65536;
export interface StreamEvent {
  version: 1;
  type: "start" | "token" | "done" | "error";
  request_id: string;
  text?: string;
  finish_reason?: string;
  error?: { code: string; message: string };
}
export class SSEParser {
  private bytes: number[] = [];
  private requestId: string | undefined;
  terminal = false;
  feed(chunk: Uint8Array): StreamEvent[] {
    const events: StreamEvent[] = [];
    for (const byte of chunk) {
      if (this.terminal) { throw new BackendError("Data after terminal stream event."); }
      this.bytes.push(byte);
      if (this.bytes.length > MAX_SSE_EVENT_BYTES) { throw new BackendError("Streaming event exceeds the safe size limit."); }
      if (this.bytes.length < 2 || byte !== 10 || this.bytes[this.bytes.length - 2] !== 10) { continue; }
      let e: StreamEvent;
      try {
        const frame = new TextDecoder("utf-8", { fatal: true }).decode(new Uint8Array(this.bytes));
        const lines = frame.slice(0, -2).split("\n");
        if (lines.length !== 2 || !lines[0].startsWith("event: ") || !lines[1].startsWith("data: ")) { throw Error(); }
        e = JSON.parse(lines[1].slice(6)) as StreamEvent;
        if (!e || e.version !== 1 || e.type !== lines[0].slice(7) ||
            typeof e.request_id !== "string" || !/^[a-zA-Z0-9-]{1,64}$/.test(e.request_id)) { throw Error(); }
        if (!this.requestId) {
          if (e.type !== "start") { throw Error(); }
          this.requestId = e.request_id;
        } else if (e.request_id !== this.requestId || e.type === "start") { throw Error(); }
        if (e.type === "token" && (typeof e.text !== "string" || !e.text)) { throw Error(); }
        if (e.type === "done" && !["stop", "length"].includes(e.finish_reason ?? "")) { throw Error(); }
        if (e.type === "error" && (!e.error || typeof e.error.code !== "string" ||
            !/^[a-z_]{1,64}$/.test(e.error.code) || typeof e.error.message !== "string" || e.error.message.length > 500)) { throw Error(); }
        if (!["start", "token", "done", "error"].includes(e.type)) { throw Error(); }
      } catch { throw new BackendError("Backend returned a malformed stream event."); }
      this.bytes = [];
      this.terminal = e.type === "done" || e.type === "error";
      events.push(e);
    }
    return events;
  }
  finish(): void {
    if (this.bytes.length || !this.terminal) { throw new BackendError("Connection ended before stream completion."); }
  }
}

export type TerminalState = "completed" | "failed" | "cancelled";
export class ActiveRequest {
  state: "idle" | "connecting" | "streaming" | TerminalState = "idle";
  private seq = 0;
  private active?: { id: number; controller: AbortController };
  begin(): { id: number; signal: AbortSignal } | undefined {
    if (this.active) { return undefined; }
    this.active = { id: ++this.seq, controller: new AbortController() };
    this.state = "connecting";
    return { id: this.active.id, signal: this.active.controller.signal };
  }
  isCurrent(id: number): boolean { return this.active?.id === id; }
  started(id: number): boolean {
    if (!this.isCurrent(id)) { return false; }
    this.state = "streaming"; return true;
  }
  finish(id: number, state: TerminalState = "completed"): boolean {
    if (!this.isCurrent(id)) { return false; }
    this.active = undefined; this.state = state; return true;
  }
  stop(): number | undefined {
    const current = this.active;
    if (!current) { return undefined; }
    this.active = undefined;
    this.state = "cancelled";
    current.controller.abort();
    return current.id;
  }
}

export async function postChatStream(
  baseUrl: string, message: string, signal: AbortSignal, onEvent: (e: StreamEvent) => void,
  timeoutMs = DEFAULT_TIMEOUT_MS, context?: EditorContextPayload, toolResults?: ReadFilePayload[]
): Promise<void> {
  const origin = validateBackendUrl(baseUrl);
  const controller = new AbortController();
  let timedOut = false;
  let timer: ReturnType<typeof setTimeout>;
  const reset = () => {
    clearTimeout(timer);
    timer = setTimeout(() => { timedOut = true; controller.abort(); }, normalizeTimeout(timeoutMs));
  };
  const abort = () => controller.abort();
  signal.addEventListener("abort", abort, { once: true });
  if (signal.aborted) { abort(); }
  let reader: ReadableStreamDefaultReader<Uint8Array> | undefined;
  reset();
  try {
    const response = await fetch(`${origin}/v1/chat/stream`, {
      method: "POST", headers: { "Content-Type": "application/json" }, redirect: "error",
      body: JSON.stringify({ message, ...(context ? { context } : {}),
        ...(toolResults?.length ? { tool_results: toolResults } : {}) }), signal: controller.signal,
    });
    if (!response.ok) {
      // Bounded error-envelope inspection; never echo untrusted backend message text.
      reader = response.body?.getReader();
      const bytes: number[] = [];
      if (reader) {
        while (true) {
          const part = await reader.read();
          if (part.done) { break; }
          if (bytes.length + part.value.length > MAX_SSE_EVENT_BYTES) { break; }
          bytes.push(...part.value);
        }
      }
      let suffix = "";
      try {
        const data = JSON.parse(new TextDecoder("utf-8", { fatal: true }).decode(new Uint8Array(bytes)));
        const code = data?.error?.code;
        const rid = data?.request_id;
        if (typeof code === "string" && /^[a-z_]{1,64}$/.test(code)) { suffix += ` (${code})`; }
        if (typeof rid === "string" && /^[a-zA-Z0-9-]{1,64}$/.test(rid)) { suffix += ` [request ${rid}]`; }
      } catch { /* generic safe HTTP status remains available */ }
      throw new BackendError(`Backend error: HTTP ${response.status}${suffix}.`);
    }
    if (response.headers.get("content-type")?.split(";")[0] !== "text/event-stream" || !response.body) {
      throw new BackendError("Backend did not return an event stream.");
    }
    const parser = new SSEParser();
    reader = response.body.getReader();
    while (true) {
      const part = await reader.read();
      if (part.done) { parser.finish(); return; }
      const events = parser.feed(part.value);
      for (const event of events) {
        reset(); onEvent(event);
        if (event.type === "error") { throw new BackendError(`Backend stream error: ${event.error!.code} [request ${event.request_id}].`); }
      }
      if (parser.terminal) { parser.finish(); return; }
    }
  } catch (err) {
    if (signal.aborted) { throw new DOMException("Request cancelled.", "AbortError"); }
    if (timedOut) { throw new BackendError("Backend stream inactivity timeout expired."); }
    if (err instanceof BackendError) { throw err; }
    throw new BackendError("Connection to the local backend failed or was interrupted.");
  } finally {
    clearTimeout(timer!);
    signal.removeEventListener("abort", abort);
    controller.abort();
    try { await reader?.cancel(); } catch { /* closed transport */ }
    reader?.releaseLock();
  }
}
