#!/usr/bin/env python3
"""Gross to net for one short-term rental deal, as Markdown tables. Formulas: shared/str-math.md.

Covers costs, financing, tax by regime, break-even occupancy, payback, scenarios,
the 3x3 sensitivity and the STR / MTR / LTR comparison, then flags what the verdict must say.

    python deal_calc.py deal.json
    python deal_calc.py --example      # an input to copy and fill
    python deal_calc.py --self-test

Input keys (money per year unless the key says monthly; rates and shares 0-1):
  adr, occupancy          required; from the user or a str_handoff block, never invented
  nights_available        default 365, or the nights the property is deliberately open
  avg_stay                nights per booking; turnovers = nights sold / avg_stay
  platform_fee_pct        on everything the guest pays
  cleaning_per_turnover, linen_per_turnover   costs per turnover
  cleaning_fee_per_stay   cleaning fee the guest pays: income
  maintenance_pct         reserve as a share of gross, never zero
  variable_other_pct      any other variable cost as a share of gross
  fixed                   [{"name", "monthly" or "annual", "src"}]
  deal                    {"type": "own"}
                          {"type": "rent_to_rent", "rent_monthly"}
                          {"type": "buy", "price", "closing_costs", "ltv", "rate", "years"}  (ltv 0 = cash)
  setup                   one-off: furniture, works, photos, permits
  ramp_up_year1           new listing only: months 1-6 at this share of steady occupancy
  tax                     {"regime": "cedolare_21" | "cedolare_26" | "irpef" | "other" | "business" | "none",
                           "rate" (irpef, other), "base": "gross" (default) | "margin",
                           "apartments_short_let" (Italy: all units let short-term this tax year, this one included)}
  scenarios               {"conservative": {"adr", "occupancy"}, "optimistic": {...}}; default stress if absent
  modes                   [{"name", "monthly_rent", "vacancy_months", "owner_costs", "tax_rate"}]
  src                     {input key: "REAL: <source>" | "ESTIMATED: <reason>"}; a missing entry is ESTIMATED.
                          Keys: adr, occupancy, avg_stay, platform_fee_pct, cleaning_per_turnover,
                          linen_per_turnover, cleaning_fee_per_stay, maintenance_pct, variable_other_pct,
                          rent_monthly, mortgage, closing_costs, setup, tax
"""
import argparse
import json
import sys

# Italy, locazioni brevi, 2026 income. Sources and dates: references/italy-tax.md.
CEDOLARE = {"cedolare_21": 0.21, "cedolare_26": 0.26}
THRESHOLD = 2  # from tax year 2026, more than 2 apartments let short-term = presumed business
REGIMES = (*CEDOLARE, "irpef", "other", "business", "none")
STRESS = {"conservative": (0.90, -0.12), "optimistic": (1.10, 0.05)}  # ADR factor, occupancy points
NO_SRC = "ESTIMATED: no source given"

EXAMPLE = {
    "name": "1-bed flat, owned, already furnished",
    "country": "IT",
    "currency": "EUR",
    "adr": 95,
    "occupancy": 0.66,
    "avg_stay": 3,
    "platform_fee_pct": 0.155,
    "cleaning_per_turnover": 35,
    "cleaning_fee_per_stay": 0,
    "linen_per_turnover": 8,
    "maintenance_pct": 0.03,
    "fixed": [
        {"name": "Utilities and internet", "monthly": 150, "src": "ESTIMATED: typical bills for 50 m2"},
        {"name": "Condo fees", "monthly": 60, "src": "REAL: condo statement 2025"},
        {"name": "Software and insurance", "annual": 650, "src": "ESTIMATED: PMS 30/month + policy"},
    ],
    "deal": {"type": "own"},
    "setup": 4000,
    "tax": {"regime": "cedolare_21", "apartments_short_let": 1},
    "modes": [
        {"name": "MTR transitorio", "monthly_rent": 850, "vacancy_months": 1, "owner_costs": 1400, "tax_rate": 0.21},
        {"name": "LTR 4+4", "monthly_rent": 700, "owner_costs": 900, "tax_rate": 0.21},
    ],
    "src": {
        "adr": "REAL: Airbnb earnings 2025",
        "occupancy": "REAL: Airbnb earnings 2025",
        "platform_fee_pct": "REAL: account terms",
        "cleaning_per_turnover": "REAL: cleaner's invoice",
    },
}


