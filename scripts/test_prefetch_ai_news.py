#!/usr/bin/env python3
"""Offline tests for scripts/prefetch_ai_news.py (the AI News discovery step)."""

from __future__ import annotations

import http.client
import io
import json
import os
import socket
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import prefetch_ai_news as prefetch  # noqa: E402
import research_search  # noqa: E402


def _resolver(address: str, family: int | None = None):
    if family is None:
        family = socket.AF_INET6 if ":" in address else socket.AF_INET

    def resolve(host, port, type=None):  # noqa: A002 - mirrors getaddrinfo
        sockaddr = (address, port or 443, 0, 0) if family == socket.AF_INET6 else (address, port or 443)
        return [(family, socket.SOCK_STREAM, 6, "", sockaddr)]
    return resolve


class _FakeSock:
    def __init__(self, peer_ip: str = "93.184.216.34"):
        self.peer_ip = peer_ip
        self.timeouts: list[float] = []
        self.closed = False

    def settimeout(self, value: float) -> None:
        self.timeouts.append(value)

    def getpeername(self):
        return (self.peer_ip, 443)

    def close(self) -> None:
        self.closed = True


class _FakeResponse:
    def __init__(self, body: bytes = b"", *, status: int = 200,
                 content_type: str = "text/html; charset=utf-8",
                 headers: dict[str, str] | None = None,
                 chunks: list[bytes] | None = None,
                 on_read=None):
        self.status = status
        hdrs = {"Content-Type": content_type}
        if headers:
            hdrs.update(headers)
        self.headers = hdrs
        self._buf = io.BytesIO(body)
        self._chunks = iter(chunks) if chunks is not None else None
        self._on_read = on_read

    def read(self, amt: int = -1) -> bytes:
        if self._on_read is not None:
            self._on_read()
        if self._chunks is not None:
            try:
                return next(self._chunks)
            except StopIteration:
                return b""
        return self._buf.read(amt)


class _FakeConn:
    def __init__(self, response: _FakeResponse, peer_ip: str = "93.184.216.34"):
        self.response = response
        self.sock = _FakeSock(peer_ip)
        self.requests: list[tuple[str, str, dict]] = []
        self.closed = False

    def request(self, method: str, target: str, headers: dict | None = None) -> None:
        self.requests.append((method, target, dict(headers or {})))

    def getresponse(self) -> _FakeResponse:
        return self.response

    def close(self) -> None:
        self.closed = True


class PublicUrlTest(unittest.TestCase):
    def test_public_https_host_is_allowed(self):
        self.assertTrue(prefetch.public_url("https://example.com/a?b=c",
                                            resolve=_resolver("93.184.216.34")))
        self.assertTrue(prefetch.public_url("https://example.com/a",
                                            resolve=_resolver("2606:2800:220:1:248:1893:25c8:1946")))

    def test_private_loopback_metadata_and_ipv4_mapped_hosts_are_refused(self):
        for address in ("127.0.0.1", "10.0.0.5", "192.168.1.1", "169.254.169.254",
                        "100.64.0.7", "::1", "fd7a:115c:a1e0::1",
                        "::ffff:127.0.0.1", "::ffff:169.254.169.254", "::ffff:10.0.0.1"):
            self.assertFalse(prefetch.public_url("https://news.example/x",
                                                 resolve=_resolver(address)), address)

    def test_non_http_credentials_control_chars_and_odd_ports_are_refused(self):
        ok = _resolver("93.184.216.34")
        for url in ("file:///etc/passwd", "ftp://example.com/x", "https://u:p@example.com/",
                    "https://example.com:8443/", "http://example.com:22/", "https:///x",
                    "https://example.com:notaport/", "https://example.com/a\r\nX: 1",
                    "https://example.com/a b", ""):
            self.assertFalse(prefetch.public_url(url, resolve=ok), url)

    def test_unresolvable_host_is_refused(self):
        def fail(*_args, **_kwargs):
            raise socket.gaierror("no such host")
        self.assertFalse(prefetch.public_url("https://nope.invalid/", resolve=fail))

    def test_connect_pinned_connects_to_validated_ip_and_checks_peername(self):
        connected_to = []
        sni_hosts = []

        class _MockSocket:
            def __init__(self, family, socktype, proto):
                self.peer = None

            def settimeout(self, timeout):
                pass

            def connect(self, sockaddr):
                connected_to.append(sockaddr)
                self.peer = sockaddr

            def getpeername(self):
                return self.peer

            def close(self):
                pass

        class _MockSSL:
            def wrap_socket(self, sock, server_hostname=None):
                sni_hosts.append(server_hostname)
                return sock

        endpoints = [(socket.AF_INET, socket.SOCK_STREAM, 6, ("93.184.216.34", 443))]
        with unittest.mock.patch.object(socket, "socket", _MockSocket):
            conn = prefetch._connect_pinned(
                "example.com", 443, "https", endpoints, 100.0,
                clock=lambda: 10.0, ssl_context=_MockSSL(),
            )
        self.assertIsInstance(conn, http.client.HTTPSConnection)
        self.assertEqual([("93.184.216.34", 443)], connected_to)
        self.assertEqual(["example.com"], sni_hosts)

        # Belt-and-braces: even if a socket claims a private peername, refuse it.
        class _ReboundSocket(_MockSocket):
            def getpeername(self):
                return ("169.254.169.254", 443)

        with unittest.mock.patch.object(socket, "socket", _ReboundSocket):
            with self.assertRaises(OSError):
                prefetch._connect_pinned(
                    "example.com", 443, "https", endpoints, 100.0,
                    clock=lambda: 10.0, ssl_context=_MockSSL(),
                )


