#!/usr/bin/env python3
"""Install the bundled Codex Skill into a local skills directory."""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path


SKILL_NAME = "revise-ieee-method-paper"


def default_skills_root() -> Path:
    codex_home = os.environ.get("CODEX_HOME")
    return (Path(codex_home) if codex_home else Path.home() / ".codex") / "skills"


def install(destination: Path, force: bool = False, dry_run: bool = False) -> Path:
    repository_root = Path(__file__).resolve().parents[1]
    source = repository_root / "skill" / SKILL_NAME
    target = destination.expanduser().resolve() / SKILL_NAME

    if not (source / "SKILL.md").is_file():
        raise FileNotFoundError(f"Bundled Skill not found: {source}")
    if target.exists() and not force:
        raise FileExistsError(
            f"Target already exists: {target}. Re-run with --force to replace it."
        )

    if dry_run:
        return target
    destination.mkdir(parents=True, exist_ok=True)
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(source, target)
    if not (target / "SKILL.md").is_file():
        raise RuntimeError(f"Installation validation failed: {target}")
    return target


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--destination",
        type=Path,
        default=default_skills_root(),
        help="Skills directory; defaults to $CODEX_HOME/skills or ~/.codex/skills.",
    )
    parser.add_argument("--force", action="store_true", help="Replace an existing installation.")
    parser.add_argument("--dry-run", action="store_true", help="Print the target without copying files.")
    args = parser.parse_args()

    try:
        target = install(args.destination, force=args.force, dry_run=args.dry_run)
    except (FileExistsError, FileNotFoundError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    prefix = "Would install" if args.dry_run else "Installed"
    print(f"{prefix} {SKILL_NAME} at {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
