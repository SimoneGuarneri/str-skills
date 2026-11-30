# Global fallback

Country layer for a Subject outside Italy (ADR-0001). It holds no rules: it is the checklist of what to look up locally. Cite each answer with an official source (national or city government site) and the date read. Anything not confirmed makes the regulation category `unverified`.

## Regulation category (score input)

The same four values as `score.py`: `verified_clear`, `verified_limits`, `unverified` (the default), `critical_limits`. If `str-compliance-check` is installed, run it first.

Look up, for the Subject's city:

1. **Registration or licence**: whether a national or city registration number is needed and must appear in listings. In the EU, Regulation (EU) 2024/1028 sets common registration rules applying from 20 May 2026; check the national implementation. https://eur-lex.europa.eu/eli/reg/2024/1028/oj (last verified: 2026-11)
2. **Night caps** for entire-home lets, and primary-residence requirements.
3. **Zoning bans or licence freezes** in central districts.
4. **Building rules**: condo, HOA or co-op bylaws, leasehold terms, and, for rent-to-rent, the lease clause on subletting.
5. **Tourist or occupancy tax**: who collects it (often the platform). Keep it out of revenue and costs.
6. **Business classification**: when short lets count as a business (VAT, business rates), so `str-deal-analyzer` can handle tax.

## MTR and LTR references

- Long-term rent: the national statistics office or housing agency rent index for the area, plus 3–5 current long-let ads for similar flats, labelled REAL with the date.
- Medium-term: furnished monthly lets (corporate housing, student lets) in the same zone, minus expected vacancy between contracts (ESTIMATED).
- Note any rent control or tenant-protection rule that changes the LTR risk.

## Seasonality

The national statistics office's monthly nights in tourist accommodation by region or city. In the EU, Eurostat publishes monthly nights by NUTS 2 region (dataset `tour_occ_nim`, https://ec.europa.eu/eurostat). Use the shape, not the level.

## Data coverage

InsideBnB covers many cities outside Italy: check https://insideairbnb.com/get-the-data/ before falling back to pasted comps.