def src(d, key):
    return str(d.get("src", {}).get(key, NO_SRC))


def is_real(text):
    return text.strip().upper().startswith("REAL")


def label(d, *keys):
    """Weakest label among the inputs: REAL only if every one is REAL."""
    return "REAL" if all(is_real(src(d, k)) for k in keys) else "ESTIMATED"


def note(text):
    return text.split(":", 1)[1].strip() if ":" in text else text


def fixed_lines(d):
    """(name, annual amount, src text) for every fixed cost, rent included."""
    out = []
    deal = d.get("deal", {})
    if deal.get("type") == "rent_to_rent":
        out.append((f"Rent: {deal['rent_monthly']:,.0f}/month", 12 * deal["rent_monthly"], src(d, "rent_monthly")))
    for f in d.get("fixed", []):
        amount = f["annual"] if "annual" in f else 12 * f.get("monthly", 0)
        per = f" {f['monthly']:,.0f}/month" if "annual" not in f else ""
        out.append((f["name"] + (":" + per if per else ""), amount, f.get("src", NO_SRC)))
    return out


def mortgage(deal):
    """(monthly payment, loan, principal repaid in year 1), French amortisation."""
    loan = deal.get("price", 0) * deal.get("ltv", 0) if deal.get("type") == "buy" else 0
    if not loan:
        return 0.0, 0.0, 0.0
    i, n = deal["rate"] / 12, deal["years"] * 12
    if i == 0:
        return loan / n, loan, 12 * loan / n
    pay = loan * i / (1 - (1 + i) ** -n)
    balance_12 = loan * (1 + i) ** 12 - pay * ((1 + i) ** 12 - 1) / i
    return pay, loan, loan - balance_12


def regime(d):
    """The regime that applies after the Italian business-threshold check."""
    t = d.get("tax", {})
    r = t.get("regime", "none")
    if d.get("country", "IT") == "IT" and t.get("apartments_short_let", 1) > THRESHOLD and r in (*CEDOLARE, "irpef"):
        return "business"
    return r


def tax_due(d, gross, margin):
    """Tax for the year, or None when it is not computed (business regime, no regime given)."""
    r, t = regime(d), d.get("tax", {})
    if r in CEDOLARE:
        return CEDOLARE[r] * gross  # base: everything the guest pays, no costs deducted
    if r in ("irpef", "other"):
        return max(0.0, t["rate"] * (margin if t.get("base") == "margin" else gross))
    return None


def var_shares(d):
    return d.get("platform_fee_pct", 0) + d.get("maintenance_pct", 0) + d.get("variable_other_pct", 0)


def pnl(d, adr, occ):
    """One year at this ADR and occupancy (occupancy clamped to 0-1)."""
    sold = max(0.0, min(1.0, occ)) * d.get("nights_available", 365)
    turns = sold / d["avg_stay"] if d.get("avg_stay") else 0.0
    room = adr * sold
    fees_in = d.get("cleaning_fee_per_stay", 0) * turns
    gross = room + fees_in
    p = {
        "sold": sold, "turns": turns, "room": room, "fees_in": fees_in, "gross": gross,
        "platform": gross * d.get("platform_fee_pct", 0),
        "cleaning": d.get("cleaning_per_turnover", 0) * turns,
        "linen": d.get("linen_per_turnover", 0) * turns,
        "maintenance": gross * d.get("maintenance_pct", 0),
        "other_var": gross * d.get("variable_other_pct", 0),
        "fixed": sum(a for _, a, _ in fixed_lines(d)),
        "debt": 12 * mortgage(d.get("deal", {}))[0],
    }
    p["margin"] = gross - p["platform"] - p["cleaning"] - p["linen"] - p["maintenance"] - p["other_var"] - p["fixed"]
    p["cash"] = p["margin"] - p["debt"]
    p["tax"] = tax_due(d, gross, p["margin"])
    p["net"] = None if p["tax"] is None else p["cash"] - p["tax"]
    return p


def breakeven(d, adr, extra=0.0):
    """Occupancy at which the operating margin covers the fixed costs plus `extra`; None if no occupancy does."""
    stay = d.get("avg_stay") or 1
    per_night = (adr + d.get("cleaning_fee_per_stay", 0) / stay) * (1 - var_shares(d)) \
        - (d.get("cleaning_per_turnover", 0) + d.get("linen_per_turnover", 0)) / stay
    if per_night <= 0:
        return None
    return (sum(a for _, a, _ in fixed_lines(d)) + extra) / (per_night * d.get("nights_available", 365))


