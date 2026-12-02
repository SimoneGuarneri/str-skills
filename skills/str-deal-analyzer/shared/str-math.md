# STR math

The single source for every formula the skills use. Edit it here; `tools/sync_shared.py` copies it into each skill.

## Base metrics

```
ADR            = room revenue / nights sold
Occupancy      = nights sold / nights available
RevPAR         = ADR × Occupancy
Annual revenue = Σ over 12 months (ADR_month × Occupancy_month × days_month)
```

- Normalise occupancy to 365 nights, or to the nights the property is deliberately open. If a source counts "available nights" some other way, convert the figure and say so.
- Compare properties and scenarios on RevPAR. ADR and occupancy offset each other, so either one alone can be made to tell any story.
- Use a monthly profile, never a flat year. An invented seasonality curve moves annual revenue by 20–30%.

## Comps

- Include comps from the same micro-zone and type, with capacity within ±1 guest and enough booking history.
- Show 5–10 comps in a table, and list the excluded ones with the reason for each.
- With few comps, use the median. With a mixed set, give the closest comps more weight and state the weights.

## Year 1 ramp-up

A new listing has no reviews and no ranking. Set occupancy for months 1–6 at 60–80% of the market level, and state the figure used. Always show **year 1** and **steady state** as separate rows.

## Scenarios

Build them by changing the assumptions, never by applying a percentage to the result.

| Scenario | ADR | Occupancy | Role |
|---|---|---|---|
| Conservative | low end of comps | base −10 to −15 pt | decides go/no-go |
| Base | comp median | corrected market level | headline figure |
| Optimistic | upper quartile | fast ramp-up, dynamic pricing | upside only |

If the conservative scenario doesn't cover fixed costs, the verdict can't be a plain "go".

## Gross to net

Tag every line REAL (from a named source) or ESTIMATED (an assumption, with the reason).

**Variable costs (per booking)**
- Platform fees: check the host's actual account terms. Typical ranges are Airbnb host-only ~14–16% and Booking.com 15–18%; never use these as fact.
- Cleaning: cost per turnover × turnovers, where turnovers = nights sold / average length of stay. If the guest pays a cleaning fee, show both the income and the cost.
- Linen, laundry, consumables.

**Fixed costs (monthly or annual)**
- Rent paid, if the model is rent-to-rent
- Utilities, internet, condo fees, waste tax
- Software (PMS or channel manager, pricing tool, smart lock)
- Insurance; maintenance reserve as a % of gross (never zero)
- Property tax on the unit, if any (in Italy, IMU on a second home)

**Excluded**
- Tourist tax: the host collects it and passes it on, so it is neither revenue nor a cost. Leave it out and say so.

**One-off setup**
- Furniture, works, photographer, permits and IDs, deposits.

```
Operating margin      = Gross revenue − variable costs − fixed costs
Payback (months)      = Setup cost / average monthly operating margin
Payback, purchase     = Cash invested (down payment + closing + setup) / monthly cash flow after debt service and tax
Break-even occupancy  = Annual fixed costs / (ADR × (1 − variable cost %) × 365)
```

Tax: never apply a rate from memory. Ask which regime applies, or present the margin **before tax** and say so. The Italian regimes are in the country layer.

## Sensitivity

Use a 3×3 table of annual operating margin: ADR −10% / base / +10% against occupancy −10 pt / base / +10 pt.

## Rental mode comparison

| Mode | Annual net | Effort | Main risk |
|---|---|---|---|
| STR | from the analysis | high | demand, regulation |
| MTR | monthly rent × 12 − vacancy | low | gaps between contracts |
| LTR | monthly rent × 12 | minimal | arrears, vacancy |

If STR beats MTR by **less than 25–30%**, say plainly that the extra work and the regulatory risk may not be worth it.

## Potential score (0–100)

Computed by `scripts/score.py`. Always quote the breakdown, because two deals with the same total can be weak in different places.

| Part | Points | Measures | Scale |
|---|---|---|---|
| Profitability | 30 | operating margin / gross, base scenario | 10% → 0 · 35% → 30 |
| Robustness | 25 | expected occupancy − break-even occupancy | 0 pt → 0 · +25 pt → 25 |
| Demand | 20 | comp median occupancy (13) + supply growth (7) | occ 45% → 0, 80% → 13 · supply +30%/yr → 0, −5% → 7 |
| Regulation | 15 | category | verified_clear 15 · verified_limits 9 · unverified 5 · critical_limits 0 |
| Asset and seasonality | 10 | off-peak revenue share (5) + asset fit (5) | off-peak 35% → 0, 80% → 5 · fit 0.3 → 0, 1.0 → 5 |

Bands: **80–100** strong · **65–79** good, with conditions · **50–64** marginal · **under 50** not advised.

The score rates the operation before financing and tax. Whenever a deal has a mortgage or a known tax regime, show the yearly cash flow after both next to the score; if it is negative, the verdict cannot be a plain "go", whatever the score.

An "unverified" regulation score costs 10 points on purpose: an uncertainty that one phone call can resolve must not pass as an accepted risk.

## Handoff block

`str-market-research` ends with this block, and `str-deal-analyzer` accepts it as input. All fields are optional except `adr` and `occupancy`. `str-deal-analyzer` asks for anything missing.

```yaml
str_handoff:
  version: 1
  subject: { type: apartment, guests: 4, bedrooms: 2, zone: "Trastevere, Roma", country: IT }
  currency: EUR
  adr: 145            # base scenario, steady state
  occupancy: 0.68     # 0-1, normalised to 365
  ramp_up_year1: 0.7  # share of the steady-state occupancy in months 1-6
  monthly:            # optional: [adr, occupancy] Jan..Dec
    - [110, 0.45]
  comps_occupancy_median: 0.71
  supply_growth_pct: 0.08
  regulation: unverified   # verified_clear | verified_limits | unverified | critical_limits
  offpeak_revenue_share: 0.62
  asset_fit: 0.7           # optional, 0-1, as in score.py
  scenarios:               # optional, same units as above
    conservative: { adr: 125, occupancy: 0.56 }
    optimistic: { adr: 160, occupancy: 0.74 }
  sources:
    - { figure: adr, label: REAL, source: "InsideBnB, 2026-09 snapshot" }
```
