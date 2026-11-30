---
name: str-market-research
description: STR market research for one property or zone - expected ADR, occupancy, seasonality, scenarios and a 0-100 score, from public data, pasted comps or AirDNA-type exports (even with a price and 'worth it?'), asking the user's own estimate first. Use for 'is this a good Airbnb investment', 'how much could it earn', rent-to-rent feasibility, an oversaturated zone. Own ADR and occupancy known, only net or tax asked - str-deal-analyzer. IT - quanto rende casa su Airbnb, analisi di mercato.
---

# STR market research

Answers one question: **how much will this property earn per year as a short-term rental, and is the deal worth it?** The output is a report that shows how each number was reached, so the reader can challenge the steps instead of trusting the total.

Two rules carry the whole skill:

1. **The blind estimate comes before any data.** The user's own guess is a data point only while it is unanchored. Asked after the numbers, it is an echo.
2. **Every figure is traceable.** Each number carries a **source label**: REAL (from a named source, with date) or ESTIMATED (an assumption, with the reason beside it). A figure computed from inputs takes the weakest label among them. A report that mixes real data and guesses without saying which is worse than no report.

Shared files (copied in by `tools/sync_shared.py`, never edited here):
- `shared/str-math.md`: every formula, the comps rules, ramp-up, scenarios, costs, score rubric, handoff block
- `shared/scripts/score.py`: the potential score
- `shared/disclaimer.md`: goes at the top of the report
- `shared/style-rules.md`: prose rules for the report text

Write in the user's language. Use the steps in order; the value sits in steps 2 and 6.

## 1. Intake

Ask only what is missing, in one block.

**Subject**: city, zone (neighbourhood or address, distance to the main draw: centre, station, beach, campus), type, m², bedrooms, bathrooms, guests, floor and lift, outdoor space, AC, parking, condition, anything premium or penalising (busy street, no lift, shared courtyard).

**Deal type**, which decides the fixed costs:
- **own**: already owned; no rent, no purchase price
- **buy**: purchase price, closing costs, renovation budget, financing if any
- **rent-to-rent**: rent asked, contract length, who pays utilities and condo fees, and whether the landlord allows short-term subletting in writing

**Constraints known so far**: condo rules, comune limits, registration status (in Italy: CIN).

Missing pieces don't block the run: each one goes into the report's limits section.

Done when: Subject, Zone and deal type are known, and every missing item is listed.

## 2. Blind estimate

Before opening any data, ask for the user's own figures. Plain questions, no ranges suggested, no comment on the answers:

- average nightly rate over the year, and in high and low season
- annual occupancy (%)
- annual gross revenue
- the typical guest and where they come from
- the two or three main risks they see, and what they are least sure about

If the user's message already holds data (an export, pasted comps), still ask first: say you have it, but hold every figure you would compute from it (converted occupancy, averages, a revenue range) until the answers are in. Data-quality problems you can name without numbers.

Record the answers verbatim. If the user declines, accept it, skip the comparison in step 6, and state "no blind estimate given" in the report. One short sentence explaining why it helps is enough; never insist.

Done when: the answers are recorded, or the refusal is.

## 3. Data gathering

Read `references/data-sources.md` before touching any source. It holds the zero-dependency path (web search, InsideBnB, pasted comps, official tourism statistics), what each optional paid export means, and the contaminations to check.

Pick the strongest tier available:
1. A paid export the user already has (AirDNA, AirROI, Beyond, PriceLabs): read it, note its definitions.
2. InsideBnB, if the city is covered (list in the reference).
3. Comps the user pastes from Airbnb or Booking.com search results, plus web search for seasonality, events and supply.

For any Subject, also gather monthly seasonality (a source, not a guess) and the long-term and medium-term rent for the Zone (for Italy, OMI: see the country layer).

If there is no price reference **and** no occupancy reference for the Zone, stop and say so: the analysis cannot be done honestly. Ask for exactly what is missing and where to get it.

