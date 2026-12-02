---
name: str-deal-analyzer
description: One short-term rental from gross to net once the property's own ADR and occupancy are known (from the user or a str_handoff block, not a raw market export) - Italian tax, break-even occupancy, payback, sensitivity, STR vs MTR vs LTR, verdict. Use it even for a single figure like break-even or payback. Also 'what's my net', adding an apartment, mortgage numbers. IT - conto economico, cedolare secca o forfettario, conviene affitto breve o 4+4. No ADR yet - str-market-research.
---

# STR deal analyzer

Takes one property from **gross to net**: every cost line, the financing, the tax, then break-even occupancy, payback, the 3×3 sensitivity, three scenarios, the STR / MTR / LTR comparison and a verdict with the **lever** that changes it.

Three rules carry the skill:

1. **Market figures come from the user or the handoff block.** ADR and occupancy are inputs, never your estimates. When one is missing, ask for it, or offer `str-market-research` to work it out. Costs are different: when the user can't give one, assume it and label it ESTIMATED with the reason.
2. **Every figure carries a source label**: REAL (from a named source) or ESTIMATED (an assumption, reason beside it). A computed figure takes the **weakest label** among its inputs.
3. **Tax uses only the rates the references hold**, each with its source and `last verified` date. Any other rate is "unverified: ask a commercialista", and that figure stays before tax.

Shared files (copied in by `tools/sync_shared.py`, never edited here):
- `shared/str-math.md`: formulas, cost list, scenarios, sensitivity, rental-mode comparison, handoff block
- `shared/scripts/score.py`: the potential score
- `shared/disclaimer.md`: goes at the top of every report

Write in the user's language. Keep Italian legal terms as they are (cedolare secca, transitorio, canone concordato) and gloss each once.

## 1. Intake

If a `str_handoff` block is pasted, read it first: it gives `adr`, `occupancy`, `ramp_up_year1`, the subject and the source labels. Ask only for what the deal adds.

Ask in one block, only what is missing:

- **Market**: ADR and occupancy (base scenario, steady state) and where each comes from.
- **Deal type**: own (setup only); buy (price, closing costs from the notary's quote, setup, down payment or loan-to-value, rate, term); rent-to-rent (monthly rent, and the landlord's written consent to sublet short-term).
- **Costs**: platform fee from the account terms, cleaning per turnover, average stay, any cleaning fee the guest pays, linen, utilities and internet, condo fees, waste tax, property tax, software, insurance, maintenance reserve, setup.
- **Tax**: the country; in Italy, the regime used or considered and how many apartments the user lets short-term this tax year, this one included.
- **Alternatives**: monthly rent for MTR (transitorio, students) and LTR (4+4, 3+2), and the expected empty months.

Three shapes of request change the intake:

- **"Don't ask"**: assume the missing costs, label them ESTIMATED, list every assumption in the report. ADR and occupancy are still never assumed.
- **ADR or occupancy missing**: compute what the given numbers allow (mortgage payment, cash invested, the yearly revenue needed to cover the known costs and the mortgage), then ask for the two figures or offer `str-market-research`.
- **Narrow question** (break-even only, payback only, one sensitivity): answer it from the numbers given, then offer the full analysis in one sentence.

Done when: ADR and occupancy have values and labels, and every other input has a value and a label or is listed as missing.

## 2. Country layer

- **Italy**: read `references/italy-tax.md` (regimes, tax base, threshold count, withholding, the 2027 change) and `references/rental-modes.md` (contract types, rent references, tax on long lets).
- **Elsewhere**: read `references/global.md`. Tax goes in only with a rate and base the user sources; otherwise the report stops before tax.

## 3. Compute

Compute in Python, never in your head. A narrow question or a missing ADR takes a one-line calculation; the analysis takes the script, which refuses to run without ADR and occupancy:

```bash
python scripts/deal_calc.py --example > deal.json   # fill it in; --help lists every key
python scripts/deal_calc.py deal.json
```

It prints the gross-to-net table with labels, key figures (break-even with and without the mortgage, cash invested, payback, principal repaid, score inputs), scenarios, sensitivity, the mode comparison and **flags**.

