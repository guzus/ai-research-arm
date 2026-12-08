#!/usr/bin/env python3
"""Offline tests for scripts/prefetch_ai_news.py (the AI News discovery step)."""

from __future__ import annotations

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


def _resolver(address: str):
    def resolve(host, port, type=None):  # noqa: A002 - mirrors getaddrinfo
        return [(socket.AF_INET, socket.SOCK_STREAM, 6, "", (address, 0))]
    return resolve


class _Response(io.BytesIO):
    def __init__(self, body: bytes, content_type: str = "text/html; charset=utf-8",
                 url: str = "https://example.com/final"):
        super().__init__(body)
        self.headers = {"Content-Type": content_type}
        self._url = url

    def geturl(self):
        return self._url


class PublicUrlTest(unittest.TestCase):
    def test_public_https_host_is_allowed(self):
        self.assertTrue(prefetch.public_url("https://example.com/a?b=c",
                                            resolve=_resolver("93.184.216.34")))

    def test_private_loopback_and_metadata_hosts_are_refused(self):
        for address in ("127.0.0.1", "10.0.0.5", "192.168.1.1", "169.254.169.254",
                        "100.64.0.7", "::1", "fd7a:115c:a1e0::1"):
            self.assertFalse(prefetch.public_url("https://news.example/x",
                                                 resolve=_resolver(address)), address)

    def test_non_http_credentials_and_odd_ports_are_refused(self):
        ok = _resolver("93.184.216.34")
        for url in ("file:///etc/passwd", "ftp://example.com/x", "https://u:p@example.com/",
                    "https://example.com:8443/", "http://example.com:22/", "https:///x",
                    "https://example.com:notaport/", ""):
            self.assertFalse(prefetch.public_url(url, resolve=ok), url)

    def test_unresolvable_host_is_refused(self):
        def fail(*_args, **_kwargs):
            raise socket.gaierror("no such host")
        self.assertFalse(prefetch.public_url("https://nope.invalid/", resolve=fail))

    def test_redirect_to_private_host_is_refused(self):
        handler = prefetch._GuardedRedirects()
        with unittest.mock.patch.object(prefetch, "public_url", return_value=False):
            with self.assertRaises(prefetch.urllib.error.HTTPError):
                handler.redirect_request(None, None, 302, "Found", {},
                                         "http://169.254.169.254/latest/meta-data/")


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


class FetchPageTest(unittest.TestCase):
    def test_ok_page_is_bounded(self):
        body = ("<title>T</title><p>" + "word " * 5000 + "</p>").encode()
        page = prefetch.fetch_page("https://example.com/a",
                                   opener=lambda url: _Response(body), check=lambda url: True)
        self.assertEqual("ok", page["status"])
        self.assertEqual(prefetch.PAGE_CHARS, len(page["text"]))
        self.assertTrue(page["truncated"])
        self.assertEqual("https://example.com/final", page["final_url"])

    def test_non_public_url_is_never_opened(self):
        def opener(url):
            raise AssertionError("must not fetch")
        page = prefetch.fetch_page("http://localhost/x", opener=opener, check=lambda url: False)
        self.assertEqual("error", page["status"])

    def test_non_html_and_network_errors_are_data(self):
        pdf = prefetch.fetch_page("https://example.com/a.pdf", check=lambda url: True,
                                  opener=lambda url: _Response(b"%PDF", "application/pdf"))
        self.assertEqual(("error", "not an HTML page"), (pdf["status"], pdf["error"]))

        def boom(url):
            raise TimeoutError("timed out")
        dead = prefetch.fetch_page("https://example.com/b", opener=boom, check=lambda url: True)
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
    def _run(self, queries, out):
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
            out = Path(tmp) / ".agent-input" / "ai-news"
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

    def test_no_results_exits_3_and_writes_nothing(self):
        queries = [{"source": "gdelt", "query": "q", "status": "error",
                    "error": "HTTP 429", "results": []}]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "ai-news"
            self.assertEqual(3, self._run(queries, out))
            self.assertFalse(out.exists())

    def test_rejects_a_malformed_date(self):
        with unittest.mock.patch("sys.stderr", io.StringIO()), self.assertRaises(SystemExit):
            prefetch.main(["--today", "today", "--yesterday", "2026-12-07"])


if __name__ == "__main__":
    unittest.main()