class ExtractTest(unittest.TestCase):
    def test_title_date_and_text_without_scripts(self):
        body = ("<html><head><title> Lab ships  model </title>"
                "<meta property=\"article:published_time\" content=\"2026-12-08T09:00:00Z\">"
                "<script>var token = 'IGNORE';</script><style>p{}</style></head>"
                "<body><!-- hidden --><p>Lab &amp; Co shipped   a model.</p></body></html>")
        out = prefetch.extract(body)
        self.assertEqual("Lab ships model", out["title"])
        self.assertEqual("2026-12-08T09:00:00Z", out["published"])
        self.assertIn("Lab & Co shipped a model.", out["text"])
        for absent in ("IGNORE", "hidden", "p{}"):
            self.assertNotIn(absent, out["text"])

    def test_json_ld_date(self):
        out = prefetch.extract('<script type="application/ld+json">'
                               '{"datePublished": "2026-12-07"}</script><p>x</p>')
        self.assertEqual("2026-12-07", out["published"])

    def test_pathological_unclosed_tags_extract_in_linear_time(self):
        body = ("<script>" * 10000) + ("<meta " * 10000) + "<p>ok</p>"
        out = prefetch.extract(body)
        self.assertEqual("", out["title"])
        self.assertIsInstance(out["text"], str)


class FetchPageTest(unittest.TestCase):
    def test_ok_page_is_bounded_and_resolves_once(self):
        body = ("<title>T</title><p>" + "word " * 5000 + "</p>").encode()
        resolve_calls = []
        connect_calls = []

        def resolve(host, port, type=None):  # noqa: A002
            resolve_calls.append((host, port))
            return [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("93.184.216.34", port))]

        def connect(host, port, scheme, endpoints, deadline, *, clock=None):
            connect_calls.append((host, port, scheme, endpoints))
            return _FakeConn(_FakeResponse(body))

        page = prefetch.fetch_page("https://example.com/a", resolve=resolve, connect=connect)
        self.assertEqual("ok", page["status"])
        self.assertEqual(prefetch.PAGE_CHARS, len(page["text"]))
        self.assertTrue(page["truncated"])
        self.assertEqual("https://example.com/a", page["final_url"])
        self.assertEqual([("example.com", 443)], resolve_calls)
        self.assertEqual("93.184.216.34", connect_calls[0][3][0][3][0])

    def test_non_public_url_is_never_opened(self):
        def connect(*_args, **_kwargs):
            raise AssertionError("must not fetch")
        page = prefetch.fetch_page("http://localhost/x", resolve=_resolver("127.0.0.1"),
                                   connect=connect)
        self.assertEqual("error", page["status"])
        self.assertEqual("not a public http(s) URL", page["error"])

    def test_relative_redirect_succeeds_and_private_redirect_is_refused(self):
        def resolve(host, port, type=None):  # noqa: A002
            ip = "169.254.169.254" if host == "meta.internal" else "93.184.216.34"
            return [(socket.AF_INET, socket.SOCK_STREAM, 6, "", (ip, port))]

        # Relative redirect on the same public host works.
        responses = iter([
            _FakeResponse(status=302, headers={"Location": "/final"}),
            _FakeResponse(b"<title>Final</title><p>Story body.</p>"),
        ])
        page = prefetch.fetch_page(
            "https://example.com/start",
            resolve=resolve,
            connect=lambda *_a, **_kw: _FakeConn(next(responses)),
        )
        self.assertEqual("ok", page["status"])
        self.assertEqual("https://example.com/final", page["final_url"])

        # Redirect to metadata IP is refused before connecting to second hop.
        connect_hosts = []

        def connect_once(host, port, scheme, endpoints, deadline, *, clock=None):
            connect_hosts.append(host)
            return _FakeConn(_FakeResponse(
                status=302, headers={"Location": "http://meta.internal/latest/meta-data/"}))

        blocked = prefetch.fetch_page("https://example.com/start", resolve=resolve,
                                      connect=connect_once)
        self.assertEqual("error", blocked["status"])
        self.assertIn("redirect to a non-public", blocked["error"])
        self.assertEqual(["example.com"], connect_hosts)

    def test_slowloris_stream_hits_total_page_deadline(self):
        now = [0.0]

        def clock():
            return now[0]

        def advance():
            now[0] += 8.0

        conn = _FakeConn(_FakeResponse(chunks=[b"<p>drip</p>"] * 10, on_read=advance))
        page = prefetch.fetch_page(
            "https://example.com/slow",
            resolve=_resolver("93.184.216.34"),
            connect=lambda *_a, **_kw: conn,
            clock=clock,
            deadline_seconds=20.0,
        )
        self.assertEqual("error", page["status"])
        self.assertIn("page deadline exceeded", page["error"])
        self.assertTrue(conn.closed)

    def test_non_html_and_network_errors_are_data(self):
        ok = _resolver("93.184.216.34")
        pdf = prefetch.fetch_page(
            "https://example.com/a.pdf", resolve=ok,
            connect=lambda *_a, **_kw: _FakeConn(_FakeResponse(b"%PDF", content_type="application/pdf")),
        )
        self.assertEqual(("error", "not an HTML page"), (pdf["status"], pdf["error"]))

        def boom(*_args, **_kwargs):
            raise TimeoutError("timed out")
        dead = prefetch.fetch_page("https://example.com/b", resolve=ok, connect=boom)
        self.assertEqual("error", dead["status"])
        self.assertIn("TimeoutError", dead["error"])


