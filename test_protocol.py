# Created and owned by Shoukhin.
import unittest,sys,json,subprocess
from pathlib import Path
try:from mcp import Client
except ImportError:Client=None
P=Path(__file__).parent
@unittest.skipIf(Client is None,"SDK unavailable")
class ProtocolTests(unittest.IsolatedAsyncioTestCase):
    async def test_actual_discovery(self):
        from server import inspect_server
        r=await inspect_server(P/"fixture_server.py",[],15)
        self.assertEqual(r["tool_count"],1);self.assertEqual(r["tools"][0]["name"],"demo_status");self.assertTrue(r["tools"][0]["declared_read_only"])
    async def test_missing_server(self):
        from server import inspect_server
        with self.assertRaises(OSError):await inspect_server(P/"not-present.py",[],15)
    def test_cli(self):
        r=subprocess.run([sys.executable,"-B",str(P/"server.py"),str(P/"fixture_server.py")],capture_output=True,text=True,timeout=25,check=True)
        self.assertEqual(json.loads(r.stdout)["tool_count"],1)