def cash_invested(d):
    deal = d.get("deal", {})
    out = d.get("setup", 0)
    if deal.get("type") == "buy":
        out += deal.get("closing_costs", 0) + deal["price"] * (1 - deal.get("ltv", 0))
    return out


def payback(invested, annual_flow):
    """Months to recover the cash invested; None if the flow never recovers it."""
    return None if annual_flow <= 0 else invested / (annual_flow / 12)


def scenario_rows(d):
    """(name, adr, occupancy) for conservative, base, optimistic and year 1."""
    s, adr, occ = d.get("scenarios", {}), d["adr"], d["occupancy"]
    rows = []
    for name in ("conservative", "base", "optimistic"):
        if name == "base":
            rows.append(("Base", adr, occ))
        elif name in s:
            rows.append((name.capitalize(), s[name]["adr"], s[name]["occupancy"]))
        else:
            f, pts = STRESS[name]
            rows.append((f"{name.capitalize()}: default stress, ADR {f - 1:+.0%}, occupancy {pts * 100:+.0f} pt",
                         adr * f, occ + pts))
    ramp = d.get("ramp_up_year1")
    if ramp:
        # shortcut: flat year for the ramp-up; a monthly profile would weight it by the opening month
        rows.append((f"Year 1: months 1-6 at {ramp:.0%} of steady occupancy", adr, occ * (1 + ramp) / 2))
    return rows


def mode_rows(d, base):
    """(name, rent received, net before tax, tax or None) for STR and each alternative, before financing."""
    rent_paid = 12 * d.get("deal", {}).get("rent_monthly", 0)  # rent-to-rent: the rent runs in every mode
    rows = [("STR (this analysis)", base["gross"], base["margin"], base["tax"])]
    for m in d.get("modes", []):
        vac = m.get("vacancy_months", 0)
        received = m["monthly_rent"] * (12 - vac)
        name = f"{m['name']}: {m['monthly_rent']:,.0f}/month" + (f", {vac:g} month{'s' * (vac != 1)} empty" if vac else "")
        tax = None if m.get("tax_rate") is None else m["tax_rate"] * received
        rows.append((name, received, received - m.get("owner_costs", 0) - rent_paid, tax))
    return rows


def premium(str_value, alt):
    return None if alt <= 0 else (str_value - alt) / alt


def validate(d):
    missing = [k for k in ("adr", "occupancy") if not d.get(k)]
    if missing:
        return f"missing {', '.join(missing)}: ask the user or run str-market-research; never invent them"
    if not 0 < d["occupancy"] <= 1 or d["adr"] <= 0:
        return "adr must be positive and occupancy a share between 0 and 1 (0.65, not 65)"
    if not d.get("avg_stay") and any(d.get(k) for k in ("cleaning_per_turnover", "linen_per_turnover", "cleaning_fee_per_stay")):
        return "avg_stay is needed to count turnovers"
    deal = d.get("deal", {"type": "own"})
    need = {"own": [], "rent_to_rent": ["rent_monthly"], "buy": ["price"] + (["rate", "years"] if deal.get("ltv") else [])}
    if deal.get("type") not in need:
        return "deal.type must be own, rent_to_rent or buy"
    gaps = [k for k in need[deal["type"]] if k not in deal]
    if gaps:
        return f"deal is missing {', '.join(gaps)}"
    t = d.get("tax", {})
    if t.get("regime", "none") not in REGIMES:
        return f"tax.regime must be one of {', '.join(REGIMES)}"
    if t.get("regime") in ("irpef", "other") and "rate" not in t:
        return "tax.rate is needed for irpef/other: the user's or the commercialista's figure, never a guess"
    if t.get("regime") in CEDOLARE and d.get("country", "IT") != "IT":
        return "cedolare secca is Italian: use 'other' with the local rate, or 'none'"
    return None


def money(x):
    return "n/a" if x is None else f"{x:,.0f}"


def pct(x):
    return "n/a" if x is None else f"{x:.1%}"


def months(x):
    if x is None:
        return "never: the flow does not recover it"
    return "over 50 years" if x > 600 else f"{x:.0f} months ({x / 12:.1f} years)"