- Handoff to input: `adr`, `occupancy` and `ramp_up_year1` as they are; each `sources` entry becomes a `src` label.
- Scenarios: pass the conservative and optimistic ADR and occupancy when the user or a market report has them. Otherwise the script applies a default stress, which the report labels ESTIMATED.
- Year 1: set `ramp_up_year1` (0.6–0.8, per `shared/str-math.md`) for a new listing only.
- Closing costs and property tax are figures from the notary and the commercialista: the references hold no purchase-tax or IMU rates.

Done when: the script runs clean and every flag it prints has a sentence in the report.

## 4. Tax (Italy)

Apply `references/italy-tax.md`:

- Write the **threshold count** in words: "1 apartment: below the business threshold (more than 2 from tax year 2026)".
- 1–2 apartments: cedolare secca (21% on the designated unit, 26% on the other) on everything the guest pays, or IRPEF at the marginal rate the user gives.
- More than 2: business regime from 2026, including for someone who already had 3 or 4 units before. Give the figures before tax, say why, and send the regime choice (forfettario or ordinary) to a commercialista with the pre-tax figures.
- "Cedolare or forfettario?": the threshold count first, then the cedolare (and IRPEF with the user's rate), and the business-regime figure left to a commercialista.
- Rent-to-rent under the cedolare: the tax falls on gross receipts and the rent paid is not deducted. Say it; it often decides the deal.
- The 21% platform withholding is an advance on the tax, not an extra cost.
- For income from 2027, the same rates and threshold apply under new TUIR art. 207–208 (D.Lgs. 117/2026): cite them, see `references/italy-tax.md`.

Done when: the report names the regime and the threshold count, cites each rate with its source and date, or says why the figures stop before tax.

## 5. Score (handoff block only)

With a handoff block, rerun the score on this analysis:

```bash
python shared/scripts/score.py --example > score-input.json   # fill it in
python shared/scripts/score.py score-input.json
```

`margin_pct_base`, `occupancy_expected` and `occupancy_breakeven` come from the script's key figures; `comps_occupancy_median`, `supply_growth_pct`, `regulation` and `offpeak_revenue_share` from the block. `asset_fit` is optional in the block: use it when it's there, otherwise ask, or take it from the market report. Show the five parts, never the total alone.

The score rates the property before financing and tax. When the cash flow after the mortgage or the tax disagrees with the band, the verdict says so and the cash flow decides.

Without a handoff block, skip the score: demand and regulation are market research's job.

## 6. Verdict and lever

- One or two sentences: go, go with conditions, or no, on the figure that decides it: net after tax, or cash flow after the mortgage for a purchase.
- If the conservative scenario does not cover the fixed costs or the mortgage, the verdict can't be a plain "go".
- The **lever**: the one input that changes the verdict, quantified by rerunning the script ("a 45% down payment brings the base to +€176 a year after tax"). Look at price, rent, ADR, occupancy, down payment, regime and mode.
- STR beating the best alternative by less than 25–30%: say plainly that the extra work and the regulatory risk may not be worth it.

Done when: the verdict names its deciding figure, and the lever carries a number from a rerun.

## 7. Report

Markdown, in this order:

1. The disclaimer from `shared/disclaimer.md`, in the user's language.
2. Subject, deal type, date. Verdict and lever. The 4–6 figures that decide it (net after tax, cash flow after the mortgage, break-even against expected occupancy, cash invested, payback), each labelled.
3. Gross to net, line by line, with one line saying the tourist tax is excluded because it is collected and passed on.
4. Tax: the regime, the threshold count in words, each rule's source with its `last verified` date, and what is unverified.
5. Scenarios, year 1 if any, the 3×3 sensitivity.
6. STR / MTR / LTR, with the 25–30% rule in words.
7. Score (handoff only), risks, and limits: missing inputs, assumptions, unverified items.

Give the label legend once: REAL = from a named source, dated; ESTIMATED = assumption, reason given. A rule checked more than 12 months ago gets "⚠ verify: last checked YYYY-MM".

Done when: every figure in the report carries a label and every assumption is listed.

## Worked example

`examples/synthetic-padova/`: a purchase with a mortgage from a pasted handoff block, with the input, the script output, the score and the report. All data is invented.
