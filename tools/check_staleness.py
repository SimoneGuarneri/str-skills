#!/usr/bin/env python3
"""Fail on any `last verified: YYYY-MM` under skills/ older than 12 months.

    python tools/check_staleness.py [--self-test]
"""
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATTERN = re.compile(r"last verified:\s*(\d{4})-(\d{2})", re.I)
MAX_MONTHS = 12


def months_old(year, month, today):
    return (today.year - year) * 12 + today.month - month


def stale_lines(text, today):
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        for y, m in PATTERN.findall(line):
            if months_old(int(y), int(m), today) > MAX_MONTHS:
                out.append((n, f"{y}-{m}"))
    return out


def self_test():
    t = date(2026, 11, 25)
    assert months_old(2025, 11, t) == 12 and months_old(2025, 10, t) == 13
    assert stale_lines("ok last verified: 2025-11\nold Last Verified: 2025-10", t) == [(2, "2025-10")]
    print("check_staleness self-test: ok")


def main():
    if "--self-test" in sys.argv:
        self_test()
        return 0
    today, found = date.today(), []
    for f in sorted((ROOT / "skills").rglob("*.md")):
        for n, ym in stale_lines(f.read_text(encoding="utf-8"), today):
            found.append(f"{f.relative_to(ROOT)}:{n}: last verified {ym}")
    for s in found:
        print(s)
    print(f"staleness: {len(found)} rule(s) older than {MAX_MONTHS} months")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
