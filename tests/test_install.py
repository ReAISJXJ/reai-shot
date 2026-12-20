"""Installation, upgrade, rollback and release consistency tests."""
import contextlib
import io
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import install  # noqa: E402
from package import FILES, SKILL, build  # noqa: E402


class InstallTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "安装 校验"
        self.dest = self.root / "skills"
        self.skill = self.dest / "reai-shot"

    def run_cli(self, *args, expected=0):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", "-B", str(ROOT / "tools/install.py"),
             "--dest", str(self.dest), *args], capture_output=True,
            encoding="utf-8", cwd=self.root.parent)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result

    def test_read_only_then_install_and_check_all_files(self):
        self.run_cli("--check", expected=1)
        self.assertFalse(self.dest.exists())
        self.run_cli()
        self.run_cli("--check")
        for file in FILES:
            self.assertEqual((self.skill / file).read_bytes(), (SKILL / file).read_bytes())
        guide = self.skill / "references/happywan.md"
        guide.unlink()
        before = self.run_cli("--check", expected=1)
        self.assertIn("references/happywan.md", before.stderr)
        self.assertFalse(guide.exists())

    def test_upgrade_backs_up_only_this_skill_and_is_idempotent(self):
        self.run_cli()
        neighbor = self.dest / "other"
        neighbor.mkdir()
        (neighbor / "SKILL.md").write_bytes(b"keep")
        (self.root / "AGENTS.md").write_bytes(b"keep too")
        entry = self.skill / "SKILL.md"
        custom = entry.read_bytes() + b"\ncustom\n"
        entry.write_bytes(custom)
        (self.skill / "personal.txt").write_bytes(b"memo")
        self.run_cli(expected=1)
        self.assertEqual(entry.read_bytes(), custom)
        self.run_cli("--update")
        self.run_cli("--update")
        self.run_cli("--check")
        backups = list(self.root.glob("reai-shot-backup-*/reai-shot"))
        self.assertEqual(len(backups), 1)
        self.assertEqual((backups[0] / "SKILL.md").read_bytes(), custom)
        self.assertEqual((backups[0] / "personal.txt").read_bytes(), b"memo")
        self.assertEqual((neighbor / "SKILL.md").read_bytes(), b"keep")
        self.assertEqual((self.root / "AGENTS.md").read_bytes(), b"keep too")
        self.assertEqual({p.name for p in self.dest.iterdir()}, {"reai-shot", "other"})

    def test_wrong_destination_or_unrelated_project_is_preserved(self):
        self.skill.mkdir(parents=True)
        entry = self.skill / "SKILL.md"
        entry.write_bytes(b"---\nname: unrelated\n---\n")
        self.run_cli("--update", expected=2)
        self.assertEqual(entry.read_bytes(), b"---\nname: unrelated\n---\n")
        self.dest = self.skill
        self.run_cli(expected=2)
        self.assertFalse((self.skill / "reai-shot").exists())

    def test_rolls_back_failed_replacement(self):
        self.run_cli()
        entry = self.skill / "SKILL.md"
        edited = entry.read_bytes() + b"\nnotes\n"
        entry.write_bytes(edited)
        original = Path.rename

        def fail_staged_move(src, dst):
            if src.name == "payload":
                raise OSError("simulated interruption")
            return original(src, dst)

        with patch.object(Path, "rename", fail_staged_move), contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(OSError, "simulated"):
                install.install(self.dest, update=True)
        self.assertEqual(entry.read_bytes(), edited)

    def test_version_and_distribution_agree(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', skill, re.M)[1]
        self.assertIn(f'v{version}', skill)
        self.assertIn(f'version: "{version}"', (ROOT / 'CITATION.cff').read_text(encoding="utf-8"))
        archive = build(self.root / "dist")
        self.assertEqual(archive.name, f'reai-shot-v{version}.zip')
        self.assertIn("references/happywan.md", FILES)
        for file in ("README.md", "README.en.md"):
            doc = (ROOT / file).read_text(encoding="utf-8")
            self.assertIn(f"v{version}", doc)
            self.assertIn("Reai_qj", doc)
            self.assertIn(f"releases/download/v{version}/{archive.name}", doc)
            self.assertIn("skills/reai-shot/references/happywan.md", doc)
            self.assertNotIn("examples/", doc)


if __name__ == "__main__":
    unittest.main()
