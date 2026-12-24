"""Run: python3 -m unittest discover -s tests"""
import http.client
import json
import sys
import tempfile
import threading
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "server"))
import brain_server as brain


class ServerTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name).resolve() / "vault"
        for folder in ("wiki/concepts", "wiki/sources", "raw", "rules"):
            (root / folder).mkdir(parents=True)
        (root / "wiki/index.md").write_text("# Wiki Index\n- [[tea]]\n", encoding="utf-8")
        (root / "wiki/log.md").write_text(
            "# Log\n```\n## [YYYY-MM-DD] <op> | <title>\n```\n## [2026-01-01] init | one\n\nA\n\n## [2026-01-02] ingest | two\n\nB\n", encoding="utf-8")
        (root / "wiki/concepts/tea.md").write_text("Green Tea is brewed\nat 80 degrees\n", encoding="utf-8")
        (root / "wiki/concepts/twin.md").write_text("a", encoding="utf-8")
        (root / "wiki/sources/twin.md").write_text("b", encoding="utf-8")
        (root / "raw/note.md").write_text("rawonly", encoding="utf-8")
        (root.parent / "secret.md").write_text("secret", encoding="utf-8")
        old, brain.ROOT = brain.ROOT, root
        self.addCleanup(setattr, brain, "ROOT", old)
        self.root = root
        self.server = brain.make_server("127.0.0.1", 0)
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        # A short timeout: a missing Content-Length shows up as a hang.
        self.conn = http.client.HTTPConnection("127.0.0.1", self.server.server_address[1], timeout=5)
        self.addCleanup(self.conn.close)

    def request(self, method, path, body=None, headers=None):
        self.conn.request(method, path, body, headers or {})
        response = self.conn.getresponse()
        return response, response.read()

    def rpc(self, method, params=None, headers=None, notification=False):
        message = {"jsonrpc": "2.0", "method": method, "params": params or {}}
        if not notification:
            message["id"] = 1
        return self.request("POST", "/mcp", json.dumps(message), headers)

    def call(self, tool, **arguments):
        _, body = self.rpc("tools/call", {"name": tool, "arguments": arguments})
        result = json.loads(body)["result"]
        return result["content"][0]["text"], result["isError"]

    def test_full_handshake_on_one_connection(self):
        response, body = self.rpc("initialize", {"protocolVersion": "2025-03-26"})
        self.assertEqual(json.loads(body)["result"]["protocolVersion"], "2025-03-26")
        sock = self.conn.sock
        response, body = self.rpc("notifications/initialized", notification=True)
        self.assertEqual((response.status, response.getheader("Content-Length"), body), (202, "0", b""))
        _, body = self.rpc("tools/list")
        self.assertEqual({t["name"] for t in json.loads(body)["result"]["tools"]},
                         {"search_brain", "read_page", "get_index", "list_pages", "recent_log"})
        self.assertIs(self.conn.sock, sock)

    def test_search(self):
        self.assertEqual(self.call("search_brain", query="green TEA")[0], "wiki/concepts/tea.md:1: Green Tea is brewed")
        self.assertIn("tea.md:2", self.call("search_brain", query="tea degrees")[0])
        self.assertIn("No matches", self.call("search_brain", query="rawonly")[0])
        self.assertIn("raw/note.md:1", self.call("search_brain", query="rawonly", scope="all")[0])
        self.assertTrue(self.call("search_brain", query=" ")[1])
        self.assertTrue(self.call("search_brain", query="tea", scope="/etc")[1])

    def test_edits_are_live(self):
        (self.root / "wiki/concepts/new.md").write_text("fresh page", encoding="utf-8")
        self.assertIn("new.md:1", self.call("search_brain", query="fresh")[0])

    def test_read_page(self):
        for name in ("tea", "[[tea]]", "wiki/concepts/tea.md"):
            self.assertIn("80 degrees", self.call("read_page", name=name)[0])
        text, failed = self.call("read_page", name="twin")
        self.assertTrue(failed)
        self.assertIn("wiki/sources/twin.md", text)

    def test_cannot_leave_the_vault(self):
        outside = self.root.parent / "secret.md"
        for name in ("../secret.md", "wiki/../../secret.md", str(outside), "secret"):
            text, failed = self.call("read_page", name=name)
            self.assertTrue(failed, name)
        try:
            (self.root / "wiki/link.md").symlink_to(outside)
        except OSError:
            self.skipTest("symlinks not allowed here")
        self.assertTrue(self.call("read_page", name="link")[1])

    def test_log_and_index(self):
        self.assertEqual(self.call("recent_log", count=1)[0], "## [2026-01-02] ingest | two\n\nB")
        self.assertIn("[[tea]]", self.call("get_index")[0])

    def test_web_pages_are_refused(self):
        self.assertEqual(self.rpc("tools/list", headers={"Origin": "https://evil.example"})[0].status, 403)
        self.assertEqual(self.rpc("tools/list", headers={"Origin": "null"})[0].status, 403)
        self.assertEqual(self.rpc("tools/list", headers={"Host": "evil.example"})[0].status, 403)
        self.assertEqual(self.rpc("tools/list", headers={"Origin": "http://localhost:3000"})[0].status, 200)

    def test_other_requests(self):
        self.assertEqual(self.request("GET", "/mcp")[0].status, 405)
        self.assertEqual(self.request("GET", "/.well-known/oauth-protected-resource")[0].status, 404)
        self.assertEqual(self.request("GET", "/healthz")[0].status, 200)
        self.assertEqual(self.request("POST", "/mcp", "{bad")[0].status, 400)
        self.assertIn(b"-32600", self.request("POST", "/mcp", "[]")[1])
        self.assertIn(b"-32602", self.rpc("tools/call", {"name": "nope"})[1])
        self.assertIn(b"-32601", self.rpc("nope")[1])


if __name__ == "__main__":
    unittest.main()
