"""Runs against a small stand-in server; no Swing AI account needed."""
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

import swing_ai_mcp as m


class Stub(BaseHTTPRequestHandler):
    seen, reply = [], (200, {}, b'{"data":1}')

    def do_GET(self):
        Stub.seen.append((self.path, self.headers.get("Authorization")))
        code, headers, body = Stub.reply
        self.send_response(code)
        for k, v in headers.items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


@pytest.fixture
def stub(monkeypatch):
    s = HTTPServer(("127.0.0.1", 0), Stub)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    Stub.seen, Stub.reply = [], (200, {}, b'{"data":1}')
    monkeypatch.setenv("SWING_API", f"http://127.0.0.1:{s.server_port}/")
    monkeypatch.setenv("SWING_KEY", "k")
    yield Stub
    s.shutdown()


def test_paths_and_key(stub):
    assert m.stock("m&m.ns") == '{"data":1}'
    m.sector_catchup("us_mid", "co_leader")
    m.pullbacks("india_mid")
    assert [p for p, _ in stub.seen] == ["/api/v1/stock/M%26M.NS", "/api/v1/catchup/us_mid?mode=co_leader",
                                         "/api/v1/scan/india_mid?only=leader_pullback"]
    assert {a for _, a in stub.seen} == {"Bearer k"}


def test_bad_ticker_is_never_sent(stub):
    assert "not a ticker" in m.stock("../admin") and "not a ticker" in m.earnings("")
    assert stub.seen == []


def test_errors_explain_the_next_step(stub):
    stub.reply = (401, {}, b'{"error":"Bad key."}')
    assert "Bad key. Create or check your key" in m.momentum_list()
    stub.reply = (429, {"Retry-After": "7"}, b"")
    assert "Wait 7 seconds" in m.momentum_list()


def test_redirects_do_not_carry_the_key(stub):
    stub.reply = (302, {"Location": "/elsewhere"}, b"")
    assert "redirect" in m.momentum_list() and len(stub.seen) == 1


def test_needs_a_safe_address(monkeypatch):
    monkeypatch.delenv("SWING_API", raising=False)
    assert "not connected" in m.momentum_list()
    monkeypatch.setenv("SWING_API", "http://example.com")
    assert "https://" in m.momentum_list()
