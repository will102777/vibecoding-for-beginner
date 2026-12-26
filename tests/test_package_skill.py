from io import BytesIO
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT / "engineering"))
import package_skill as pack


class Package(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.tmp = Path(temp.name)

    def test_reviewed_inventory(self):
        names = pack.MANIFEST.read_text(encoding="utf8").splitlines()
        expected = {p.relative_to(pack.SOURCE).as_posix() for p in pack.SOURCE.rglob("*")
                    if p.is_file() and "__pycache__" not in p.parts and not p.name.startswith(".")}
        self.assertEqual(set(names), expected)

    def test_private_extra_not_bundled(self):
        src = self.tmp/"demo"
        for name in pack.REQUIRED:
            file=src/name
            file.parent.mkdir(parents=True,exist_ok=True)
            file.write_bytes(b"line"+bytes([13,10]))
        manifest=self.tmp/"files"
        manifest.write_text(chr(10).join(sorted(pack.REQUIRED)))
        initial=pack.build(src,manifest)
        (src/"private.notes").write_text("excluded")
        self.assertEqual(initial,pack.build(src,manifest))
        with ZipFile(BytesIO(initial)) as z:
            self.assertEqual(z.read("demo/LICENSE"),b"line"+bytes([10]))
            self.assertEqual(len(z.namelist()),len(pack.REQUIRED))

    def test_invalid_inventory(self):
        manifest=self.tmp/"files"
        for path in ("../outside",".env","C:/x","skill.md","SKILL.md","missing"):
            manifest.write_text(chr(10).join([*sorted(pack.REQUIRED),path]))
            with self.assertRaises(ValueError):
                pack.build(pack.SOURCE,manifest)
        manifest.write_text("SKILL.md")
        with self.assertRaises(ValueError):
            pack.build(pack.SOURCE,manifest)

    def test_no_overwrite(self):
        out=self.tmp/"mine.zip"
        out.write_bytes(b"old")
        with self.assertRaises(FileExistsError):
            pack.save(out,b"new")
        self.assertEqual(out.read_bytes(),b"old")

    def test_bilingual_cli_and_drift(self):
        out=self.tmp/"release.zip"
        base=[sys.executable,"-B",pack.__file__]
        subprocess.run(base+["--out",out],capture_output=True,check=True)
        for lang in ("zh-Hant","en"):
            rc=subprocess.run(base+["--verify",out,"--lang",lang],capture_output=True)
            self.assertEqual(rc.returncode,0,rc.stderr)
        out.write_bytes(out.read_bytes()+b"x")
        rc=subprocess.run(base+["--verify",out],capture_output=True)
        self.assertNotEqual(rc.returncode,0)

    def test_extract_and_use(self):
        with ZipFile(BytesIO(pack.build())) as z:
            self.assertIsNone(z.testzip())
            z.extractall(self.tmp)
        folder=self.tmp/pack.SOURCE.name
        for lang in ("zh-Hant","en"):
            r=subprocess.check_output([sys.executable,"-B","scripts/progress.py","assets/roadmap.json",
                "--lang",lang,"--brief"],cwd=folder)
            self.assertIn("Roadmap only" if lang=="en" else "僅依進度表",r.decode("utf8"))
