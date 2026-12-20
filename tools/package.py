"""Build a reproducible, single-skill ZIP from an explicit allowlist."""
import hashlib
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "reai-shot"
FILES = (
    "LICENSE",
    "NOTICE.md",
    "SKILL.md",
    "agents/openai.yaml",
    "references/checks.md",
    "references/continuity.md",
    "references/direction.md",
    "references/happywan.md",
    "references/kling-45.md",
    "references/pixverse-v7.md",
    "references/seedance-26.md",
    "scripts/check_prompt.py",
)


def build(folder):
    version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$',
                        (SKILL / "SKILL.md").read_text(encoding="utf-8"), re.M)
    if not version:
        raise ValueError("Expected a semantic version in SKILL.md")
    folder.mkdir(parents=True, exist_ok=True)
    archive = folder / f"reai-shot-v{version[1]}.zip"
    with zipfile.ZipFile(archive, "w") as out:
        for name in FILES:
            source = SKILL / name
            if source.is_symlink() or not source.resolve().is_relative_to(SKILL.resolve()):
                raise ValueError(f"Invalid package path: {name}")
            item = zipfile.ZipInfo("reai-shot/" + name, (2026, 12, 20, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            # Pin newlines and store bytes to avoid compressor version differences.
            content = source.read_text(encoding="utf-8").encode("utf-8")
            out.writestr(item, content, compress_type=zipfile.ZIP_STORED)
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    (folder / "SHA256SUMS.txt").write_bytes(f"{digest}  {archive.name}\n".encode("ascii"))
    return archive


if __name__ == "__main__":
    print(build(ROOT / "dist"))
