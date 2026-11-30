# Italy

Country layer for a Subject in Italy, loaded after the generic workflow (ADR-0001). Every rule has an official source and a `last verified` date; anything checked more than 12 months ago goes into the report with "⚠ verify: last checked YYYY-MM".

## Regulation category (score input)

`score.py` takes one of four values. Decide it from documents and official sources, never from memory. If `str-compliance-check` is installed, run it first and use its result.

| Category | When |
|---|---|
| `verified_clear` | Every item below confirmed from an official source or a document the user holds, and none limits the model |
| `verified_limits` | Confirmed, and a limit applies that the numbers already absorb: a cap on nights, an extra registration, a condo rule on check-in hours |
| `unverified` | Any item below not yet confirmed. The default. |
| `critical_limits` | A confirmed rule that breaks the model: no new short-term lets in the Zone, condo rules that forbid them, a lease that forbids subletting |

Items to confirm:

1. **CIN**: every unit let short-term needs the national ID code, shown in each listing and at the entrance, requested through the Ministry of Tourism database (BDSR). Missing CIN: fines of €800–8,000. Source: art. 13-ter DL 145/2023, converted by L. 191/2023, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2023-10-18;145 (last verified: 2026-11)
2. **Comune rules** for the Zone: bans or caps on new short-term lets in historic centres, night limits, extra registrations. Search the comune's site and its latest council resolutions; cite the act and its date.
3. **Regional rules**: some regions also issue a regional code (CIR) or require a start-of-activity notice. The region table is in `str-compliance-check`.
4. **Condo rules** (regolamento condominiale): a contractual rule can forbid non-residential use. Ask the user for the text.
5. **Rent-to-rent only**: the lease must allow short-stay subletting in writing. For a residential lease, subletting the whole unit needs the landlord's consent. Source: art. 2 L. 392/1978, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1978-07-27;392 (last verified: 2026-11)

The business threshold (the number of units above which short-term letting counts as a business) and the Alloggiati Web and ISTAT reporting duties live in `str-compliance-check`. Tax regimes (cedolare secca, business regime) live in `str-deal-analyzer`; this skill reports the margin before tax.

## Tourist tax

Imposta di soggiorno, set by each comune per guest per night. The host collects it and passes it on: neither revenue nor cost. Exclude it from gross to net and say so in one line. Source: art. 4 D.Lgs. 23/2011, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2011-03-14;23 (last verified: 2026-11)

## MTR and LTR references

The STR / MTR / LTR comparison needs a rent for the same flat on longer contracts.

**Long-term rent: OMI.** The Agenzia delle Entrate publishes a min–max rent in €/m² per month for each OMI zone, updated every semester. Find the Subject's zone on the map search (Geopoi), multiply by m², and label it REAL ("Agenzia delle Entrate – OMI, 1st semester 2026"). OMI lags the market in tight cities: cross-check with 3–5 current long-let ads in the Zone and show both.
- https://www.agenziaentrate.gov.it/portale/web/guest/schede/fabbricatiterreni/omi/banche-dati/quotazioni-immobiliari (last verified: 2026-11)
- Map: https://www1.agenziaentrate.gov.it/servizi/geopoi_omi/index.htm

**Contract types** under L. 431/1998, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1998-12-09;431 (last verified: 2026-11):

| Contract | Article | Term | Rent | Mode |
|---|---|---|---|---|
| Free market, "4+4" | art. 2 c. 1 | 4 years, renewed 4 | free | LTR |
| Agreed rent, "3+2" (canone concordato) | art. 2 c. 3 | 3 years, renewed 2 | within the local agreement's bands | LTR, lower rent, tax benefits |
| Transitional (transitorio) | art. 5 c. 1 | 1–18 months, reason stated | agreed-rent bands in large comuni | MTR: workers on assignment |
| University students | art. 5 c. 2–3 | 6–36 months | agreed-rent bands | MTR in university cities |

MTR annual net = monthly rent × 12 − expected vacancy between contracts (ESTIMATED: state the months). The comune's local agreement (accordo territoriale) sets the bands for 3+2, transitional and student contracts: search "accordo territoriale [comune]" and cite it.

For rent-to-rent, MTR and LTR mean subletting on those terms. If the lease does not allow it, the comparison is "STR or hand the flat back", and the report says so.

## Seasonality: official statistics

- **Istat**: arrivals and nights in accommodation establishments by month, by province and for many comuni, at https://esploradati.istat.it (search "movimento dei clienti negli esercizi ricettivi"). Figures lag by about a year.
- **Regional tourism observatories** often publish monthly data by comune sooner. Search "osservatorio turistico [regione] presenze mensili".

Use them for the shape of the year only: hotel and non-hotel nights move together, not identically.

## Recurring Italian contaminations

- Jubilee 2025 (Rome and pilgrimage routes): 2025 is not a base year there.
- Milano Cortina 2026 Winter Olympics (Milan, Cortina, Valtellina, Val di Fiemme): February–March 2026.
- Trade-fair cities (Milan, Bologna, Verona, Rimini): fair weeks drive ADR. Check next year's fair calendar; fairs move and skip years.
- Coastal and mountain markets: often closed 4–6 months. Normalise occupancy to open nights and say so.
