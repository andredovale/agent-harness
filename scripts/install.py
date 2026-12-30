#!/usr/bin/env python3
"""Copy canonical skills and optional global instructions without symlinks."""

import argparse
import os
from pathlib import Path
import shutil
import sys


ROOT = Path(__file__).resolve().parents[1]


def targets(skills_dir, instruction_targets):
    result = [
        (ROOT / "AGENTS.md", Path(target).expanduser())
        for target in instruction_targets
    ]
    result.extend(
        (path.parent, skills_dir / path.parent.name)
        for path in sorted((ROOT / "skills").glob("*/SKILL.md"))
    )
    return result


def install(pairs, force=False, dry_run=False):
    for source, target in pairs:
        if not source.exists():
            raise ValueError("Missing source: " + str(source))
        if (target.exists() or target.is_symlink()) and not force:
            raise ValueError("Target already exists (use --force to overwrite): " + str(target))

    for source, target in pairs:
        action = "would copy" if dry_run else "copied"
        print(f"{action}: {source} -> {target}")
        if dry_run:
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.is_symlink() or target.is_file():
            target.unlink()
        elif target.is_dir():
            shutil.rmtree(target)
        if source.is_dir():
            shutil.copytree(source, target)
        else:
            shutil.copy2(source, target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--skills-dir",
        type=Path,
        default=None,
        help="Destination directory for shared skills (default: ~/.agents/skills)",
    )
    parser.add_argument(
        "--instructions-target",
        action="append",
        default=[],
        help="Optional target path to copy AGENTS.md (can be passed multiple times)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing target files or skill directories",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show planned copies without modifying the filesystem",
    )
    options = parser.parse_args()
    home = Path(os.environ.get("HOME") or Path.home())
    skills_dir = options.skills_dir.expanduser() if options.skills_dir else home / ".agents/skills"
    try:
        install(targets(skills_dir, options.instructions_target), force=options.force, dry_run=options.dry_run)
    except (OSError, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
