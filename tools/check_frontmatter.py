#!/usr/bin/env python3
"""Check every skills/*/SKILL.md has valid frontmatter: name == folder, description present."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def frontmatter(text):
    m = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        return None
    return dict(re.findall(r"^(\w[\w-]*):\s*(.*)$", m.group(1), re.M))


def main():
    errors = []
    skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    for d in skills:
        f = d / "SKILL.md"
        if not f.exists():
            errors.append(f"{d.name}: no SKILL.md")
            continue
        fm = frontmatter(f.read_text(encoding="utf-8"))
        if fm is None:
            errors.append(f"{d.name}: no frontmatter block")
            continue
        if fm.get("name") != d.name:
            errors.append(f"{d.name}: name '{fm.get('name')}' must equal folder name")
        if not re.fullmatch(r"[a-z0-9-]{1,64}", fm.get("name", "")):
            errors.append(f"{d.name}: name must be lowercase-hyphen, max 64 chars")
        desc = fm.get("description", "").strip()
        if not desc:
            errors.append(f"{d.name}: description missing")
        elif len(desc) > 1024:
            errors.append(f"{d.name}: description {len(desc)} chars, max 1024")
    for e in errors:
        print(e)
    print(f"frontmatter: {len(skills)} skill(s), {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
