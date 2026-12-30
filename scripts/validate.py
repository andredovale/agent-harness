#!/usr/bin/env python3
"""Validate skill frontmatter, relative Markdown links, and installer dry-run."""

from pathlib import Path
import re
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def extract_description(frontmatter):
    lines = frontmatter.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("description:"):
            value = line.split(":", 1)[1].strip()
            if value in (">", ">-", "|", "|-"):
                block = []
                for next_line in lines[i + 1 :]:
                    if next_line.startswith((" ", "\t")):
                        block.append(next_line.strip())
                    else:
                        break
                return " ".join(part for part in block if part)
            return value
    return ""


def check_skills(errors):
    skill_files = sorted((ROOT / "skills").glob("*/SKILL.md"))
    if not skill_files:
        errors.append("No skills/*/SKILL.md files found.")
        return
    for path in skill_files:
        text = path.read_text(encoding="utf-8")
        match = FRONTMATTER_RE.match(text)
        if not match:
            errors.append(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
            continue
        fm = match.group(1)
        name_match = re.search(r"^name:\s*([^\s]+)\s*$", fm, re.MULTILINE)
        if not name_match:
            errors.append(f"{path.relative_to(ROOT)}: missing 'name' in frontmatter")
        elif name_match.group(1) != path.parent.name:
            errors.append(
                f"{path.relative_to(ROOT)}: name '{name_match.group(1)}' != directory '{path.parent.name}'"
            )
        if not extract_description(fm):
            errors.append(f"{path.relative_to(ROOT)}: missing or empty 'description' in frontmatter")


def check_links(errors):
    md_files = [ROOT / "README.md", ROOT / "AGENTS.md", *sorted((ROOT / "skills").rglob("*.md"))]
    for path in md_files:
        if not path.exists():
            continue
        text = FENCED_CODE_RE.sub("", path.read_text(encoding="utf-8"))
        for target in LINK_RE.findall(text):
            target = target.strip().split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"{path.relative_to(ROOT)}: broken link '{target}'")


def check_installer(errors):
    installer = [sys.executable, str(ROOT / "scripts/install.py")]
    with tempfile.TemporaryDirectory() as tmp:
        skills_dir = str(Path(tmp) / "skills")
        instructions_target = str(Path(tmp) / "AGENTS.md")
        args = ["--skills-dir", skills_dir, "--instructions-target", instructions_target]

        dry = subprocess.run([*installer, *args, "--dry-run"], capture_output=True, text=True)
        if dry.returncode != 0:
            errors.append(f"install.py --dry-run failed ({dry.returncode}): {dry.stderr.strip()}")
            return

        first = subprocess.run([*installer, *args], capture_output=True, text=True)
        if first.returncode != 0:
            errors.append(f"install.py copy failed ({first.returncode}): {first.stderr.strip()}")
            return

        if not (Path(instructions_target).is_file() and (Path(skills_dir) / "ai-safety-net" / "SKILL.md").is_file()):
            errors.append("install.py copy did not create expected target files")
            return

        refuse = subprocess.run([*installer, *args], capture_output=True, text=True)
        if refuse.returncode == 0:
            errors.append("install.py should refuse overwriting existing targets without --force")
            return

        forced = subprocess.run([*installer, *args, "--force"], capture_output=True, text=True)
        if forced.returncode != 0:
            errors.append(f"install.py --force failed ({forced.returncode}): {forced.stderr.strip()}")


def main():
    errors = []
    check_skills(errors)
    check_links(errors)
    check_installer(errors)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("OK: all skills, links, and installer checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
