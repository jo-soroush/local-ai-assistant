// Talks to the backend using the OpenAI-compatible streaming contract.
export async function streamChat(
  baseUrl: string, token: string, messages: { role: string; content: string }[], onPiece: (s: string) => void
): Promise<void> {
  const res = await fetch(`${baseUrl}/v1/chat/completions`, {
    method: "POST",
    headers: { "content-type": "application/json", authorization: `Bearer ${token}` },
    body: JSON.stringify({ messages, stream: true }),
  });
  if (!res.ok || !res.body) throw new Error(`Backend ${res.status}`);
  const reader = res.body.getReader(); const dec = new TextDecoder(); let buf = "";
  for (;;) {
    const { done, value } = await reader.read(); if (done) break;
    buf += dec.decode(value, { stream: true });
    let i; while ((i = buf.indexOf("\n\n")) >= 0) {
      const ev = buf.slice(0, i).trim(); buf = buf.slice(i + 2);
      if (!ev.startsWith("data: ") || ev === "data: [DONE]") continue;
      const piece = JSON.parse(ev.slice(6)).choices?.[0]?.delta?.content;
      if (piece) onPiece(piece);
    }
  }
}
