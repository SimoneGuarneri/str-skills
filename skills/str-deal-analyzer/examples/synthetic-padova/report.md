# 2-bedroom flat, Portello - Padova: deal analysis

> This is a checklist and an estimate built from public sources, each linked with the date it was last checked. It is not legal, tax or investment advice. Rules change, and local ones vary by comune: confirm anything that matters with a commercialista, a lawyer or the comune before acting on it.

> **Synthetic example.** The flat, the market figures, the quotes and the bank offer are invented. Labels show how a real run tags them.

70 m², 2 bedrooms, sleeps 4, 10 minutes' walk from the university. Deal: **buy** at €215,000 with a 70% mortgage. Input: the `str_handoff` block from the market report (`handoff.yaml`), plus the buyer's quotes. Analysis, 2026-11.

## Verdict

**No, as financed.** The flat works as a rental: a 46% operating margin and break-even at 20% occupancy against 68% expected. The financing doesn't. The mortgage takes €8,945 a year and the cedolare secca, charged on the €29,288 guests pay, takes €6,150, so the base scenario loses **€1,741 a year after tax** and the conservative one €5,434. Of the year's mortgage payments, €3,888 is principal: the loss buys equity, but it is cash out of pocket every year.

**Lever: the down payment.** At 45% down (loan €118,250) the base turns to +€176 a year after tax; at 50% down, +€814. Keeping 70% financing, the ADR would have to reach about €130 (+10%) to break even. Even at 45% down the conservative scenario loses €3,518 after tax: a go needs a cash buffer for weak years, and the regulation checks below.

| Figure | Value | Label |
|---|---|---|
| Net after tax, base | −€1,741 / year | [ESTIMATED] |
| Cash flow after the mortgage, before tax | €4,409 / year | [ESTIMATED] |
| Operating margin, before financing and tax | €13,354 / year, 46% of gross | [ESTIMATED] |
| Break-even occupancy | 19.7% operating; 52.1% with the mortgage; 68% expected | [ESTIMATED] |
| Cash invested | €97,000: down payment €64,500, closing €14,500, setup €18,000 | [ESTIMATED] setup from quotes and estimates |
| Payback | 22 years before tax; never after tax at this financing | [ESTIMATED] |

REAL = from a named source, dated. ESTIMATED = assumption, reason given. ADR and occupancy come from the market report and are ESTIMATED there, so every figure computed from them is ESTIMATED too.

## Gross to net, base scenario, steady state

| Line | €/year | % gross | Label |
|---|---|---|---|
| Room revenue: €118 × 248 nights | 29,288 | 100% | [ESTIMATED] handoff block |
| Platform fee, 15.5% (host-only, from the account) | −4,540 | 15.5% | [REAL] rate; amount follows revenue |
| Cleaning: €42 × 95.5 turnovers (248 nights ÷ 2.6-night stay) | −4,009 | 13.7% | [REAL] cleaning company quote; turnovers ESTIMATED |
| Linen and consumables: €11 × 95.5 | −1,050 | 3.6% | [REAL] laundry quote; turnovers ESTIMATED |
| Maintenance reserve, 3% | −879 | 3.0% | [ESTIMATED] older building |
| Utilities and internet, €185/month | −2,220 | 7.6% | [ESTIMATED] seller's bills, raised for guest use |
| Condo fees, €75/month | −900 | 3.1% | [REAL] condo budget 2026 |
| Waste tax (TARI) | −340 | 1.2% | [REAL] seller's 2025 bill |
| Property tax (IMU) | −1,150 | 3.9% | [REAL] commercialista's calculation |
| Software: PMS and smart lock | −456 | 1.6% | [REAL] subscriptions |
| Insurance | −390 | 1.3% | [REAL] insurer's quote |
| **Operating margin** | **13,354** | **45.6%** | [ESTIMATED] |
| Mortgage: €150,500 at 3.40% fixed, 25 years, €745/month | −8,945 | 30.5% | [REAL] bank's binding offer 2026-11 |
| **Cash flow before tax** | **4,409** | **15.1%** | [ESTIMATED] |
| Cedolare secca 21% on €29,288 | −6,150 | 21.0% | [ESTIMATED] rate REAL, base from estimated revenue |
| **Net after tax** | **−1,741** | **−5.9%** | [ESTIMATED] |

Tourist tax excluded: the host collects it and passes it on, so it is neither revenue nor cost.

## Tax

