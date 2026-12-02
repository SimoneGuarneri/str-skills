---
name: str-compliance-check
description: Compliance checklist for a short-term rental, each item with its official source and last-verified date. Italy in depth (CIN, Alloggiati Web, in-person ID check, ISTAT regional portals, tourist tax, cedolare secca, business threshold, city rules); elsewhere a what-to-check list. Use for permits, registration, 'is my rental legal', and for quick yes/no rule questions too. IT - adempimenti affitti brevi, CIN, Alloggiati Web, tassa di soggiorno.
---

# str-compliance-check

The output is a **checklist, not advice**: every item says what, by when, where, and the official source with its `last verified` date. A rule the references can't source goes in as "unverified — check with the region/comune", never as fact.

## 1. Disclaimer first

Read `shared/disclaimer.md` and put its text, in the user's language, at the top of the output.

## 2. Pin down the Subject

Ask, in one message, only for the facts below that the user hasn't given. Each one changes the checklist; anything else (address, cadastral data, codice fiscale, names) is not needed, so leave it out.

| Fact | What it changes |
|---|---|
| Country | Italy layer or `references/global.md` |
| Region (or autonomous province Trento/Bolzano) | ISTAT portal, regional code (CIR), regional opening rules |
| Comune | Tourist tax, city restrictions |
| Type: whole unit let as locazione breve/turistica · casa vacanze · affittacamere · B&B · room in the host's own home | Regime: see the table at the top of `references/italy/national.md` |
| Apartments the same owner lets short-term this tax year, all of Italy | Business threshold: from 2026 more than 2 = business (SCIA, partita IVA, no cedolare secca) |
| Who runs it: owner or manager/agent; paid through a platform or direct | Withholding, who files Alloggiati Web, ISTAT and the tourist tax |
| Already done: CIN, regional code, Alloggiati credentials | Done items become "done: keep up" rows |

If the user doesn't answer one, go on with the most common case and list the assumption at the top of the output.

## 3. Load the country layer

- **Italy:** read `references/italy/national.md` in full. Then only the slices for this Subject: the region's row in `references/italy/istat-portals.md`; the comune's row in `references/italy/tourist-tax.md` (or its general rule plus "What to ask the comune"); the region and comune sections of `references/italy/city-rules.md`.
- **Anywhere else:** `references/global.md`. Say that this skill's verified rules cover Italy only.

The references are the only rule source. For a fact they lack, search official sites only (normattiva.it, gazzettaufficiale.it, the ministry, the region, the comune, the tax authority) and cite the page you read; if no official page confirms it, write "unverified — check with the region/comune". Platform help pages, PMS vendors and blogs are leads, never sources.

## 4. Build the checklist

Open the reply, right after the disclaimer, with one line: "Rules last updated: YYYY-MM. This skill is updated at the start of every month." Take YYYY-MM from the `Data last updated:` line at the top of `references/italy/national.md`. Outside Italy, add that the verified rules cover Italy only.

Four groups, in this order:

1. **Before listing**: regime check, regional registration/code, CIN, safety devices, SCIA if business, city authorisation or ban check, Alloggiati Web credentials, ISTAT portal access, tourist-tax registration.
2. **Per booking**: in-person identity check, Alloggiati Web, tourist tax collection, ISTAT entry where the region wants it per arrival, CIN in the listing.
3. **Periodic**: monthly (ISTAT, tourist tax payments) and yearly or longer (tourist tax return by 30 June, renewals such as Florence's five-year authorisation).
4. **Tax**: regime (cedolare secca 21/26% or IRPEF, or business), withholding by the platform, threshold count.

One table per group:

| # | What | Deadline | Where | Source |
|---|---|---|---|---|

- **Deadline** is concrete: "within 24 h of arrival", "by the 5th of the following month", "before the first ad".
- **Where** is the portal link from the reference row.
- **Source** is the reference row's link followed by `— last verified: YYYY-MM`, copied unchanged. An unverified row's Source reads "unverified — check with the region/comune" (or Questura, commercialista).
- A rule whose text changes before the income or stay it governs (2027 tourist-tax rates) gets both: the current rule with its date, and "unverified" for the later period.
- When a rate or rule depends on the accommodation type (B&B vs locazione breve, hotel vs extra-alberghiero) and the reference doesn't say which applies to this Subject, give the candidates and say the comune confirms which.
- State the threshold count in words: "1 apartment: below the business threshold (more than 2 from 2026)".
- Leave out duties that don't apply. List them once under **Not applicable**, with the reason, when the user might expect them (SCIA for a non-business host, the Florence ban for a unit outside zone A).

## 5. Flag stale rules

Any row whose `last verified` is more than 12 months before today gets **"⚠ verify: last checked YYYY-MM"**. On a saved checklist: `python scripts/flag_stale.py checklist.md`.

## 6. Close

End with three short lists:

- **Assumptions** you made in step 2.
- **To confirm locally**: every unverified row, with who to ask (region, comune, Questura, commercialista).
- **Coming changes** the references mention, e.g. the move of the locazioni brevi tax rules into the new TUIR on 1 Jan 2027, and the 2027 tourist-tax rates.

Write in the user's language. Keep Italian legal terms as they are (CIN, SCIA, SUAP, cedolare secca) and gloss each once.

Worked example: `examples/florence-one-apartment.md`.
