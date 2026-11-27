import { test } from "node:test";
import * as assert from "node:assert/strict";
import { ActiveRequest, SSEParser, MAX_SSE_EVENT_BYTES, postChatStream } from "../stream";

const frame = (type: string, extra = {}, rid = "r") => new TextEncoder().encode(
  `event: ${type}\ndata: ${JSON.stringify({ version: 1, type, request_id: rid, ...extra })}\n\n`);
const wire = () => Buffer.concat([frame("start"), frame("token", { text: "🙂 é" }), frame("done", { finish_reason: "length" })]);

test("SSE arbitrary randomized split points and Unicode bytes", () => {
  for (let step = 1; step < 50; step++) {
    const p = new SSEParser(); const raw = wire(); const events = [];
    for (let i=0; i<raw.length; i+=step) { events.push(...p.feed(raw.subarray(i,i+step))); }
    p.finish();
    assert.deepEqual(events.map(e=>e.type), ["start","token","done"]);
    assert.equal(events[1].text,"🙂 é"); assert.equal(events[2].finish_reason,"length");
  }
});
test("reject malformed, truncated, stale identity, duplicate terminal and overlong event", () => {
  for (const raw of [frame("token",{text:"early"}), Buffer.from("event: start\ndata: {}\n\n"),
    Buffer.concat([frame("start"),frame("token",{text:"x"},"other")]), Buffer.concat([wire(),frame("done",{finish_reason:"stop"})]),
    Buffer.from("x".repeat(MAX_SSE_EVENT_BYTES+1))]) {
    assert.throws(()=>new SSEParser().feed(raw));
  }
  const p=new SSEParser();p.feed(frame("start"));assert.throws(()=>p.finish());
});
test("exact event byte bound inclusive of framing",()=>{
  const p=new SSEParser();p.feed(frame("start"));
  const overhead=frame("token",{text:""}).length;
  assert.equal(p.feed(frame("token",{text:"a".repeat(MAX_SSE_EVENT_BYTES-overhead)})).length,1);
  assert.throws(()=>p.feed(frame("token",{text:"a".repeat(MAX_SSE_EVENT_BYTES-overhead+1)})));
});
test("one active request, repeated Stop, completion, stale ticket cannot finish new request",()=>{
  const c=new ActiveRequest();const a=c.begin()!;assert.equal(c.begin(),undefined);
  assert.equal(c.stop(),a.id);assert.ok(a.signal.aborted);assert.equal(c.stop(),undefined);
  const b=c.begin()!;assert.equal(c.finish(a.id),false);assert.equal(c.isCurrent(a.id),false);
  assert.ok(c.finish(b.id));assert.equal(c.finish(b.id),false);assert.ok(c.begin());
});
test("transport preserves request payload, redirects, progressive events and safe in-band failures",async()=>{
  const old=globalThis.fetch; let cancelled=false;
  globalThis.fetch=(async(url,init)=>{
    assert.match(String(url),/\/v1\/chat\/stream$/);assert.equal(init?.redirect,"error");
    assert.deepEqual(JSON.parse(String(init?.body)),{message:"synthetic"});
    return new Response(new ReadableStream({start(c){c.enqueue(frame("start"));c.enqueue(frame("token",{text:"partial"}));c.enqueue(frame("error",{error:{code:"llm_timeout",message:"safe"}}));},cancel(){cancelled=true;}}),{headers:{"content-type":"text/event-stream"}});
  }) as typeof fetch;
  try {
    const seen:string[]=[];
    await assert.rejects(postChatStream("http://127.0.0.1:8765","synthetic",new AbortController().signal,e=>{seen.push(e.type);}),/llm_timeout/);
    assert.deepEqual(seen,["start","token","error"]);assert.ok(cancelled);
  } finally {globalThis.fetch=old;}
});
test("Stop aborts active body and completes without waiting for a model reply",async()=>{
  const old=globalThis.fetch;const c=new AbortController();let cancelled=false;
  globalThis.fetch=(async(_url,init)=>new Response(new ReadableStream({start(stream){stream.enqueue(frame("start"));init!.signal!.addEventListener("abort",()=>stream.error(new DOMException("aborted","AbortError")));},cancel(){cancelled=true;}}),{headers:{"content-type":"text/event-stream"}})) as typeof fetch;
  try {
    await assert.rejects(postChatStream("http://127.0.0.1:8765","synthetic",c.signal,()=>c.abort()),{name:"AbortError"});
  } finally {globalThis.fetch=old;}
});

test("partial incoming bytes do not reset streaming idle timer",async()=>{
  const old=globalThis.fetch;
  let interval:ReturnType<typeof setInterval>|undefined;
  globalThis.fetch=(async(_url,init)=>new Response(new ReadableStream({start(stream){
    interval=setInterval(()=>stream.enqueue(new Uint8Array([120])),25);
    init!.signal!.addEventListener("abort",()=>{clearInterval(interval);stream.error(new DOMException("abort","AbortError"));});
  },cancel(){clearInterval(interval);}}),{headers:{"content-type":"text/event-stream"}})) as typeof fetch;
  try {await assert.rejects(postChatStream("http://127.0.0.1:8765","synthetic",new AbortController().signal,()=>{},1000),/inactivity timeout/);}
  finally {clearInterval(interval);globalThis.fetch=old;}
});

test("pre-stream HTTP errors retain safe code and server ID, never raw backend message",async()=>{
  const old=globalThis.fetch;
  globalThis.fetch=(async()=>new Response(JSON.stringify({error:{code:"llm_model_not_found",message:"FAKE-SECRET-SENTINEL"},request_id:"server-id"}),{status:502})) as typeof fetch;
  try {
    await assert.rejects(postChatStream("http://127.0.0.1:8765","synthetic",new AbortController().signal,()=>{}),e=>{
      assert.match(String(e),/502.*llm_model_not_found.*server-id/);assert.doesNotMatch(String(e),/FAKE-SECRET/);return true;
    });
  } finally {globalThis.fetch=old;}
});

test("explicit lifecycle states follow connect, stream and one terminal outcome",()=>{
  const c=new ActiveRequest();assert.equal(c.state,"idle");const a=c.begin()!;
  assert.equal(c.state,"connecting");assert.ok(c.started(a.id));assert.equal(c.state,"streaming");
  assert.ok(c.finish(a.id,"failed"));assert.equal(c.state,"failed");assert.equal(c.started(a.id),false);
  c.begin();c.stop();assert.equal(c.state,"cancelled");
});
