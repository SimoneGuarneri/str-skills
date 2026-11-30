#!/usr/bin/env python3
"""Potential score (0-100) for a short-term rental deal.

The score summarises stated assumptions; it does not measure the market.
Always present it broken down: two deals with the same total can be weak
in different places. Rubric: shared/str-math.md.

Usage:
    python score.py input.json
    python score.py --example      # print an example input
    python score.py --self-test
"""

import argparse
import json
import sys

EXAMPLE = {
    "margin_pct_base": 0.32,        # operating margin / gross revenue, base scenario
    "occupancy_expected": 0.68,     # base scenario, 0-1
    "occupancy_breakeven": 0.47,    # 0-1
    "comps_occupancy_median": 0.71, # 0-1
    "supply_growth_pct": 0.08,      # yearly listing growth in the zone (0.08 = +8%)
    "regulation": "verified_clear", # see REGULATION
    "offpeak_revenue_share": 0.75,  # revenue share outside the 3 peak months
    "asset_fit": 0.8,               # 0-1, judgement on amenities, capacity, location
}

REGULATION = {
    "verified_clear": (15, "Verified, no applicable limits"),
    "verified_limits": (9, "Limits exist but are manageable"),
    "unverified": (5, "Not verified: stays penalised until it is"),
    "critical_limits": (0, "Limits that break the model"),
}


def scale(value, lo, hi, points):
    """Map value linearly from [lo, hi] to [0, points], clamped."""
    q = (value - lo) / (hi - lo)
    return round(max(0.0, min(1.0, q)) * points, 1)


def compute(d):
    gap = d["occupancy_expected"] - d["occupancy_breakeven"]
    demand = scale(d["comps_occupancy_median"], 0.45, 0.80, 13) + scale(-d["supply_growth_pct"], -0.30, 0.05, 7)
    asset = scale(d["offpeak_revenue_share"], 0.35, 0.80, 5) + scale(d["asset_fit"], 0.3, 1.0, 5)
    reg_points, reg_note = REGULATION[d["regulation"]]
    parts = [
        ("Profitability", 30, scale(d["margin_pct_base"], 0.10, 0.35, 30), f"margin {d['margin_pct_base']:.0%} of gross"),
        ("Robustness", 25, scale(gap, 0.0, 0.25, 25), f"{gap * 100:+.0f} pt between expected and break-even occupancy"),
        ("Demand", 20, round(demand, 1), f"comps occupancy {d['comps_occupancy_median']:.0%}, supply {d['supply_growth_pct']:+.0%}/yr"),
        ("Regulation", 15, float(reg_points), reg_note),
        ("Asset and seasonality", 10, round(asset, 1), f"off-peak revenue {d['offpeak_revenue_share']:.0%}"),
    ]
    return round(sum(p[2] for p in parts), 1), parts


def band(total):
    if total >= 80:
        return "STRONG"
    if total >= 65:
        return "GOOD, WITH CONDITIONS"
    if total >= 50:
        return "MARGINAL"
    return "NOT ADVISED"


def validate(d):
    missing = [k for k in EXAMPLE if k not in d]
    if missing:
        return f"missing keys: {', '.join(missing)}"
    if d["regulation"] not in REGULATION:
        return f"'regulation' must be one of {list(REGULATION)}"
    return None


def self_test():
    total, parts = compute(EXAMPLE)
    # Hand-computed from the rubric: 26.4 + 21.0 + 14.1 + 15 + 8.0
    assert total == 84.5, total
    assert [p[2] for p in parts] == [26.4, 21.0, 14.1, 15.0, 8.0], parts
    assert band(84.5) == "STRONG" and band(64.9) == "MARGINAL" and band(49) == "NOT ADVISED"
    assert scale(-1, 0, 1, 10) == 0.0 and scale(2, 0, 1, 10) == 10.0  # clamped
    assert validate({}) and validate({**EXAMPLE, "regulation": "x"}) and validate(EXAMPLE) is None
    print("score.py self-test: ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input", nargs="?")
    ap.add_argument("--example", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()

    if args.self_test:
        self_test()
        return 0
    if args.example:
        print(json.dumps(EXAMPLE, indent=2))
        return 0
    if not args.input:
        ap.error("needs an input JSON file (or --example)")

    with open(args.input, encoding="utf-8") as f:
        d = json.load(f)
    err = validate(d)
    if err:
        print(f"ERROR: {err}", file=sys.stderr)
        return 1

    total, parts = compute(d)
    print(f"\nPOTENTIAL SCORE: {total:.0f}/100 - {band(total)}")
    print("-" * 62)
    for name, mx, pts, detail in parts:
        print(f"{name:<24} {pts:>5.1f}/{mx:<3}  {detail}")
    print("-" * 62)
    print("Summarises stated assumptions; it does not measure the market.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
