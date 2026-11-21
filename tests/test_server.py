import json, os, sys, threading, unittest, urllib.request, urllib.error
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))
import server


class Tests(unittest.TestCase):
    def test_axial_modes(self):
        m = server.room_modes(5.0, 4.0, 2)
        self.assertEqual((m[0]["nx"], m[0]["ny"], m[0]["hz"]), (1, 0, 34.3))
        self.assertEqual((m[1]["nx"], m[1]["ny"], m[1]["hz"]), (0, 1, 42.9))

    def test_bad_input(self):
        for bad in ({"length_m": 5}, {"length_m": "x", "width_m": 4}, {"length_m": 5, "width_m": 99},
                    {"length_m": True, "width_m": 4}):
            with self.assertRaises(ValueError):
                server.run_tool(bad)

    def _post(self, port, payload):
        req = urllib.request.Request(f"http://127.0.0.1:{port}/agent-tools",
                                     json.dumps(payload).encode(), method="POST")
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, json.load(r)
        except urllib.error.HTTPError as e:
            return e.code, json.load(e)

    def test_http(self):
        srv = server.Server(("127.0.0.1", 0), server.Handler)
        port = srv.server_address[1]
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        good = {"tool": server.TOOL, "arguments": {"length_m": 5, "width_m": 4, "count": 3}}
        try:
            server.verify_proxy_request = lambda *a, **k: False
            self.assertEqual(self._post(port, good)[0], 401)
            server.verify_proxy_request = lambda *a, **k: True
            code, out = self._post(port, good)
            self.assertEqual((code, len(out["modes"])), (200, 3))
            self.assertEqual(self._post(port, {"tool": "x", "arguments": {}})[0], 404)
            self.assertEqual(self._post(port, {"tool": server.TOOL, "arguments": {}})[0], 400)
        finally:
            srv.shutdown()


if __name__ == "__main__":
    unittest.main()
