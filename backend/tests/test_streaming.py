import asyncio
import json

import httpx
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.llm.factory import get_provider
from app.llm.base import StreamPart, LLMModelNotFound, LLMBadResponse, LLMTimeout
from app.streaming import event, MAX_SSE_EVENT_BYTES, StreamEventTooLarge
from test_ollama_provider import provider, MESSAGES


class Bytes(httpx.AsyncByteStream):
    def __init__(self, parts):
        self.parts = parts
        self.closed = False

    async def __aiter__(self):
        for part in self.parts:
            yield part

    async def aclose(self):
        self.closed = True


def record(text='', done=False, reason='stop'):
    return (json.dumps({'message': {'content': text}, 'done': done, 'done_reason': reason}, ensure_ascii=False)+'\n').encode()


def collect(p):
    async def run():
        return [part async for part in p.stream(MESSAGES)]
    return asyncio.run(run())


def test_adapter_stream_split_unicode_cutoff_and_close():
    raw = record('🙂 hello') + record('!', True, 'length')
    stream = Bytes([bytes([b]) for b in raw])
    p = provider(lambda req: httpx.Response(200, stream=stream))
    parts = collect(p)
    assert parts == [StreamPart(), StreamPart(text='🙂 hello'), StreamPart(text='!'), StreamPart(finish_reason='length')]
    assert stream.closed


@pytest.mark.parametrize('raw', [b'{bad}\n', b'{}\n', b'\xff\n', record('no terminal'), b'x'*65536, record('x'*65536)])
def test_adapter_rejects_malformed_truncated_oversize(raw):
    stream = Bytes([raw])
    with pytest.raises(LLMBadResponse):
        collect(provider(lambda req: httpx.Response(200, stream=stream)))
    assert stream.closed


@pytest.mark.parametrize('status,error', [(404, LLMModelNotFound), (500, LLMBadResponse), (302, LLMBadResponse)])
def test_adapter_stream_http_failure(status, error):
    with pytest.raises(error):
        collect(provider(lambda req: httpx.Response(status)))


def test_adapter_stalled_partial_bytes_do_not_reset_idle(monkeypatch):
    monkeypatch.setattr('app.llm.ollama.STREAM_IDLE_TIMEOUT_S', .025)
    class Stall(Bytes):
        async def __aiter__(self):
            for _ in range(50):
                await asyncio.sleep(.005)
                yield b'x'
    stream = Stall([])
    with pytest.raises(LLMTimeout):
        collect(provider(lambda req: httpx.Response(200, stream=stream)))
    assert stream.closed


def test_adapter_abort_closes_upstream():
    stream = Bytes([record('token'), record('', True)])
    async def run():
        iterator = provider(lambda req: httpx.Response(200, stream=stream)).stream(MESSAGES)
        await anext(iterator)
        await anext(iterator)
        await iterator.aclose()
    asyncio.run(run())
    assert stream.closed


def test_exact_encoded_event_bound():
    overhead = len(event('token', 'r', text=''))
    assert len(event('token', 'r', text='a'*(MAX_SSE_EVENT_BYTES-overhead))) == MAX_SSE_EVENT_BYTES
    with pytest.raises(StreamEventTooLarge):
        event('token', 'r', text='a'*(MAX_SSE_EVENT_BYTES-overhead+1))
    with pytest.raises(StreamEventTooLarge):
        event('token', 'r', text='🙂'*10000)


class Fake:
    closed = False
    def __init__(self, mode): self.mode = mode
    async def stream(self, messages):
        try:
            if self.mode == 'pre_error': raise LLMModelNotFound('SECRET-SENTINEL')
            yield StreamPart()
            yield StreamPart(text='partial')
            if self.mode == 'error': raise RuntimeError('SECRET-SENTINEL')
            if self.mode == 'oversize': yield StreamPart(text='a'*65536)
            if self.mode == 'truncated': return
            yield StreamPart(finish_reason='length')
            raise AssertionError('never iterate after terminal')
        finally:
            self.closed = True


