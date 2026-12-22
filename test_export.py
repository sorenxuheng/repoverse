import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, "skills/repoverse/scripts")
from export import export, snapshot


class MapTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.git("init", "-q")
        self.write("def orbit(): pass")
        self.write("from engine import zoom\nclass Galaxy: pass\n# private-contents")

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=Tester", "-c", "user.email=test@example.org",
                        "-c", "commit.gpgsign=false", *args], cwd=self.root, check=True)

    def write(self, source):
        (self.root / "sky.py").write_text(source)
        self.git("add", "sky.py")
        self.git("commit", "-qm", "update")

    def test_committed_only(self):
        (self.root / "sky.py").write_text("class Untracked: pass")
        item = snapshot(self.root)["files"][0]
        self.assertEqual(item["symbols"], ["Galaxy"])
        self.assertEqual(item["imports"], ["engine"])

    def test_history_and_escape(self):
        out = self.root / "view.html"
        export(self.root, out, "</script><script>bad()", history=2)
        html = out.read_text(encoding="utf8")
        self.assertIn('"orbit"', html)
        self.assertNotIn("private-contents", html)
        self.assertNotIn("<script>bad()", html)
        with self.assertRaises(FileExistsError):
            export(self.root, out)

    def test_unknown_tour_stop(self):
        notes = self.root / "notes.json"
        notes.write_text(json.dumps({"ghost.py": "missing"}))
        with self.assertRaises(ValueError):
            export(self.root, self.root / "bad.html", tour=notes)


if __name__ == "__main__":
    unittest.main()
