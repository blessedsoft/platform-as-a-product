import json
import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock

sys.path.insert(0, str(Path(__file__).parents[1]))
import app


class HandlerTests(unittest.TestCase):
    def request(self, path):
        handler = object.__new__(app.Handler)
        handler.path = path
        handler.send_response = MagicMock()
        handler.send_header = MagicMock()
        handler.end_headers = MagicMock()
        handler.wfile = MagicMock()
        handler.respond = app.Handler.respond.__get__(handler)
        app.Handler.do_GET(handler)
        return handler

    def test_health_endpoint(self):
        handler = self.request("/health")
        handler.send_response.assert_called_once_with(200)
        payload = json.loads(handler.wfile.write.call_args.args[0])
        self.assertEqual(payload["status"], "ok")

    def test_unknown_endpoint(self):
        handler = self.request("/missing")
        handler.send_response.assert_called_once_with(404)

    def test_root_endpoint(self):
        handler = self.request("/")
        handler.send_response.assert_called_once_with(200)
        payload = json.loads(handler.wfile.write.call_args.args[0])
        self.assertEqual(payload["service"], app.SERVICE)

    def test_metrics_endpoint(self):
        handler = self.request("/metrics")
        handler.send_response.assert_called_once_with(200)
        body = handler.wfile.write.call_args.args[0].decode()
        self.assertIn("# TYPE http_requests_total counter", body)
        self.assertRegex(body, r"http_requests_total [1-9][0-9]*")


if __name__ == "__main__":
    unittest.main()