@pytest.mark.parametrize('mode,terminal', [('ok','done'),('error','error'),('oversize','error'),('truncated','error')])
def test_route_terminal_safe_and_server_ids(mode, terminal, caplog):
    fake = Fake(mode)
    app.dependency_overrides[get_provider] = lambda: fake
    try:
        r = TestClient(app).post('/v1/chat/stream', json={'message':'SYNTHETIC-PROMPT'}, headers={'X-Request-ID':'attacker'})
    finally:
        app.dependency_overrides.clear()
    frames = [json.loads(f.split('data: ')[1]) for f in r.text.strip().split('\n\n')]
    assert r.status_code == 200
    assert frames[0]['type'] == 'start'
    assert frames[-1]['type'] == terminal
    assert sum(f['type'] in ('done','error') for f in frames)==1
    assert all(f['request_id'] == r.headers['X-Request-ID'] != 'attacker' for f in frames)
    assert 'SECRET-SENTINEL' not in r.text + caplog.text
    assert 'SYNTHETIC-PROMPT' not in caplog.text
    if terminal=='done': assert frames[-1]['finish_reason']=='length'
    assert fake.closed


def test_pre_stream_error_and_request_validation():
    app.dependency_overrides[get_provider] = lambda: Fake('pre_error')
    try:
        c = TestClient(app)
        r = c.post('/v1/chat/stream', json={'message':'hi'})
        assert r.status_code==502 and r.json()['error']['code']=='llm_model_not_found'
        assert 'SECRET' not in r.text
        assert c.post('/v1/chat/stream', json={'message':'hi','extra':1}).status_code==422
        assert c.post('/v1/chat/stream', content=b'x'*262145).status_code==413
    finally:
        app.dependency_overrides.clear()


def test_route_disconnect_cancels_provider_during_generation_and_preparation():
    async def run(before_ready):
        prepared = asyncio.Event()
        closed = asyncio.Event()
        class Pending:
            async def stream(self, messages):
                try:
                    if before_ready:
                        prepared.set()
                        await asyncio.Event().wait()
                    yield StreamPart()
                    prepared.set()
                    await asyncio.Event().wait()
                finally:
                    closed.set()
        app.dependency_overrides[get_provider] = lambda: Pending()
        first = True
        async def receive():
            nonlocal first
            if first:
                first=False
                return {'type':'http.request','body':b'{"message":"synthetic"}','more_body':False}
            await prepared.wait()
            if not before_ready:
                await asyncio.sleep(.01)
            return {'type':'http.disconnect'}
        sent=[]
        async def send(message): sent.append(message)
        scope={'type':'http','asgi':{'version':'3.0','spec_version':'2.0'},'http_version':'1.1',
               'method':'POST','path':'/v1/chat/stream','raw_path':b'/v1/chat/stream',
               'query_string':b'','headers':[(b'content-type',b'application/json')],
               'server':('127.0.0.1',8765),'client':('127.0.0.1',1),'scheme':'http'}
        try:
            await asyncio.wait_for(app(scope,receive,send),1)
            assert closed.is_set()
        finally: app.dependency_overrides.clear()
    asyncio.run(run(False))
    asyncio.run(run(True))


def test_backend_provider_idle_becomes_single_safe_error(monkeypatch):
    monkeypatch.setattr('app.streaming.STREAM_IDLE_TIMEOUT_S', .02)
    class Pending:
        async def stream(self, messages):
            yield StreamPart()
            await asyncio.sleep(1)
    app.dependency_overrides[get_provider] = lambda: Pending()
    try:
        r=TestClient(app).post('/v1/chat/stream',json={'message':'synthetic'})
        assert r.text.count('event: error')==1
        assert 'llm_timeout' in r.text
        assert 'event: done' not in r.text
    finally: app.dependency_overrides.clear()


