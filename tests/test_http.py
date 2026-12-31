import http.client
import json
import sys
import threading
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from openjustice.server import make_server

class HttpTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = make_server(0)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.port = cls.server.server_port

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=3)

    def request(self, method, route, body=None, headers=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=4)
        try:
            conn.request(method, route, body=body, headers=headers or {})
            response = conn.getresponse()
            return response.status, dict(response.getheaders()), response.read()
        finally:
            conn.close()

    def post(self, payload):
        return self.request("POST", "/api/navigate", json.dumps(payload), {"Content-Type":"application/json"})

    def test_assets(self):
        for path, mime in (("/", "text/html"), ("/app.js", "text/javascript"), ("/style.css", "text/css")):
            status, headers, data = self.request("GET", path)
            self.assertEqual(status, 200)
            self.assertTrue(headers["Content-Type"].startswith(mime))
            self.assertEqual(headers["Cache-Control"], "no-store")
            self.assertIn("frame-ancestors 'none'", headers["Content-Security-Policy"])
            self.assertTrue(data)

    def test_valid_request(self):
        status, _, body = self.post({"language":"ar","topic":"family","urgent":False})
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["route"], "family")
        self.assertIn("مساعدة", json.loads(body)["summary"])

    def test_urgent_request(self):
        status, _, body = self.post({"language":"en","topic":"other","urgent":True})
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["route"], "urgent")

    def test_extra_fields(self):
        status, _, body = self.post({"language":"ar","topic":"family","urgent":False,"name":"synthetic"})
        self.assertEqual(status, 400)
        self.assertNotIn(b"synthetic", body)

    def test_large_body(self):
        status, _, _ = self.request("POST","/api/navigate", "x"*513, {"Content-Type":"application/json"})
        self.assertEqual(status, 413)

    def test_malformed_json(self):
        status, _, _ = self.request("POST","/api/navigate","{",{"Content-Type":"application/json"})
        self.assertEqual(status,400)

    def test_invalid_content_type(self):
        status, _, _ = self.request("POST","/api/navigate","x",{"Content-Type":"text/plain"})
        self.assertEqual(status,415)

    def test_host_and_origin(self):
        self.assertEqual(self.request("GET","/",headers={"Host":"example.test"})[0],403)
        self.assertEqual(self.request("POST","/api/navigate","{}",{"Origin":"https://example.test","Content-Type":"application/json"})[0],403)

    def test_unknown_path(self):
        self.assertEqual(self.request("GET","/../README.md")[0],404)
        self.assertEqual(self.request("POST","/unknown","{}",{"Content-Type":"application/json"})[0],404)

if __name__ == "__main__":
    unittest.main()
