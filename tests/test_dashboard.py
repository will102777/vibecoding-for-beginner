import http.client
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"skills/vibecoding-for-beginner/scripts"))
import dashboard as dash


class Dashboard(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.map=Path(tmp.name)/"road.json"
        self.mem=Path(tmp.name)/"memory.json"
        for path,source in [(self.map,"STATUS.json"),(self.mem,"STATUS-memory.json")]:
            path.write_bytes((ROOT/source).read_bytes())
        self.httpd,self.route=dash.server(self.map,self.mem)
        thread=threading.Thread(target=self.httpd.serve_forever,args=(0.02,),daemon=True)
        thread.start()
        self.addCleanup(self.httpd.server_close)
        self.addCleanup(self.httpd.shutdown)

    def get(self, path=None, status=200, host=None):
        con=http.client.HTTPConnection(*self.httpd.server_address,timeout=4)
        try:
            con.request("GET",path or self.route+"/data", headers={"Host":host} if host else {})
            r=con.getresponse()
            self.assertEqual(r.status,status)
            self.assertEqual(r.getheader("Cache-Control"),"no-store")
            return r.read().decode()
        finally:
            con.close()

    def test_local_only(self):
        self.assertEqual(self.httpd.server_address[0],"127.0.0.1")
        self.assertIn("data-live",self.get(self.route))
        self.get("/STATUS-memory.json",404)
        self.get(self.route+"/data",403,"elsewhere.invalid")

    def test_updates(self):
        data=json.loads(self.map.read_bytes())
        data["version"]="fresh-123"
        self.assertNotIn("fresh-123", self.get())
        self.map.write_text(json.dumps(data))
        self.assertIn("fresh-123",self.get())

    def test_memory_reopens(self):
        data=json.loads(self.mem.read_bytes())
        key=json.loads(self.map.read_bytes())["current"]
        self.assertNotIn(key,data["pending"])
        data["pending"].append(key)
        self.mem.write_text(json.dumps(data))
        self.assertIn("Current task unverified", self.get())

    def test_recovery(self):
        before=self.get()
        old=self.mem.read_bytes()
        for bad in (b"{",b"null",b'{"x":1,"x":2}'):
            self.mem.write_bytes(bad)
            self.get(status=503)
        self.mem.write_bytes(old)
        self.assertEqual(before,self.get())

    def test_missing(self):
        self.map.unlink()
        self.assertEqual(self.get(status=503),"{}")

    def test_escaping(self):
        data=json.loads(self.map.read_bytes())
        data["version"]="<script>bad()</script>"
        self.map.write_text(json.dumps(data))
        result=json.loads(self.get())["pages"]
        self.assertNotIn("<script>",result)
        self.assertIn("&lt;script&gt;",result)

    def test_no_snapshot_leak(self):
        data=json.loads(self.mem.read_bytes())
        data["actual"]["P0"]="private-123"
        self.mem.write_text(json.dumps(data))
        result=self.get()
        self.assertNotIn("private-123",result)
        self.assertIn("Project",result)

    def test_export(self):
        out=self.map.with_suffix(".html")
        cmd=[sys.executable,"-B",dash.__file__,self.map,"--snapshot",self.mem,"--out",out]
        subprocess.run(cmd,check=True)
        before=out.read_bytes()
        self.assertIn(b'data-live="no"',before)
        self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)
        self.assertEqual(before,out.read_bytes())
