"""Runs the installer against a temporary folder, never the real ~/.claude."""
import json
import plistlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
import install


class InstallTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name).resolve() / "claude"

    def run_install(self, *flags):
        return subprocess.run([sys.executable, str(REPO / "install.py"), "--claude-home", str(self.home), *flags],
                              capture_output=True, text=True)

    def snapshot(self):
        return {p: p.read_bytes() for p in self.home.rglob("*") if p.is_file()}

    def test_dry_run_writes_nothing(self):
        self.assertEqual(self.run_install("--dry-run").returncode, 0)
        self.assertFalse(self.home.exists())

    def test_keeps_existing_setup_and_runs_twice(self):
        (self.home / "agents").mkdir(parents=True)
        (self.home / "CLAUDE.md").write_text("my own rule\n", encoding="utf-8")
        (self.home / "agents/scout.md").write_text("my scout", encoding="utf-8")
        (self.home / "settings.json").write_text(json.dumps(
            {"env": {"ANTHROPIC_BASE_URL": "https://example.test"}, "hooks": {"Stop": [{"hooks": []}]}}), encoding="utf-8")
        self.assertEqual(self.run_install().returncode, 0)
        text = (self.home / "CLAUDE.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("my own rule"))
        self.assertIn(REPO.as_posix() + "/rules/planning.md", text)
        self.assertEqual((self.home / "agents/scout.md").read_text(encoding="utf-8"), "my scout")
        settings = json.loads((self.home / "settings.json").read_text(encoding="utf-8"))
        self.assertEqual(settings["env"], {"ANTHROPIC_BASE_URL": "https://example.test"})
        self.assertEqual(settings["autoMemoryDirectory"], REPO.as_posix() + "/wiki/memories")
        self.assertEqual(set(settings["hooks"]), {"Stop", "SessionStart", "PreToolUse"})
        for path in self.home.rglob("*"):
            if path.is_file():
                self.assertNotIn("{{BRAIN}}", path.read_text(encoding="utf-8"), path)
        before = self.snapshot()
        self.assertEqual(self.run_install().returncode, 0)
        self.assertEqual(self.snapshot(), before)

    def test_separate_memory_undoes_and_is_remembered(self):
        def state():
            settings = json.loads((self.home / "settings.json").read_text(encoding="utf-8"))
            return "autoMemoryDirectory" in settings, "Separate memory is on" in (self.home / "CLAUDE.md").read_text(encoding="utf-8")
        for flags, expected in (((), (True, False)), (("--separate-memory",), (False, True)),
                                ((), (False, True)), (("--shared-memory",), (True, False))):
            self.assertEqual(self.run_install(*flags).returncode, 0)
            self.assertEqual(state(), expected, flags)

    def test_separate_memory_keeps_your_own_folder(self):
        self.home.mkdir()
        (self.home / "settings.json").write_text('{"autoMemoryDirectory": "/mine"}', encoding="utf-8")
        self.assertEqual(self.run_install("--separate-memory").returncode, 0)
        self.assertEqual(json.loads((self.home / "settings.json").read_text(encoding="utf-8"))["autoMemoryDirectory"], "/mine")

    def test_force_backs_up_outside_the_skill_folder(self):
        skill = self.home / "skills/plan-first/SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_text("mine", encoding="utf-8")
        self.assertEqual(self.run_install("--force").returncode, 0)
        self.assertIn("Plan first", skill.read_text(encoding="utf-8"))
        saved = list((self.home / "second-brain-backups").rglob("SKILL.md"))
        self.assertEqual([p.read_text(encoding="utf-8") for p in saved], ["mine"])

    def test_broken_settings_are_left_alone(self):
        self.home.mkdir()
        (self.home / "settings.json").write_text("{broken", encoding="utf-8")
        self.assertNotEqual(self.run_install().returncode, 0)
        self.assertEqual((self.home / "settings.json").read_text(encoding="utf-8"), "{broken")

    def test_service_files(self):
        path, text, _ = install.service_file("Darwin", self.home, "100.64.0.1", 8765)
        self.assertEqual(plistlib.loads(text.encode())["EnvironmentVariables"]["BRAIN_HOST"], "100.64.0.1")
        path, text, _ = install.service_file("Linux", self.home, "100.64.0.1", 8765)
        self.assertIn('"BRAIN_HOST=100.64.0.1"', text)
        self.assertIsNone(install.service_file("Windows", self.home, "127.0.0.1", 8765))


if __name__ == "__main__":
    unittest.main()