def test_stream_overflow_mapping():
    from app.llm.base import LLMContextTooLarge
    with pytest.raises(LLMContextTooLarge):
        collect(provider(lambda req: httpx.Response(400, text='request (99999 tokens) exceeds the available context size')))


def test_stream_confidentiality_context_attachment_and_provider_failure(caplog):
    fake=Fake('error')
    app.dependency_overrides[get_provider]=lambda:fake
    payload={'message':'PROMPT-FAKE-SECRET','context':{'kind':'file','path':'synthetic.py','start_line':1,'end_line':1,'text':'EDITOR-FAKE-SECRET'},
             'tool_results':[{'tool':'read_file','path':'fake.py','start_line':1,'end_line':1,'text':'ATTACHMENT-FAKE-SECRET'}]}
    try:
        r=TestClient(app).post('/v1/chat/stream',json=payload)
        for sentinel in ['PROMPT-FAKE-SECRET','EDITOR-FAKE-SECRET','ATTACHMENT-FAKE-SECRET','SECRET-SENTINEL']:
            assert sentinel not in r.text+caplog.text
    finally:app.dependency_overrides.clear()


def test_adapter_midstream_transport_failure_and_no_body_echo():
    from app.llm.base import LLMUnavailable
    class Broken(Bytes):
        async def __aiter__(self):
            yield record('partial')
            raise httpx.ReadError('FAKE-SECRET-RAW-ERROR')
    stream=Broken([])
    with pytest.raises(LLMUnavailable) as exc:
        collect(provider(lambda req:httpx.Response(200,stream=stream)))
    assert 'FAKE-SECRET' not in str(exc.value)
    assert stream.closed



def test_adapter_empty_stream_is_not_success():
    with pytest.raises(LLMBadResponse, match='empty reply'):
        collect(provider(lambda req:httpx.Response(200,stream=Bytes([record('',True)]))))


def test_overlong_partial_record_after_coalesced_valid_frame_is_rejected_immediately():
    collect_stream=Bytes([record('partial')+b'x'*65536])
    with pytest.raises(LLMBadResponse, match='too large'):
        collect(provider(lambda req:httpx.Response(200,stream=collect_stream)))
    assert collect_stream.closed


@pytest.mark.parametrize('preparation_budget,succeeds', [(0.15, True), (0.01, False)])
def test_preparation_uses_configured_provider_budget_not_stream_idle(monkeypatch, preparation_budget, succeeds):
    from app.streaming import prepare_stream
    monkeypatch.setattr('app.streaming.STREAM_IDLE_TIMEOUT_S', .005)
    p = provider(lambda req: httpx.Response(200, stream=Bytes([record('ok', True)])), timeout_s=preparation_budget)
    original = p._window_size
    async def slow_window(client):
        await asyncio.sleep(.025)
        return await original(client)
    p._window_size = slow_window
    async def run():
        response = await prepare_stream(p, MESSAGES, 'synthetic-id')
        return b''.join([chunk async for chunk in response.body_iterator])
    if succeeds:
        assert b'event: done' in asyncio.run(run())
    else:
        with pytest.raises(LLMTimeout):
            asyncio.run(run())


def test_disconnect_after_preparation_before_body_iteration_closes_transport():
    """A disconnected header send must release already-prepared upstream resources."""
    from app.streaming import prepare_stream
    from starlette.requests import ClientDisconnect

    async def run():
        transport = Bytes([record('synthetic', True)])
        p = provider(lambda req: httpx.Response(200, stream=transport))
        original_stream = p.stream
        owned = None
        def tracked_stream(messages):
            nonlocal owned
            owned = original_stream(messages)
            return owned
        p.stream = tracked_stream
        response = await prepare_stream(p, MESSAGES, 'synthetic-id')
        assert not transport.closed, 'upstream must be open after preparation'
        body_started = False
        async def disconnected_send(message):
            nonlocal body_started
            if message['type'] == 'http.response.start':
                raise OSError('synthetic client disconnected before headers')
            body_started = True
        async def receive():
            return {'type': 'http.disconnect'}
        try:
            with pytest.raises(ClientDisconnect):
                await response({'type': 'http', 'asgi': {'spec_version': '2.4'}}, receive, disconnected_send)
            assert not body_started, 'the regression targets the pre-body handoff only'
            assert transport.closed, 'prepared upstream transport remains open after pre-body disconnect'
        finally:
            # Test-owned cleanup prevents this intentionally failing regression from leaking resources.
            await response.body_iterator.aclose()
            await owned.aclose()
            assert transport.closed
    asyncio.run(run())


