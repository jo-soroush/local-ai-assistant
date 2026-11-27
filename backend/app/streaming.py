"""Provider-neutral bounded SSE framing. Payload content is never logged."""
import asyncio
import json

import anyio

from starlette.responses import StreamingResponse

from .llm.base import LLMError, LLMBadResponse, LLMTimeout

MAX_SSE_EVENT_BYTES = 65536
STREAM_IDLE_TIMEOUT_S = 120.0


class PreparedStreamingResponse(StreamingResponse):
    """Own prepared resources even if sending headers fails before body iteration."""

    def __init__(self, content, close_upstream, **kwargs):
        super().__init__(content, **kwargs)
        self.close_upstream = close_upstream

    async def __call__(self, scope, receive, send):
        try:
            await super().__call__(scope, receive, send)
        finally:
            await self.close_upstream()


class StreamEventTooLarge(LLMError):
    code = "stream_event_too_large"


def event(kind: str, request_id: str, **fields) -> bytes:
    data = {"version": 1, "type": kind, "request_id": request_id, **fields}
    wire = (f"event: {kind}\ndata: " + json.dumps(data, ensure_ascii=True, separators=(",", ":")) + "\n\n").encode("utf-8")
    if len(wire) > MAX_SSE_EVENT_BYTES:
        raise StreamEventTooLarge("Streaming event exceeds the safe size limit.")
    return wire


def safe_error(exc: Exception):
    # Never echo provider exception bodies, model names/configuration or request content.
    if isinstance(exc, LLMError):
        return {"code": exc.code, "message": {
            "llm_model_not_found": "Configured model was not found.",
            "llm_unavailable": "Local model service is unavailable.",
            "llm_timeout": "Model stream timed out.",
            "context_too_large": "Request exceeds the model context budget.",
            "stream_event_too_large": "Streaming event exceeds the safe size limit.",
        }.get(exc.code, "Model stream failed.")}
    return {"code": "internal_error", "message": "Internal streaming error."}


async def next_part(iterator):
    try:
        async with asyncio.timeout(STREAM_IDLE_TIMEOUT_S):
            return await anext(iterator)
    except TimeoutError:
        raise LLMTimeout("Model stream timed out.") from None


async def prepare_stream(provider, messages, request_id):
    iterator = provider.stream(messages).__aiter__()
    try:
        # Preparation owns its configured whole-exchange deadline in the provider.
        # The fixed idle budget applies only after the prepared marker.
        first = await anext(iterator)
        if first.text or first.finish_reason is not None:
            raise LLMBadResponse("Provider did not prepare a stream.")
    except BaseException:
        with anyio.CancelScope(shield=True):
            await iterator.aclose()
        raise

    cleanup_task = None

    async def close_upstream():
        nonlocal cleanup_task
        # Body and response share one close operation. Shield AnyIO disconnect scopes
        # and finish cleanup even if asyncio cancellation arrives during the close.
        cancelled = False
        with anyio.CancelScope(shield=True):
            if cleanup_task is None:
                cleanup_task = asyncio.create_task(iterator.aclose())
            while True:
                try:
                    await asyncio.shield(cleanup_task)
                    break
                except asyncio.CancelledError:
                    if cleanup_task.cancelled():
                        raise
                    cancelled = True
        if cancelled:
            raise asyncio.CancelledError

    async def body():
        try:
            yield event("start", request_id)
            async for part in bounded_parts(iterator):
                if part.text:
                    yield event("token", request_id, text=part.text)
                if part.finish_reason is not None:
                    yield event("done", request_id, finish_reason=part.finish_reason)
                    return
            raise LLMBadResponse("Model stream ended before completion.")
        except Exception as exc:
            yield event("error", request_id, error=safe_error(exc))
        finally:
            await close_upstream()

    return PreparedStreamingResponse(body(), close_upstream, media_type="text/event-stream", headers={
        "X-Request-ID": request_id, "Cache-Control": "no-store", "X-Accel-Buffering": "no",
    })


async def bounded_parts(iterator):
    while True:
        try:
            yield await next_part(iterator)
        except StopAsyncIteration:
            return
