#!/usr/bin/env python3
"""Link canonical skills and optional global instructions without replacing existing paths."""

import argparse
import os
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]


def targets(home, skills_dir, instruction_targets):
    result = [
        (ROOT / "AGENTS.md", Path(target).expanduser())
        for target in instruction_targets
    ]
    result.extend(
        (path.parent, skills_dir / path.parent.name)
        for path in sorted((ROOT / "skills").glob("*/SKILL.md"))
    )
    return result


def install(pairs):
    for source, target in pairs:
        if not source.exists():
            raise ValueError("Missing source: " + str(source))
        if target.exists() or target.is_symlink():
            if not target.is_symlink() or target.resolve() != source.resolve():
                raise ValueError("Not replacing existing path: " + str(target))
    for source, target in pairs:
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.is_symlink():
            target.symlink_to(source, target_is_directory=source.is_dir())
        print(str(target) + " -> " + str(source))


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
        help="Optional target path to symlink AGENTS.md (can be passed multiple times)",
    )
    options = parser.parse_args()
    home = Path(os.environ.get("HOME") or Path.home())
    skills_dir = options.skills_dir.expanduser() if options.skills_dir else home / ".agents/skills"
    try:
        install(targets(home, skills_dir, options.instructions_target))
    except (OSError, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
