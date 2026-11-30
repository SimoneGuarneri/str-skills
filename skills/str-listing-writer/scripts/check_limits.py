#!/usr/bin/env python3
"""Check listing fields against their character limits, and flag sibling listings that read as copies.

    python check_limits.py candidates.json
    python check_limits.py --self-test

candidates.json:
{
  "items": [
    {"label": "EN description", "text": "...", "limit": 500},
    {"label": "Title 1", "text": "Terrace • Wi-Fi • Trastevere", "limit": 50},
    {"listing": "Unit A", "label": "Unit A - EN description", "text": "...", "limit": 500}
  ]
}

"limit" may be omitted (field has no limit: length is still printed).
"listing" is optional, for multi-unit properties: output is grouped per listing and
same-field texts of different listings are compared. The field name is the part of the
label after the last " - " (so "Unit A - EN description" and "Unit B - EN description" match).
Exit code: 0 all within limits, 1 something OVER, 2 bad input.
"""
import json
import sys
from difflib import SequenceMatcher

# Sibling texts at or above this similarity read as duplicates on the platform.
SIMILARITY_WARN = 0.80


def length(text):
    # shortcut: counts Unicode code points; an emoji may count as 2 on the platform (UTF-16). Keep emoji out of limited fields.
    return len(text)


def check(items):
    """Return (rows, any_over). Each row: label, length, limit, status, listing, text."""
    rows, any_over = [], False
    for it in items:
        text, limit = it.get("text", ""), it.get("limit")
        n = length(text)
        status = "-" if limit is None else ("OVER" if n > limit else "OK")
        any_over |= status == "OVER"
        rows.append((it.get("label", "(unlabelled)"), n, limit, status, it.get("listing"), text))
    return rows, any_over


def field_of(label):
    return label.rsplit(" - ", 1)[-1].strip().lower()


def duplicates(rows):
    """Pairs of different listings whose same field is near-identical: (listing a, listing b, field, %)."""
    out = []
    for i, a in enumerate(rows):
        for b in rows[i + 1:]:
            if not (a[4] and b[4] and a[5] and b[5]) or a[4] == b[4] or field_of(a[0]) != field_of(b[0]):
                continue
            ratio = SequenceMatcher(None, a[5], b[5]).ratio()
            if ratio >= SIMILARITY_WARN:
                out.append((a[4], b[4], field_of(a[0]), round(ratio * 100)))
    return out


def print_table(rows):
    w = max([len(r[0]) for r in rows] + [5])
    head = f"{'LABEL':<{w}}  {'LEN':>5}  {'LIMIT':>5}  STATUS"
    print(head + "\n" + "-" * len(head))
    for label, n, limit, status, _, _ in rows:
        extra = f" by {n - limit}" if status == "OVER" else ""
        print(f"{label:<{w}}  {n:>5}  {limit if limit is not None else '-':>5}  {status}{extra}")


def report(rows):
    groups = list(dict.fromkeys(r[4] for r in rows))
    for g in groups:
        if len(groups) > 1 or g:
            print(f"\n== {g or 'shared'} ==")
        print_table([r for r in rows if r[4] == g])
    dups = duplicates(rows)
    if dups:
        print("\nDUPLICATE RISK (rewrite one of each pair):")
        for a, b, field, pct in dups:
            print(f"  {a} vs {b}: '{field}' is {pct}% identical")


def self_test():
    ok500, over501 = "a" * 500, "a" * 501
    rows, over = check([{"label": "d", "text": ok500, "limit": 500}])
    assert rows[0][3] == "OK" and not over
    rows, over = check([{"label": "d", "text": over501, "limit": 500}])
    assert rows[0][3] == "OVER" and over
    # a bullet separator is one character; this real title is exactly 50
    title = "Trastevere 2BR • Terrace, Wi-Fi & AC • Casa Lungara"
    assert length(title) == 51, length(title)
    rows, over = check([{"label": "t", "text": title[:-1], "limit": 50}])
    assert rows[0][1] == 50 and not over
    # accented Italian letters count once
    assert length("Così è più già") == 14
    # no limit: never OVER
    assert check([{"label": "x", "text": over501}])[0][0][3] == "-"
    # sibling listings: identical descriptions flagged, distinct ones not
    same = "Two-room flat inside a small residence, garden view, sleeps 4."
    rows, _ = check([
        {"listing": "A", "label": "A - EN description", "text": same},
        {"listing": "B", "label": "B - EN description", "text": same.replace("4", "3")},
        {"listing": "C", "label": "C - EN description", "text": "Ground-floor studio with its own patio and a full kitchen."},
        {"listing": "A", "label": "A - Title 1", "text": same},
    ])
    d = duplicates(rows)
    assert [(a, b) for a, b, _, _ in d] == [("A", "B")], d
    print("check_limits self-test: ok")


def main():
    if "--self-test" in sys.argv:
        self_test()
        return 0
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            items = json.load(f).get("items", [])
    except (OSError, json.JSONDecodeError) as e:
        print(f"Cannot read {sys.argv[1]}: {e}")
        return 2
    if not items:
        print("No items under the 'items' key.")
        return 2
    rows, any_over = check(items)
    report(rows)
    print("RESULT: " + ("some items are OVER the limit. Trim and re-run." if any_over else "all items within limits."))
    return 1 if any_over else 0


if __name__ == "__main__":
    sys.exit(main())
