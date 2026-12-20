"""Check the packaged artifact rather than relying only on the development tree."""
import hashlib
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from package import FILES, SKILL, build  # noqa: E402


class DistributionTests(unittest.TestCase):
    def test_runtime_files_are_accounted_for(self):
        actual = {file.relative_to(SKILL).as_posix() for file in SKILL.rglob("*")
                  if file.is_file() and "__pycache__" not in file.parts}
        self.assertEqual(actual, set(FILES))
        self.assertEqual((ROOT / "LICENSE").read_bytes(), (SKILL / "LICENSE").read_bytes())

    def test_markdown_links_and_portability(self):
        docs = [*ROOT.glob("*.md"), *SKILL.rglob("*.md"), *(ROOT / "examples").glob("*.md")]
        for doc in docs:
            local = doc.is_relative_to(SKILL)
            base = SKILL if local else ROOT
            text = doc.read_text(encoding="utf-8")
            self.assertNotIn("\ufffd", text)
            for link in re.findall(r"\[[^\]\n]*\]\(([^)]+)\)", text):
                if link.startswith(("https://", "#")):
                    continue
                with self.subTest(doc=doc.name, link=link):
                    self.assertNotIn("\\", link)
                    target = (doc.parent / link.split("#")[0]).resolve()
                    self.assertTrue(target.is_relative_to(base.resolve()))
                    self.assertTrue(target.exists())
                    self.assertIn(target.name, {p.name for p in target.parent.iterdir()})

    def test_every_reference_is_reachable_from_skill(self):
        seen, pending = set(), [SKILL / "SKILL.md"]
        while pending:
            doc = pending.pop().resolve()
            if doc in seen:
                continue
            seen.add(doc)
            for link in re.findall(r"\[[^\]\n]*\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if not link.startswith(("https://", "#")) and link.endswith(".md"):
                    pending.append(doc.parent / link)
        self.assertEqual(seen, {p.resolve() for p in SKILL.rglob("*.md")})

    def test_archive_and_clean_install(self):
        with tempfile.TemporaryDirectory() as scratch:
            work = Path(scratch)
            first = build(work / "1")
            second = build(work / "2")
            self.assertEqual(first.read_bytes(), second.read_bytes())
            digest = hashlib.sha256(first.read_bytes()).hexdigest()
            self.assertEqual((first.parent / "SHA256SUMS.txt").read_text().strip(),
                             f"{digest}  {first.name}")
            with zipfile.ZipFile(first) as package:
                self.assertIsNone(package.testzip())
                self.assertEqual(package.namelist(), ["reai-shot/" + p for p in FILES])
                for name in FILES:
                    self.assertEqual(package.read("reai-shot/" + name).decode("utf-8"),
                                     (SKILL / name).read_text(encoding="utf-8"))
                package.extractall(work / "安装测试")
            cli = work / "安装测试" / "reai-shot" / "scripts" / "check_prompt.py"
            example = ROOT / "examples" / "bell-kling-45.txt"
            run = subprocess.run([sys.executable, "-I", "-X", "utf8", str(cli),
                                  str(example), "--model", "kling", "--seconds", "36",
                                  "--one-take", "--line", "还在这儿。", "--no-refs"],
                                 capture_output=True, cwd=work)
            self.assertEqual(run.returncode, 0, run.stderr.decode("utf-8"))


if __name__ == "__main__":
    unittest.main()
