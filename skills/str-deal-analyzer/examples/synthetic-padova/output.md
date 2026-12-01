# Deal: 2-bed flat, Portello, Padova (synthetic)

Deal type: buy. Currency: EUR. Base scenario, steady state.
Tourist tax excluded: the host collects it and passes it on, so it is neither revenue nor cost.

## Gross to net

| Line | EUR/year | % of gross | Label | Source |
|---|---|---|---|---|
| Room revenue: 118.00 x 248 nights | 29,288 | 100.0% | ESTIMATED | str_handoff block, pasted comps asking price -10% |
| Platform fees, 15.5% | -4,540 | 15.5% | ESTIMATED | Airbnb host-only fee on the account |
| Cleaning: 42 x 95.5 turnovers | -4,009 | 13.7% | ESTIMATED | cleaning company quote 2026-10 |
| Linen and consumables: 11 x 95.5 | -1,050 | 3.6% | ESTIMATED | laundry quote 2026-10 |
| Maintenance reserve, 3% of gross | -879 | 3.0% | ESTIMATED | str-math reserve, older building |
| Utilities and internet: 185/month | -2,220 | 7.6% | ESTIMATED | seller's 2025 bills, raised for guest use |
| Condo fees: 75/month | -900 | 3.1% | REAL | condo budget 2026 |
| Waste tax (TARI) | -340 | 1.2% | REAL | seller's 2025 bill |
| Property tax (IMU) | -1,150 | 3.9% | REAL | commercialista's calculation |
| Software: PMS and smart lock: 38/month | -456 | 1.6% | REAL | subscription prices |
| Insurance | -390 | 1.3% | REAL | insurer's quote |
| **Operating margin, before financing and tax** | **13,354** | 45.6% | ESTIMATED |  |
| Mortgage: 150,500 at 3.40% over 25 years, 745/month | -8,945 | 30.5% | REAL | bank's binding offer 2026-11, fixed rate |
| **Cash flow before tax** | **4,409** | 15.1% | ESTIMATED |  |
| Tax: cedolare secca 21% on 29,288 paid by guests | -6,150 | 21.0% | ESTIMATED | references/italy-tax.md, DL 50/2017 art. 4 c.2 |
| **Net after tax** | **-1,741** | -5.9% | ESTIMATED |  |

## Key figures

Every figure here takes the weakest label of its inputs: **ESTIMATED**.

| Figure | Value |
|---|---|
| Nights sold, turnovers | 248, 95.5 |
| Break-even occupancy, operating | 19.7% against 68.0% expected (+48.3 pt) |
| Break-even occupancy, mortgage included | 52.1% |
| Cash invested | 97,000 (down payment 64,500 + closing costs 14,500 + setup 18,000) |
| Payback before tax | 264 months (22.0 years) |
| Payback after tax | never: the flow does not recover it |
| Mortgage principal repaid in year 1 | 3,888 (equity you keep, inside the payment) |
| score.py inputs | margin_pct_base 0.456, occupancy_expected 0.680, occupancy_breakeven 0.197 |

## Scenarios

| Scenario | ADR | Occupancy | Gross | Operating margin | Cash flow before tax | Net after tax |
|---|---|---|---|---|---|---|
| Conservative: default stress, ADR -10%, occupancy -12 pt | 106.2 | 56.0% | 21,707 | 8,069 | -876 | -5,434 |
| Base | 118.0 | 68.0% | 29,288 | 13,354 | 4,409 | -1,741 |
| Optimistic: default stress, ADR +10%, occupancy +5 pt | 129.8 | 73.0% | 34,585 | 17,299 | 8,355 | 1,092 |
| Year 1: months 1-6 at 70% of steady occupancy | 118.0 | 57.8% | 24,894 | 10,532 | 1,588 | -3,640 |

## Sensitivity: operating margin, EUR/year

| | Occupancy -10 pt | Base | Occupancy +10 pt |
|---|---|---|---|
| ADR -10% | 8,552 | 10,967 | 13,382 |
| ADR base | 10,588 | 13,354 | 16,120 |
| ADR +10% | 12,624 | 15,741 | 18,858 |

## STR / MTR / LTR, before financing

| Mode | Rent received | Net before tax | Tax | Net after tax | STR premium |
|---|---|---|---|---|---|
| STR (this analysis) | 29,288 | 13,354 | 6,150 | 7,204 | |
| MTR transitorio, furnished, bills included: 1,050/month, 1.5 months empty | 11,025 | 5,765 | 2,315 | 3,450 | +109% after tax |
| LTR 4+4: 800/month | 9,600 | 7,460 | 2,016 | 5,444 | +32% after tax |
| LTR 3+2 canone concordato: 700/month | 8,400 | 6,260 | 840 | 5,420 | +33% after tax |

## Flags

- The conservative scenario does not cover the mortgage payment.
- The base scenario loses money after tax.
- Cedolare secca is charged on everything the guest pays, before platform fees and costs.
- From 1 Jan 2027 the rules move into the new TUIR (art. 207-208), amended since: re-check the rates for 2027.
- Default stress on ADR and occupancy used for: conservative, optimistic. Label those rows ESTIMATED.