class DiscoveryTest(unittest.TestCase):
    def test_parse_blocks_reads_research_search_output(self):
        chunks = [research_search._block(1, "Title: A paper", "Published: 2026-12-08",
                                         "URL: https://arxiv.org/abs/1"),
                  "(arxiv) no results"]
        self.assertEqual([{"title": "A paper", "published": "2026-12-08",
                           "url": "https://arxiv.org/abs/1"}],
                         prefetch.parse_blocks(chunks))

    def test_page_candidates_dedupe_and_cap_per_host(self):
        results = [{"url": f"https://a.example/{i}"} for i in range(5)]
        results += [{"url": "https://a.example/0"}, {"url": "https://b.example/1"}, {"url": ""}]
        queries = [{"source": "gdelt", "results": results},
                   {"source": "arxiv", "results": [{"url": "https://arxiv.org/abs/1"}]}]
        self.assertEqual(["https://a.example/0", "https://a.example/1", "https://b.example/1"],
                         prefetch.page_candidates(queries))

    def _discover(self, gdelt, blocks):
        with unittest.mock.patch.object(research_search, "_gdelt_call", gdelt), \
                unittest.mock.patch.dict(research_search.BACKENDS,
                                         {"arxiv": blocks, "github": blocks}):
            return prefetch.discover("2026-12-07", sleep=lambda seconds: None)

    def test_discover_requests_the_recent_window_and_survives_a_dead_source(self):
        calls = []

        def gdelt(query, *, n, sort, timespan):
            self.assertTrue(query.endswith(" sourcelang:english"), query)
            calls.append((sort, timespan))
            return [{"title": "T", "url": "https://a.example/1", "domain": "a.example",
                     "seendate": "20261208T010000Z", "language": "English"}], ""

        def blocks(query, limit, **extra):
            raise OSError("network is unreachable")

        queries = self._discover(gdelt, blocks)
        self.assertEqual({("datedesc", "2d")}, set(calls))
        self.assertEqual("2026-12-08", queries[0]["results"][0]["seen_date"])
        self.assertEqual(["error", "error"], [q["status"] for q in queries[-2:]])
        self.assertIn("created:>2026-12-07", queries[-1]["query"])

    def test_backend_error_line_is_an_error_not_an_empty_result(self):
        queries = self._discover(lambda query, **kw: (None, "HTTP 429: slow down"),
                                 lambda query, limit, **extra: iter(["(github) HTTP 403"]))
        self.assertEqual({"error"}, {q["status"] for q in queries})

    def test_a_rate_limited_query_is_retried(self):
        answers = iter([(None, "HTTP 429: slow down"), ([{"url": "https://a.example/1"}], "")])
        pauses = []
        record = prefetch._query("gdelt", "q", lambda: next(answers), pauses.append)
        self.assertEqual(("ok", ""), (record["status"], record["error"]))
        self.assertEqual([prefetch.RETRY_PAUSE_SECONDS], pauses)