@pytest.mark.parametrize('outcome', ['done', 'error', 'timeout', 'header_disconnect', 'body_disconnect'])
def test_response_owns_exactly_one_cleanup_on_all_exit_paths(monkeypatch, outcome):
    from app.streaming import prepare_stream
    from starlette.requests import ClientDisconnect
    monkeypatch.setattr('app.streaming.STREAM_IDLE_TIMEOUT_S', .005)
    async def run():
        class CountingProvider:
            position = 0
            close_calls = 0
            closed = False
            def stream(self, messages): return self
            def __aiter__(self): return self
            async def __anext__(self):
                self.position += 1
                if self.position == 1: return StreamPart()
                if self.position == 2: return StreamPart(text='synthetic')
                if outcome == 'error': raise LLMBadResponse('synthetic failure')
                if outcome == 'timeout': await asyncio.Event().wait()
                return StreamPart(finish_reason='stop')
            async def aclose(self):
                self.close_calls += 1
                await asyncio.sleep(0)
                self.closed = True
        p = CountingProvider()
        response = await prepare_stream(p, MESSAGES, 'synthetic-id')
        sent = []
        async def send(message):
            if outcome == 'header_disconnect' and message['type'] == 'http.response.start':
                raise OSError('synthetic disconnect')
            if outcome == 'body_disconnect' and b'event: token' in message.get('body', b''):
                raise OSError('synthetic disconnect')
            sent.append(message)
        async def receive(): return {'type': 'http.disconnect'}
        if 'disconnect' in outcome:
            with pytest.raises(ClientDisconnect):
                await response({'type':'http','asgi':{'spec_version':'2.4'}}, receive, send)
        else:
            await response({'type':'http','asgi':{'spec_version':'2.4'}}, receive, send)
            wire = b''.join(m.get('body', b'') for m in sent)
            assert wire.count(b'event: done') + wire.count(b'event: error') == 1
        assert p.closed
        assert p.close_calls == 1
    asyncio.run(run())


def test_cancellation_during_response_cleanup_is_not_swallowed_or_repeated():
    from app.streaming import prepare_stream
    async def run():
        closing = asyncio.Event()
        release = asyncio.Event()
        class CountingProvider:
            position = 0
            close_calls = 0
            closed = False
            def stream(self, messages): return self
            def __aiter__(self): return self
            async def __anext__(self):
                self.position += 1
                return StreamPart() if self.position == 1 else StreamPart(finish_reason='stop')
            async def aclose(self):
                self.close_calls += 1
                closing.set()
                await release.wait()
                self.closed = True
        p = CountingProvider()
        response = await prepare_stream(p, MESSAGES, 'synthetic-id')
        async def send(message): pass
        async def receive(): return {'type':'http.disconnect'}
        task = asyncio.create_task(response({'type':'http','asgi':{'spec_version':'2.4'}}, receive, send))
        await asyncio.wait_for(closing.wait(), 1)
        task.cancel()
        await asyncio.sleep(0)
        task.cancel()  # Repeated task cancellation must not cancel the single close operation.
        await asyncio.sleep(0)
        release.set()
        with pytest.raises(asyncio.CancelledError):
            await task
        assert p.close_calls == 1 and p.closed
    asyncio.run(run())