def report(d):
    """The full analysis as Markdown lines."""
    cur, deal, t, r = d.get("currency", "EUR"), d.get("deal", {"type": "own"}), d.get("tax", {}), regime(d)
    b = pnl(d, d["adr"], d["occupancy"])
    g = b["gross"]
    turn = ("occupancy", "avg_stay")
    gross_keys = ("adr", "occupancy") + (("cleaning_fee_per_stay", "avg_stay") if b["fees_in"] else ())
    out = [f"# Deal: {d.get('name', 'unnamed')}", "",
           f"Deal type: {deal.get('type', 'own')}. Currency: {cur}. Base scenario, steady state.",
           "Tourist tax excluded: the host collects it and passes it on, so it is neither revenue nor cost.", "",
           "## Gross to net", "",
           f"| Line | {cur}/year | % of gross | Label | Source |", "|---|---|---|---|---|"]
    seen = []  # labels of the lines so far: a total takes the weakest

    def row(name, amount, lab=None, source="", total=False):
        if total:  # totals keep their sign; cost lines show their share of gross
            lab = "REAL" if all(x == "REAL" for x in seen) else "ESTIMATED"
            name, shown, share = f"**{name}**", f"**{amount:,.0f}**", amount / g
        else:
            seen.append(lab)
            shown, share = f"{amount:,.0f}", abs(amount) / g
        out.append(f"| {name} | {shown} | {share:.1%} | {lab} | {source} |")

    row(f"Room revenue: {d['adr']:,.2f} x {b['sold']:.0f} nights", b["room"], label(d, "adr", "occupancy"),
        note(src(d, "adr")))
    variable = [  # (pnl key, line, sign, inputs; the first one is the line's own source)
        ("fees_in", f"Cleaning fees paid by guests: {d.get('cleaning_fee_per_stay', 0):,.0f} x {b['turns']:.1f} stays",
         1, ("cleaning_fee_per_stay", *turn)),
        ("platform", f"Platform fees, {d.get('platform_fee_pct', 0):.1%}", -1, ("platform_fee_pct", *gross_keys)),
        ("cleaning", f"Cleaning: {d.get('cleaning_per_turnover', 0):,.0f} x {b['turns']:.1f} turnovers", -1,
         ("cleaning_per_turnover", *turn)),
        ("linen", f"Linen and consumables: {d.get('linen_per_turnover', 0):,.0f} x {b['turns']:.1f}", -1,
         ("linen_per_turnover", *turn)),
        ("maintenance", f"Maintenance reserve, {d.get('maintenance_pct', 0):.0%} of gross", -1,
         ("maintenance_pct", *gross_keys)),
        ("other_var", f"Other variable costs, {d.get('variable_other_pct', 0):.0%} of gross", -1,
         ("variable_other_pct", *gross_keys)),
    ]
    for key, name, sign, keys in variable:
        if b[key]:
            row(name, sign * b[key], label(d, *keys), note(src(d, keys[0])))
    for name, amount, text in fixed_lines(d):
        row(name, -amount, "REAL" if is_real(text) else "ESTIMATED", note(text))
    row("Operating margin, before financing and tax", b["margin"], total=True)
    pay, loan, principal = mortgage(deal)
    if loan:
        row(f"Mortgage: {loan:,.0f} at {deal['rate']:.2%} over {deal['years']} years, {pay:,.0f}/month", -b["debt"],
            label(d, "mortgage"), note(src(d, "mortgage")))
        row("Cash flow before tax", b["cash"], total=True)
    if b["tax"] is not None:
        on_margin = r not in CEDOLARE and t.get("base") == "margin"
        base_lab = "REAL" if all(x == "REAL" for x in seen) else "ESTIMATED"
        base_lab = base_lab if on_margin else label(d, *gross_keys)
        if r in CEDOLARE:
            row(f"Tax: cedolare secca {CEDOLARE[r]:.0%} on {g:,.0f} paid by guests", -b["tax"], base_lab,
                "references/italy-tax.md, DL 50/2017 art. 4 c.2")
        else:
            on = "the operating margin" if on_margin else f"{g:,.0f} paid by guests"
            row(f"Tax: {'IRPEF' if r == 'irpef' else 'income tax'} at {t['rate']:.0%} on {on}", -b["tax"],
                "REAL" if base_lab == "REAL" and is_real(src(d, "tax")) else "ESTIMATED", note(src(d, "tax")))
        row("Net after tax", b["net"], total=True)
    weakest = "REAL" if all(x == "REAL" for x in seen) else "ESTIMATED"

    invested = cash_invested(d)
    be = breakeven(d, d["adr"])
    out += ["", "## Key figures", "",
            f"Every figure here takes the weakest label of its inputs: **{weakest}**.", "",
            "| Figure | Value |", "|---|---|",
            f"| Nights sold, turnovers | {b['sold']:.0f}, {b['turns']:.1f} |",
            f"| Break-even occupancy, operating | {pct(be)} against {d['occupancy']:.1%} expected"
            + (f" ({(d['occupancy'] - be) * 100:+.1f} pt) |" if be is not None else " |")]
    if loan:
        out.append(f"| Break-even occupancy, mortgage included | {pct(breakeven(d, d['adr'], b['debt']))} |")
    parts = [f"setup {d.get('setup', 0):,.0f}"]
    if deal.get("type") == "buy":
        parts = [f"down payment {deal['price'] * (1 - deal.get('ltv', 0)):,.0f}",
                 f"closing costs {deal.get('closing_costs', 0):,.0f}"] + parts
    out.append(f"| Cash invested | {invested:,.0f} ({' + '.join(parts)}) |")
    out.append(f"| Payback before tax | {months(payback(invested, b['cash']))} |")
    if b["net"] is not None:
        out.append(f"| Payback after tax | {months(payback(invested, b['net']))} |")
    if loan:
        out.append(f"| Mortgage principal repaid in year 1 | {principal:,.0f} (equity you keep, inside the payment) |")
    out.append(f"| score.py inputs | margin_pct_base {b['margin'] / g:.3f}, occupancy_expected {d['occupancy']:.3f}, "
               f"occupancy_breakeven {be if be is not None else 1:.3f} |")

    out += ["", "## Scenarios", "",
            f"| Scenario | ADR | Occupancy | Gross | Operating margin | Cash flow before tax | Net after tax |",
            "|---|---|---|---|---|---|---|"]
    scen = {}
    for name, adr, occ in scenario_rows(d):
        p = scen[name.split(":")[0]] = pnl(d, adr, occ)
        out.append(f"| {name} | {adr:,.1f} | {max(0.0, min(1.0, occ)):.1%} | {p['gross']:,.0f} | {p['margin']:,.0f} | "
                   f"{p['cash']:,.0f} | {money(p['net'])} |")

    out += ["", f"## Sensitivity: operating margin, {cur}/year", "",
            "| | Occupancy -10 pt | Base | Occupancy +10 pt |", "|---|---|---|---|"]
    for f, tag in ((0.9, "ADR -10%"), (1.0, "ADR base"), (1.1, "ADR +10%")):
        cells = [f"{pnl(d, d['adr'] * f, d['occupancy'] + dp)['margin']:,.0f}" for dp in (-0.1, 0, 0.1)]
        out.append(f"| {tag} | " + " | ".join(cells) + " |")

    flags = []
    modes = mode_rows(d, b)
    if len(modes) > 1:
        out += ["", "## STR / MTR / LTR, before financing", "",
                "| Mode | Rent received | Net before tax | Tax | Net after tax | STR premium |", "|---|---|---|---|---|---|"]
        s_name, s_rec, s_net, s_tax = modes[0]
        s_after = None if s_tax is None else s_net - s_tax
        out.append(f"| {s_name} | {s_rec:,.0f} | {s_net:,.0f} | {money(s_tax)} | {money(s_after)} | |")
        for name, rec, net, tax in modes[1:]:
            after = None if tax is None else net - tax
            after_basis = s_after is not None and after is not None
            prem = premium(s_after, after) if after_basis else premium(s_net, net)
            basis = "after tax" if after_basis else "before tax"
            out.append(f"| {name} | {rec:,.0f} | {net:,.0f} | {money(tax)} | {money(after)} | "
                       f"{'n/a' if prem is None else f'{prem:+.0%} {basis}'} |")
            if prem is not None and prem < 0.30:
                flags.append(f"STR beats {name.split(':')[0]} by {prem:+.0%} ({basis}), under the 25-30% bar: "
                             "say plainly that the extra work and the regulatory risk may not be worth it.")

    cons = scen.get("Conservative")
    if cons and cons["margin"] < 0:
        flags.append("The conservative scenario does not cover the fixed costs: the verdict cannot be a plain go.")
    if loan and cons and cons["cash"] < 0:
        flags.append("The conservative scenario does not cover the mortgage payment.")
    if b["net"] is not None and b["net"] < 0:
        flags.append("The base scenario loses money after tax.")
    if not d.get("maintenance_pct"):
        flags.append("No maintenance reserve: str-math says never zero. Add one, labelled ESTIMATED.")
    n_units = t.get("apartments_short_let")
    if n_units is None and r in (*CEDOLARE, "irpef"):
        flags.append(f"Apartments let short-term not given: assumed this is the only one (the business threshold "
                     f"is more than {THRESHOLD} from 2026). Ask.")
    if r == "business" and t.get("regime") != "business":
        flags.append(f"{n_units} apartments let short-term: more than {THRESHOLD}, so from tax year 2026 the activity "
                     "is presumed a business. Cedolare secca does not apply; tax not computed: commercialista.")
    elif r == "business" and d.get("country", "IT") == "IT":
        flags.append("Business regime: tax not computed (partita IVA; forfettario or ordinary is a commercialista's call).")
    elif r == "business":
        flags.append("Business regime: tax not computed; the local business tax needs an accountant.")
    elif r == "none":
        flags.append("No tax regime given: figures stop before tax.")
    if r in CEDOLARE:
        if r == "cedolare_21" and (n_units or 1) > 1:
            flags.append("21% applies to one unit only, designated in the tax return; the others pay 26%.")
        flags.append("Cedolare secca is charged on everything the guest pays, before platform fees and costs.")
        flags.append("From 1 Jan 2027 the rules move into the new TUIR (art. 207-208), amended since: re-check the rates for 2027.")
        if deal.get("type") == "rent_to_rent":
            flags.append("Sublet income: the cedolare is on gross receipts, so the rent you pay is not deducted.")
    if r in ("irpef", "other") and t.get("base") != "margin":
        flags.append("Tax on the full gross is an upper bound: deductions under this regime are unverified.")
    if deal.get("type") == "buy" and not deal.get("closing_costs"):
        flags.append("No closing costs given (notary, purchase taxes): cash invested and payback are understated.")
    stressed = [k for k in STRESS if k not in d.get("scenarios", {})]
    if stressed:
        flags.append(f"Default stress on ADR and occupancy used for: {', '.join(stressed)}. Label those rows ESTIMATED.")
    out += ["", "## Flags", ""] + [f"- {f}" for f in flags or ["None."]]
    return out