class MainTest(unittest.TestCase):
    def _run(self, queries, out, page=None):
        if page is None:
            page = {"url": "https://a.example/1", "status": "ok", "error": "", "final_url":
                    "https://a.example/1", "title": "T", "published": "2026-12-08",
                    "text": "Lab shipped a model. " * 40, "truncated": False}
        with unittest.mock.patch.object(prefetch, "discover", return_value=queries), \
                unittest.mock.patch.object(prefetch, "fetch_page", return_value=page), \
                unittest.mock.patch("sys.stdout", io.StringIO()), \
                unittest.mock.patch("sys.stderr", io.StringIO()):
            return prefetch.main(["--today", "2026-12-08", "--yesterday", "2026-12-07",
                                  "--out", str(out)])

    def test_writes_discovery_and_wrapped_page_files(self):
        queries = [{"source": "gdelt", "query": "q", "status": "ok", "error": "",
                    "results": [{"url": "https://a.example/1", "title": "T"}]}]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp).resolve() / ".agent-input" / "ai-news"
            out.mkdir(parents=True)
            (out / "stale.txt").write_text("old run\n")
            self.assertEqual(0, self._run(queries, out))
            self.assertFalse((out / "stale.txt").exists())
            document = json.loads((out / "discovery.json").read_text())
            self.assertEqual(1, document["summary"]["pages_fetched"])
            entry = document["pages"][0]
            self.assertNotIn("text", entry)
            self.assertTrue(entry["text_file"].endswith("ai-news/pages/01.txt"))
            lines = (out / "pages" / "01.txt").read_text().splitlines()
            self.assertGreater(len(lines), 1)
            self.assertLessEqual(max(map(len, lines)), 160)
            self.assertEqual([], [p.name for p in out.parent.iterdir() if p.name != "ai-news"])

    def test_write_output_refuses_symlink_parent_and_deep_ancestor(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            victim = root / "victim"
            victim.mkdir()
            (victim / "ai-news").mkdir()
            (victim / "ai-news" / "keep.txt").write_text("do not delete\n")
            (victim / "nested" / "ai-news").mkdir(parents=True)
            (victim / "nested" / "ai-news" / "keep.txt").write_text("do not delete\n")
            link = root / ".agent-input"
            link.symlink_to(victim, target_is_directory=True)
            with self.assertRaises(ValueError):
                prefetch.write_output(link / "ai-news", {"schema": 1}, [])
            with self.assertRaises(ValueError):
                prefetch.write_output(link / "nested" / "ai-news", {"schema": 1}, [])
            self.assertTrue((victim / "ai-news" / "keep.txt").exists())
            self.assertTrue((victim / "nested" / "ai-news" / "keep.txt").exists())

    def test_no_results_exits_3_and_writes_nothing(self):
        queries = [{"source": "gdelt", "query": "q", "status": "error",
                    "error": "HTTP 429", "results": []}]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp).resolve() / "ai-news"
            self.assertEqual(3, self._run(queries, out))
            self.assertFalse(out.exists())

    def test_github_only_or_zero_fetched_pages_exits_3(self):
        queries = [{"source": "github", "query": "AI agent", "status": "ok",
                    "error": "", "results": [{"repo": "x/y", "url": "https://github.com/x/y"}]}]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp).resolve() / "ai-news"
            self.assertEqual(3, self._run(queries, out))
            self.assertFalse(out.exists())

        # arXiv alone still qualifies as verifiable evidence.
        arxiv_only = [{"source": "arxiv", "query": "q", "status": "ok", "error": "",
                       "results": [{"title": "Paper", "published": "2026-12-08",
                                    "url": "https://arxiv.org/abs/1"}]}]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp).resolve() / "ai-news"
            self.assertEqual(0, self._run(arxiv_only, out))
            self.assertTrue((out / "discovery.json").exists())

    def test_rejects_a_malformed_date(self):
        with unittest.mock.patch("sys.stderr", io.StringIO()), self.assertRaises(SystemExit):
            prefetch.main(["--today", "today", "--yesterday", "2026-12-07"])


if __name__ == "__main__":
    unittest.main()
