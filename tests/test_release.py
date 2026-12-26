import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import install
from examples.evaluate import coverage


class Release(unittest.TestCase):
    def test_install(self):
        with tempfile.TemporaryDirectory(prefix="论文 demo ") as project:
            cmd = [sys.executable, str(ROOT / "install.py"), "--project", project]
            subprocess.run(cmd, check=True, capture_output=True)
            dest = Path(project) / ".agents/skills" / install.NAME
            files = {p.relative_to(dest).as_posix() for p in dest.rglob("*") if p.is_file()}
            self.assertEqual(files, set(install.FILES))
            for f in files:
                self.assertEqual((dest / f).read_bytes(), (install.SOURCE / f).read_bytes())
            (dest / "SKILL.md").write_bytes(b"local edit")
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertEqual((dest / "SKILL.md").read_bytes(), b"local edit")

    def test_references(self):
        body = (install.SOURCE / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(body.startswith("---\nname: " + install.NAME + "\n"))
        for f in install.FILES[2:]:
            self.assertIn("(" + f + ")", body)

    def test_fixture(self):
        with (ROOT / "examples/predictions.csv").open(encoding="utf-8") as f:
            rows = [{k: v if k == "site" else int(v) for k, v in row.items()}
                    for row in csv.DictReader(f)]
        hits = [r["lower"] <= r["observed"] <= r["upper"] for r in rows]
        self.assertEqual(sum(hits) / len(rows), .9)
        rates = []
        for site in ("A", "B"):
            group = [h for h, r in zip(hits, rows) if r["site"] == site]
            rates.append(sum(group) / len(group))
        self.assertEqual(rates, [.5, 1])
        self.assertEqual(sum(rates) / 2, .75)
        self.assertEqual(coverage(rows), .8)


if __name__ == "__main__":
    unittest.main()
