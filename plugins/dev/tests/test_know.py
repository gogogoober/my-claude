import os
import subprocess
import tempfile
import unittest
from pathlib import Path

KNOW = Path(__file__).resolve().parent.parent / "bin" / "know"


class KnowTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name) / "home"
        self.repo = Path(temp.name) / "shop"
        self.repo.mkdir()
        self.git("init", "-q", "-b", "main")
        self.git("remote", "add", "origin", "git@github.com:sam/shop.git")

    def git(self, *args):
        identity = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
        subprocess.run(["git", *identity, *args], cwd=self.repo, check=True, capture_output=True)

    def know(self, *args, text=""):
        env = {**os.environ, "KNOW_HOME": str(self.home)}
        return subprocess.run([str(KNOW), *args], cwd=self.repo, env=env, input=text,
                              capture_output=True, text=True)

    def commit(self, name, text):
        (self.repo / name).write_text(text)
        self.git("add", name)
        self.git("commit", "-q", "-m", name)

    def test_set_replaces_one_section_and_keeps_the_rest(self):
        self.know("set", "ship", "Facts", text="base: main")
        self.know("set", "ship", "Steps", text="### prod\n./deploy.sh")
        self.know("set", "ship", "facts", text="base: trunk")
        out = self.know("get", "ship").stdout
        self.assertIn("base: trunk", out)
        self.assertNotIn("base: main", out)
        self.assertIn("./deploy.sh", out)
        self.assertTrue((self.home / "sam__shop" / "ship.md").is_file())

    def test_private_section_overrides_the_shared_one(self):
        self.know("set", "ship", "Facts", "--repo", text="shared fact")
        self.know("set", "ship", "Steps", "--repo", text="shared step")
        self.know("set", "ship", "Steps", text="my step")
        out = self.know("get", "ship").stdout
        self.assertIn("shared fact", out)
        self.assertIn("my step", out)
        self.assertNotIn("shared step", out)

    def test_get_one_section(self):
        self.know("set", "ship", "Facts", text="a fact")
        self.know("set", "ship", "Steps", text="```\n## not a heading\n```")
        self.assertEqual(self.know("get", "ship", "steps").stdout,
                         "## Steps\n```\n## not a heading\n```\n")

    def test_refused_input(self):
        cases = [
            (("get", "ship"), "", "nothing saved"),
            (("set", "../x", "Facts"), "a", "tag must be"),
            (("set", "ship", "Facts"), "  \n", "nothing on stdin"),
            (("set", "ship", "Facts"), "a\n## Other\nb", "another '## ' heading"),
        ]
        for args, text, message in cases:
            with self.subTest(args=args, text=text):
                done = self.know(*args, text=text)
                self.assertNotEqual(done.returncode, 0)
                self.assertIn(message, done.stderr)

    def test_check_goes_stale_when_a_source_changes(self):
        self.commit("deploy.sh", "cp a b")
        self.know("set", "ship", "Facts", text="a fact")
        self.assertIn("UNCHECKED", self.know("check", "ship").stdout)
        self.know("sources", "ship", "deploy.sh", "--scan", "ci/*")
        self.assertIn("FRESH", self.know("check", "ship").stdout)
        self.commit("deploy.sh", "cp a c")
        (self.repo / "ci").mkdir()
        self.commit("ci/release.yml", "on: push")
        done = self.know("check", "ship")
        self.assertEqual(done.returncode, 1)
        self.assertIn("CHANGED deploy.sh", done.stdout)
        self.assertIn("NEW ci/release.yml", done.stdout)


if __name__ == "__main__":
    unittest.main()
