"""Unit tests for service/host/start.py GCS pre-prepared results loader."""
import http.server
import json
import os
import sys
import tempfile
import threading
import unittest
import urllib.error

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import start


class _FakeGcs(http.server.BaseHTTPRequestHandler):
    objects = {}
    seen_headers = []

    def log_message(self, fmt, *args):
        pass

    def do_GET(self):
        self.seen_headers.append((self.path, dict(self.headers)))
        if self.path == "/token":
            if self.headers.get("Metadata-Flavor") != "Google":
                self.send_response(403)
                self.end_headers()
                return
            body = json.dumps({"access_token": "tok-test"}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)
            return
        if self.headers.get("Authorization") != "Bearer tok-test":
            self.send_response(401)
            self.end_headers()
            return
        data = self.objects.get(self.path)
        if data is None:
            self.send_response(404)
            self.end_headers()
            return
        self.send_response(200)
        self.end_headers()
        self.wfile.write(data)


class TestGcsStart(unittest.TestCase):
    def setUp(self):
        _FakeGcs.objects = {}
        _FakeGcs.seen_headers = []
        self.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _FakeGcs)
        self.port = self.srv.server_address[1]
        self.thread = threading.Thread(target=self.srv.serve_forever, daemon=True)
        self.thread.start()
        self.base = f"http://127.0.0.1:{self.port}"

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()

    def test_fetches_required_and_skips_missing_optional(self):
        _FakeGcs.objects = {
            "/storage/v1/b/test-bkt/o/results%2Flatest%2Funits.parquet?alt=media": b"PAR1fake",
            "/storage/v1/b/test-bkt/o/results%2Flatest%2Fprovenance.json?alt=media": b'{"dataset":"national"}',
            "/storage/v1/b/test-bkt/o/results%2Flatest%2FRUN.txt?alt=media": b"National index test\n",
            "/storage/v1/b/test-bkt/o/results%2Flatest%2FTAG.txt?alt=media": b"national-2026-11-22\n",
        }
        with tempfile.TemporaryDirectory() as tmp:
            start.fetch_gcs_results(
                "test-bkt",
                prefix="results/latest",
                out=tmp,
                token_url=f"{self.base}/token",
                api_base=self.base,
            )
            from pathlib import Path
            p = Path(tmp)
            self.assertEqual((p / "units.parquet").read_bytes(), b"PAR1fake")
            self.assertEqual((p / "provenance.json").read_text(), '{"dataset":"national"}')
            self.assertEqual((p / "RUN.txt").read_text(), "National index test\n")
            self.assertEqual((p / "TAG.txt").read_text(), "national-2026-11-22\n")
            self.assertFalse((p / "area_stats.json").exists())

    def test_missing_required_file_raises(self):
        _FakeGcs.objects = {
            "/storage/v1/b/test-bkt/o/results%2Flatest%2Funits.parquet?alt=media": b"PAR1fake",
        }
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(urllib.error.HTTPError):
                start.fetch_gcs_results(
                    "test-bkt",
                    prefix="results/latest",
                    out=tmp,
                    token_url=f"{self.base}/token",
                    api_base=self.base,
                )


if __name__ == "__main__":
    unittest.main()
