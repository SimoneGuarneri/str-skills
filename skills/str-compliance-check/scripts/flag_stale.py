#!/usr/bin/env python3
"""Mark checklist lines whose `last verified: YYYY-MM` is more than 12 months old.

    python flag_stale.py checklist.md [--today YYYY-MM] > checked.md
    python flag_stale.py --self-test

Each stale line gets " ⚠ verify: last checked YYYY-MM" appended (shared/disclaimer.md).
Lines already flagged are left alone, so the script can run twice.
"""
import re
import sys
from datetime import date

PATTERN = re.compile(r"last verified:\s*(\d{4})-(\d{2})", re.I)
MAX_MONTHS = 12


def flag(text, year, month):
    out = []
    for line in text.splitlines():
        hits = PATTERN.findall(line)
        stale = [f"{y}-{m}" for y, m in hits if (year - int(y)) * 12 + month - int(m) > MAX_MONTHS]
        if stale and "⚠ verify" not in line:
            line += f" ⚠ verify: last checked {min(stale)}"
        out.append(line)
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def self_test():
    text = "a last verified: 2025-11\nb last verified: 2025-10\nc no date\n"
    got = flag(text, 2026, 11).splitlines()
    assert got[0] == "a last verified: 2025-11", got[0]  # exactly 12 months: still fresh
    assert got[1].endswith("⚠ verify: last checked 2025-10"), got[1]
    assert got[2] == "c no date"
    assert flag(flag(text, 2026, 11), 2026, 11) == flag(text, 2026, 11)  # idempotent
    print("flag_stale self-test: ok")


def main(argv):
    if "--self-test" in argv:
        self_test()
        return 0
    today = date.today()
    year, month = today.year, today.month
    if "--today" in argv:
        year, month = map(int, argv[argv.index("--today") + 1].split("-"))
    paths = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] != "--today")]
    text = open(paths[0], encoding="utf-8").read() if paths else sys.stdin.read()
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdout.write(flag(text, year, month))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
