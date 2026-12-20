#!/usr/bin/env python3
"""Install or compare one ReAI Shot directory from a repository checkout."""
import argparse
import os
from pathlib import Path
import re
import stat
import sys
import tempfile

if __package__:
    from .package import FILES, SKILL
else:
    from package import FILES, SKILL


def is_link(path):
    """Cover Windows junctions as well as symbolic links on Python 3.10+."""
    return path.is_symlink() or bool(
        getattr(path.lstat(), "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


def read_source():
    files = {}
    for relative in FILES:
        src = SKILL / relative
        if is_link(src) or not src.resolve().is_relative_to(SKILL.resolve()):
            raise ValueError(f"Invalid source file: {relative}")
        files[relative] = src.read_bytes()
    return files


def diff(target, files):
    problems = []
    for relative, expected in files.items():
        file = target / relative
        if not file.is_file():
            problems.append(f"Missing: {relative}")
        elif file.read_bytes() != expected:
            problems.append(f"Changed: {relative}")
    return problems


def install(dest, *, update=False, check=False):
    """Verify the selected source before replacing a single named directory."""
    root = Path(dest).expanduser().resolve()
    if root.name.casefold() == SKILL.name or (root / "SKILL.md").exists():
        raise ValueError("--dest must be the parent skills directory.")
    target = root / SKILL.name
    if target.is_symlink() or (target.exists() and is_link(target)):
        raise ValueError(f"Managed link at {target}. Use its original installer.")
    if target.exists() and not target.is_dir():
        raise ValueError(f"Not a directory: {target}")
    if target.resolve().is_relative_to(SKILL.resolve()) or SKILL.resolve().is_relative_to(target):
        raise ValueError("Choose a destination outside the skill source.")
    files = read_source()
    metadata = files["SKILL.md"].decode("utf-8-sig")
    version = re.search(r'^  version: "(\d+\.\d+\.\d+)"\s*$', metadata, re.M)
    if not version or not re.search(r"^name: reai-shot\s*$", metadata, re.M):
        raise ValueError("Invalid source identity or version")
    label = f"reai-shot v{version[1]}"
    for relative in FILES:
        part = target
        for item in Path(relative).parts:
            part = part / item
            if part.is_symlink() or (part.exists() and is_link(part)):
                raise ValueError(f"Linked path inside the destination: {part}")
    changes = diff(target, files)
    if not changes:
        print(f"OK {label} | {len(files)}/{len(files)} | {target}")
        return 0
    if check or (target.exists() and not update):
        print(f"Expected {label} at {target}", file=sys.stderr)
        print(*changes, sep="\n", file=sys.stderr)
        if not check:
            print("Existing installation preserved. Use --update to back it up and upgrade.",
                  file=sys.stderr)
        return 1

    if target.exists():
        entry = target / "SKILL.md"
        if not (entry.is_file() and re.search(r"^name: reai-shot\s*$",
                                              entry.read_text(encoding="utf-8-sig"), re.M)):
            raise ValueError("Unrecognized existing directory. No files were replaced.")
    root.mkdir(parents=True, exist_ok=True)
    backup = None
    with tempfile.TemporaryDirectory(prefix=".reai-stage-", dir=root) as temp:
        staged = Path(temp) / "payload"
        for relative, data in files.items():
            file = staged / relative
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(data)
        if diff(staged, files):
            raise OSError("Staged file verification failed")
        if target.exists():
            if not update:
                raise FileExistsError(target)
            backup = Path(tempfile.mkdtemp(prefix="reai-shot-backup-", dir=root.parent)) / SKILL.name
            target.rename(backup)
            print(f"Backup: {backup}")
        moved = False
        try:
            staged.rename(target)
            moved = True
            if diff(target, files):
                raise OSError("Installation verification failed")
        except OSError:
            if moved:
                target.rename(staged)
            if backup and not os.path.lexists(target):
                backup.rename(target)
            raise
    print(f"OK {label} | {len(files)}/{len(files)} | {target}")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, required=True, help="Parent directory for skills")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--update", action="store_true", help="Back up and replace a changed skill")
    mode.add_argument("--check", action="store_true", help="Check required files without installing")
    args = parser.parse_args()
    try:
        return install(args.dest, check=args.check, update=args.update)
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