- **Regime:** cedolare secca at 21%. **1 apartment: below the business threshold** (more than 2 from tax year 2026), so the 21% rate applies to this unit, designated in the tax return. Sources: [DL 50/2017 art. 4 c.2](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2017-04-24;50~art4!vig=2026-11-25), [L. 199/2025](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-12-30;199) — last verified: 2026-11
- **Base:** everything the guest pays, with no costs deducted ([Agenzia Entrate](https://www.agenziaentrate.gov.it/portale/le-locazioni-brevi-e-la-cedolare-secca)) — last verified: 2026-11. That is why a 46% operating margin shrinks to a loss once the mortgage is paid: the tax ignores the financing.
- **Withholding:** platforms withhold 21% of the gross as an advance ([DL 50/2017 art. 4 c.5](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2017-04-24;50~art4!vig=2026-11-25)) — last verified: 2026-11. At the 21% rate it settles the tax on platform bookings; it is not an extra cost.
- **2027:** the flat would earn from 2027, when these rules move into the new TUIR (D.Lgs. 117/2026, art. 207–208) amended since: re-check the rates with a commercialista before signing. **Unverified:** IRPEF was not computed: no marginal rate was given.

## Scenarios and sensitivity

| Scenario | ADR | Occupancy | Gross | Operating margin | Cash flow before tax | Net after tax |
|---|---|---|---|---|---|---|
| Conservative: ADR −10%, occupancy −12 pt | €106.2 | 56% | 21,707 | 8,069 | −876 | −5,434 |
| Base | €118 | 68% | 29,288 | 13,354 | 4,409 | −1,741 |
| Optimistic: ADR +10%, occupancy +5 pt | €129.8 | 73% | 34,585 | 17,299 | 8,355 | 1,092 |
| Year 1: months 1–6 at 70% of steady occupancy | €118 | 57.8% | 24,894 | 10,532 | 1,588 | −3,640 |

All [ESTIMATED]. The handoff block carries the base only, so conservative and optimistic are a standard stress on it, not comps' quartiles. The conservative scenario covers the fixed costs but not the mortgage: the verdict cannot be a plain go.

Operating margin, €/year:

| | Occupancy −10 pt | Base | Occupancy +10 pt |
|---|---|---|---|
| ADR −10% | 8,552 | 10,967 | 13,382 |
| ADR base | 10,588 | 13,354 | 16,120 |
| ADR +10% | 12,624 | 15,741 | 18,858 |

## STR / MTR / LTR, before financing

| Mode | Rent received | Net before tax | Tax | Net after tax | STR premium |
|---|---|---|---|---|---|
| STR | 29,288 | 13,354 | 6,150 | 7,204 | |
| MTR transitorio, furnished, bills included: €1,050/month, 1.5 months empty | 11,025 | 5,765 | 2,315 | 3,450 | +109% |
| LTR 4+4: €800/month | 9,600 | 7,460 | 2,016 | 5,444 | +32% |
| LTR 3+2 canone concordato: €700/month | 8,400 | 6,260 | 840 | 5,420 | +33% |

Rents [ESTIMATED]: OMI range for the zone cross-checked with current ads; owners' costs per mode are IMU, insurance, maintenance, plus condo and bills where the owner keeps them. Tax: cedolare secca on long lets is 21%, and 10% for 3+2 contracts in qualifying comuni ([D.Lgs. 23/2011 art. 3 c.2](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2011-03-14;23~art3!vig=2026-11-25)) — last verified: 2026-11. Whether Padova qualifies is unverified until checked, and the transitorio is taxed at 21% here because the reduced-rate comma does not name it.

STR beats the long lets by about a third after tax, just above the 25–30% bar: the premium is real but thin for the extra work and the regulatory risk. With the mortgage, no mode pays: the 4+4 would leave −€3,501 a year after tax. The financing is the problem, not the mode.

## Score, risks and limits

**Potential score: 80/100, strong** (`score-output.txt`). Profitability 30/30, robustness 25/25, demand 14.1/20, regulation 5/15 (unverified), asset and seasonality 6.1/10. The score rates the flat before financing and tax; the cash flow after the mortgage and tax disagrees with the band, and it decides the verdict. Asset fit 0.7 was asked of the buyer: it is not in the handoff block.

- **Regulation:** unverified in the market report. CIN, condo rules and comune rules must be confirmed before the deed.
- **Rates:** 2026 text; 2027 to re-check (TUIR art. 207–208 amended); the 3+2 reduced rate for Padova unverified.
- **Limits:** ADR and occupancy are market estimates, not booking history; average stay and utilities are estimates; no vacancy for works or a slow first winter beyond the year-1 ramp-up.
