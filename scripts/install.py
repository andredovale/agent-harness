#!/usr/bin/env python3
"""Link canonical guidance without replacing occupied paths or native settings."""

import argparse
import os
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]


def targets(home, config, tool):
    instructions = {
        "opencode": config / "opencode/AGENTS.md",
        "codex": home / ".codex/AGENTS.md",
        "copilot": home / ".copilot/copilot-instructions.md",
    }
    tools = instructions if tool == "all" else (tool,)
    result = [(ROOT / "AGENTS.md", instructions[name]) for name in tools]
    result.extend((path.parent, home / ".agents/skills" / path.parent.name) for path in sorted((ROOT / "skills").glob("*/SKILL.md")))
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
    parser.add_argument("--tool", choices=("opencode", "codex", "copilot", "all"), default="opencode")
    options = parser.parse_args()
    home = Path(os.environ["HOME"])
    config = Path(os.environ.get("XDG_CONFIG_HOME", str(home / ".config")))
    try:
        install(targets(home, config, options.tool))
    except (OSError, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
