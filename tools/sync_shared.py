#!/usr/bin/env python3
"""Copy shared/ files into the skills that use them (ADR-0004).

    python tools/sync_shared.py          # write copies
    python tools/sync_shared.py --check  # exit 1 if any copy is missing or differs
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# skill -> shared files it ships with, copied to skills/<skill>/shared/<path>
USES = {
    "str-listing-writer": ["style-rules.md"],
    "str-compliance-check": ["disclaimer.md"],
    "str-market-research": ["str-math.md", "style-rules.md", "disclaimer.md", "scripts/score.py"],
    "str-deal-analyzer": ["str-math.md", "disclaimer.md", "scripts/score.py"],
}


def main():
    check = "--check" in sys.argv
    bad = []
    for skill, files in USES.items():
        skill_dir = ROOT / "skills" / skill
        if not skill_dir.is_dir():
            continue  # skill not built yet
        for rel in files:
            src, dst = ROOT / "shared" / rel, skill_dir / "shared" / rel
            if dst.exists() and dst.read_bytes() == src.read_bytes():
                continue
            if check:
                bad.append(str(dst.relative_to(ROOT)))
            else:
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(src.read_bytes())
                print(f"synced {dst.relative_to(ROOT)}")
    if bad:
        print("Out of sync with shared/ (run python tools/sync_shared.py):\n  " + "\n  ".join(bad))
        return 1
    print("shared/ in sync")
    return 0


if __name__ == "__main__":
    sys.exit(main())