def self_test():
    t = {"adr": 100, "occupancy": 0.6, "avg_stay": 3, "platform_fee_pct": 0.15, "cleaning_per_turnover": 30,
         "linen_per_turnover": 10, "maintenance_pct": 0.03, "fixed": [{"name": "Fixed", "monthly": 500}],
         "deal": {"type": "own"}, "setup": 10000, "tax": {"regime": "cedolare_21", "apartments_short_let": 1}}
    close = lambda a, b, tol=0.01: abs(a - b) <= tol  # noqa: E731
    # Hand-checked: 100 x 219 nights = 21,900; 73 turnovers; 3,285 + 2,190 + 730 + 657 + 6,000 costs
    p = pnl(t, 100, 0.6)
    assert close(p["gross"], 21900) and close(p["turns"], 73), p
    assert close(p["margin"], 9038), p["margin"]
    assert close(p["tax"], 4599) and close(p["net"], 4439), p  # 21% of 21,900, on gross
    # break-even: 6,000 / ((100 - 15 - 3 - 40/3) x 365) = 6,000 / 25,063.33
    assert close(breakeven(t, 100), 0.239393, 1e-5), breakeven(t, 100)
    assert close(payback(10000, p["cash"]), 13.277, 1e-3) and payback(1, 0) is None
    # sensitivity corner, ADR -10% and occupancy -10 pt: 16,425 - 2,463.75 - 1,825 - 608.33 - 492.75 - 6,000
    assert close(pnl(t, 90, 0.5)["margin"], 5035.17), pnl(t, 90, 0.5)["margin"]
    # default conservative stress: ADR 90, occupancy 48%
    name, adr, occ = scenario_rows(t)[0]
    assert close(adr, 90) and close(occ, 0.48) and close(pnl(t, adr, occ)["margin"], 4593.76)
    # textbook mortgage: 100,000 at 6% over 30 years = 599.55/month; 1,228.01 principal in year 1
    pay, loan, principal = mortgage({"type": "buy", "price": 125000, "ltv": 0.8, "rate": 0.06, "years": 30})
    assert close(pay, 599.55) and close(loan, 100000) and close(principal, 1228.01), (pay, principal)
    assert close(mortgage({"type": "buy", "price": 120000, "ltv": 1, "rate": 0, "years": 20})[0], 500)
    # buy: cash invested = 25,000 down + 5,000 closing + 10,000 setup; debt service 7,194.61/year
    buy = {**t, "deal": {"type": "buy", "price": 125000, "ltv": 0.8, "rate": 0.06, "years": 30, "closing_costs": 5000}}
    assert close(cash_invested(buy), 40000) and close(pnl(buy, 100, 0.6)["cash"], 9038 - 7194.61)
    cash_buy = {**t, "deal": {"type": "buy", "price": 125000, "ltv": 0}}  # no loan: no rate or term needed
    assert validate(cash_buy) is None and close(cash_invested(cash_buy), 135000) and pnl(cash_buy, 100, 0.6)["debt"] == 0
    # rent-to-rent: +6,000 rent; break-even 12,000 / 25,063.33; LTR row deducts the rent too
    r2r = {**t, "deal": {"type": "rent_to_rent", "rent_monthly": 500}, "modes": [{"name": "LTR", "monthly_rent": 800}]}
    assert close(pnl(r2r, 100, 0.6)["margin"], 3038) and close(breakeven(r2r, 100), 0.478786, 1e-5)
    assert close(mode_rows(r2r, pnl(r2r, 100, 0.6))[1][2], 3600)
    # LTR 800/month, 1,200 owner costs, 21%: 9,600 received, 8,400 net, 2,016 tax
    name, rec, net, tax = mode_rows({**t, "modes": [{"name": "LTR", "monthly_rent": 800, "owner_costs": 1200,
                                                     "tax_rate": 0.21}]}, p)[1]
    assert (rec, net) == (9600, 8400) and close(tax, 2016)
    # 3 apartments: above the 2026 threshold, no cedolare, no tax computed
    biz = {**t, "tax": {"regime": "cedolare_21", "apartments_short_let": 3}}
    assert regime(biz) == "business" and pnl(biz, 100, 0.6)["tax"] is None
    assert regime({**t, "tax": {"regime": "cedolare_26", "apartments_short_let": 2}}) == "cedolare_26"
    # IRPEF on the margin at 35%; a loss gives no negative tax
    assert close(tax_due({**t, "tax": {"regime": "irpef", "rate": 0.35, "base": "margin"}}, 21900, 9038), 3163.3)
    assert tax_due({**t, "tax": {"regime": "irpef", "rate": 0.35, "base": "margin"}}, 1000, -50) == 0
    # missing market figures are refused, never filled in
    assert "never invent" in validate({k: v for k, v in t.items() if k != "adr"})
    assert validate({**t, "occupancy": 65}) and validate(t) is None
    # labels: a total is REAL only if every line above it is; one estimated cost makes it ESTIMATED
    real = {k: "REAL: x" for k in ("adr", "occupancy", "avg_stay", "platform_fee_pct", "cleaning_per_turnover",
                                   "linen_per_turnover", "maintenance_pct")}
    t_real = {**t, "fixed": [{"name": "Fixed", "monthly": 500, "src": "REAL: x"}], "src": real}
    margin_row = "| **Operating margin, before financing and tax** | **9,038** | 41.3% |"
    assert f"{margin_row} REAL |" in "\n".join(report(t_real))
    t_est = {**t_real, "src": {**real, "cleaning_per_turnover": "ESTIMATED: guess"}}
    assert f"{margin_row} ESTIMATED |" in "\n".join(report(t_est))
    assert "presumed a business" in "\n".join(report(biz))
    print("deal_calc self-test: ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", nargs="?")
    ap.add_argument("--example", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    sys.stdout.reconfigure(errors="replace")  # a Windows console can't print every character in a name
    if args.self_test:
        self_test()
        return 0
    if args.example:
        print(json.dumps(EXAMPLE, indent=2))
        return 0
    if not args.input:
        ap.error("needs an input JSON file (or --example)")
    try:
        with open(args.input, encoding="utf-8") as f:
            d = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"ERROR: cannot read {args.input}: {e}", file=sys.stderr)
        return 2
    err = validate(d)
    if err:
        print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("\n".join(report(d)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