Done when: there are 5–10 usable comps or a market figure from a named source, a monthly profile with a source, and an MTR/LTR rent reference.

## 4. Country layer

- Subject in Italy: read `references/italy.md` (regulation category for the score, CIN, contract types, OMI rents, tourist tax).
- Elsewhere: read `references/global.md` and work through its checklist.

If `str-compliance-check` is installed, run it on the Subject and use its result for the regulation category. If not, use the country file and mark anything not confirmed with an official source as `unverified`.

## 5. Analysis

Apply `shared/str-math.md` in full. Compute in Python, not in your head, and keep the script so a changed assumption reruns in one line. The analysis contains:

- comps table (5–10 kept, excluded ones with reasons)
- monthly profile: ADR and occupancy per month, revenue as the sum of 12 months
- year 1 with ramp-up and steady state, as separate rows
- conservative, base and optimistic scenarios built from changed assumptions
- gross to net, every line labelled; tourist tax excluded and said so
- break-even occupancy, setup cost, payback
- 3×3 sensitivity on operating margin
- STR / MTR / LTR comparison (for rent-to-rent, MTR and LTR mean subletting on those terms: say if the lease forbids it)

Tax: give the margin **before tax** unless the user names their regime. Tax regimes belong to `str-deal-analyzer`.

Done when: every row above exists in the working notes, and every figure has a source label.

## 6. Compare and second interview

Two moves, in order; the report waits for both.

**6a. Show the gap.** Put the blind estimate next to the base scenario: ADR, occupancy, gross revenue, as absolute and % differences. Explain each gap in concrete terms (seasonality, comp choice, forgotten costs, year-1 ramp-up). Say plainly where the user's knowledge beats the data: a building site next door, a repeat corporate guest, a comp they know is not comparable.

**6b. Ask about the result**, one topic at a time, only the ones that matter:
- each ESTIMATED cost line (cleaning, linen, maintenance, setup), with the number in front of them
- local factors the data can't see: new supply, works, recurring events, the building's reputation
- comps: any to drop, any missing
- the score and its weakest part; the rent or price at which they would say yes
- whether they revise their blind estimate, and why

If they bring grounded corrections, update the assumptions and rerun steps 5 and 7 before writing. If they hold a view the data does not support, keep both readings in the report; don't flatten either.

Done when: every ESTIMATED cost has been confirmed or corrected, and the numbers reflect the corrections.

## 7. Score

```bash
python shared/scripts/score.py --example > score-input.json   # fill in the values
python shared/scripts/score.py score-input.json
```

Inputs come from step 5 (base scenario, steady state) and step 4 (regulation). Bands and rubric are in `shared/str-math.md`.

- Always show the five parts, never the total alone.
- Give the **lever** that moves it, quantified by rerunning the script: "rent at €750/month → 47/100".
- If one part is zero, or the conservative scenario does not cover fixed costs, say so in the verdict even if the total looks fine.

## 8. Report

Read `references/report-structure.md` for the sections, the 3-page rule and the comparison page. Put the disclaimer from `shared/disclaimer.md` at the top, in the user's language. Name the regulation risk even when it is clear.

Markdown is the default. For a PDF, offer it once:

```bash
python scripts/build_pdf.py report.md report.html [report.pdf]
```

It renders the Markdown into `assets/report_template.html`, and makes the PDF only if Playwright is installed; otherwise it says so and leaves the HTML to print from a browser.

## 9. Handoff

End the report with the `str_handoff` YAML block exactly as defined in `shared/str-math.md`, filled from the base scenario, steady state. Show the block in your reply as well, not only in the saved file: the user copies it from the chat. Then offer `str-deal-analyzer` for financing, tax regime and purchase-price questions: "If you have `str-deal-analyzer`, paste this block into it."

## Worked example

`examples/synthetic-bologna/`: a rent-to-rent 1-bedroom flat with pasted comps, the full report, the score input and output, and the handoff block. All data is invented.
