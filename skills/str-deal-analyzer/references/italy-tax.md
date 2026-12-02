# Italy: tax on short-term rental income

Load for every Subject in Italy. The rules come from `str-compliance-check` (`references/italy/national.md`), which owns them; the two rows on the tax base come from the same Agenzia delle Entrate page, read for this skill. Each rule keeps its source and `last verified` date. A rate or rule missing from this file is **unverified**: say so, send the user to a commercialista, and keep that figure before tax.

## Rules

| Rule | Detail | Source |
|---|---|---|
| **Cedolare secca** (flat tax, optional) | 26% on locazioni brevi income; **21%** for one unit the taxpayer designates in the tax return. Rates in force since 1 Jan 2024 (L. 213/2023) and still the text for 2026 income. Alternative: ordinary IRPEF | [DL 50/2017 art. 4 c.2](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2017-04-24;50~art4!vig=2026-11-25), [Agenzia Entrate](https://www.agenziaentrate.gov.it/portale/le-locazioni-brevi-e-la-cedolare-secca) — last verified: 2026-11 |
| **Cedolare base** | The whole amount the guest pays, services included, with no 5% lump-sum reduction and no costs deducted: platform fees and cleaning don't lower it. It replaces IRPEF and the regional and municipal surcharges on that income | [Agenzia Entrate](https://www.agenziaentrate.gov.it/portale/le-locazioni-brevi-e-la-cedolare-secca) — last verified: 2026-11 |
| **Sublet (rent-to-rent)** | The sublessor declares the receipts as *redditi diversi*; with the cedolare the tax falls on the gross receipts (*corrispettivi lordi*), so the rent paid to the landlord is not deducted | [Agenzia Entrate](https://www.agenziaentrate.gov.it/portale/le-locazioni-brevi-e-la-cedolare-secca) — last verified: 2026-11 |
| **Withholding by intermediaries** | Platforms and agents that collect the rent withhold **21%** of the gross as an advance (acconto) on the host's tax: a timing item, not a cost. On platform bookings under the 26% rate, 5% of the gross is left to pay with the return | [DL 50/2017 art. 4 c.5](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2017-04-24;50~art4!vig=2026-11-25) — last verified: 2026-11 |
| **Business threshold** | From tax year 2026: more than **2 apartments** let short-term in the tax year = presumed business, whoever runs them (so 3+ is a business). Until 2025 the limit was more than 4 | [L. 178/2020 c.595 as amended by L. 199/2025 art. 1 c.17](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-12-30;199), [Agenzia Entrate](https://www.agenziaentrate.gov.it/portale/le-locazioni-brevi-e-la-cedolare-secca), [Regione Piemonte](https://www.regione.piemonte.it/web/temi/cultura-turismo-sport/turismo/offerta-ricettiva/aggiornamento-sulle-locazioni-brevi-turistiche) — last verified: 2026-11 |
| **Above the threshold** | Business regime: partita IVA, business income taxation, SCIA, no cedolare secca on those lets. Which business regime fits (forfettario or ordinary): ask a commercialista | [Agenzia Entrate](https://www.agenziaentrate.gov.it/portale/le-locazioni-brevi-e-la-cedolare-secca) — last verified: 2026-11 |
| **Tourist tax** | Collected from guests and passed on: neither revenue nor cost. Whoever collects the rent (host or intermediary) is responsible for it and files the annual return by 30 June of the following year | [DL 50/2017 art. 4 c.5-ter](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2017-04-24;50~art4!vig=2026-11-25), [D.Lgs. 23/2011 art. 4](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2011-03-14;23) — last verified: 2026-11 |

### Change on 1 January 2027

D.Lgs. 19 June 2026 n. 117 (new Testo unico delle imposte sui redditi) applies from 1 Jan 2027 (art. 377). Art. 376 repeals DL 50/2017 art. 4 commi 1, 2, 3, 4 (first period), 5, 5-bis, 5-ter (first and second periods), 6 and 7, and L. 178/2020 art. 1 c.595. The rules move, unchanged in substance, to Capo III "Regime fiscale delle locazioni brevi":

- **Art. 207:** definition (up to 30 days, natural persons, outside a business); cedolare secca 26%, reduced to 21% on one unit named in the tax return (c.2), also for sublets and the comodatario (c.3); the regime only for not more than 2 apartments, from tax year 2026 (c.4)
- **Art. 208:** intermediary duties, the 21% withholding as an advance (c.2), data to the Agenzia by 30 June, tourist-tax responsibility

Sources: [GU n. 152 of 3 Jul 2026, S.O. 26 (PDF)](https://www.gazzettaufficiale.it/eli/gu/2026/07/03/152/so/26/sg/pdf), [Normattiva, original text](https://www.normattiva.it/eli/id/2026/07/03/26G00131/ORIGINAL) — last verified: 2026-12. Text in force from 1 Jan 2027 read in full: same rates, same 2-apartment threshold (from tax year 2026), same 21% withholding and 30 June data deadline; tourist-tax responsibility and the annual return are in art. 208 c.4 ([MEF, Def, text in force from 1 Jan 2027](https://def.finanze.it/DocTribFrontend/getAttoNormativoDetail.do?ACTION=getArticolo&id={D0F9C7A0-0000-C518-B9A1-B2800D24BB1A}))

The table above holds for 2026 and 2027. For income from 2027 cite art. 207–208 instead of DL 50/2017 art. 4.

## The threshold count

Count every apartment the taxpayer lets short-term in the tax year, anywhere in Italy, this one included. Write the count in words in the report:

- "1 apartment: below the business threshold (more than 2 from tax year 2026)."
- "2 apartments: below the threshold; the 21% rate covers one of them, the other pays 26%."
- "3 apartments: above the threshold from tax year 2026, before any new one is added. Business regime: no cedolare secca, partita IVA, regime choice with a commercialista."

Someone with 3 or 4 apartments was under the old limit (more than 4) until 2025: name the change, since they may not know it. How the threshold counts: **per taxpayer (persona fisica)**, not per household. Every unit you own or hold a real right on and that is let short-term counts as **one full unit** for each co-owner, whatever the share and whoever signs the contracts. Spouses count separately. So co-owners of one flat can fall into different regimes: the flat may be one sibling's 1st unit and the other's 3rd (last verified: 2026-12 (owner); secondary sources). Lending a unit to someone else on comodato makes the comodatario the one who lets it (TUIR art. 207 c.3), so it counts on their side. Using that only to stay under the threshold may be challenged as *abuso del diritto*: unverified — check with a commercialista.

## Regimes: what the skill computes

| Regime | When | Computation |
|---|---|---|
| `cedolare_21` | The only short-let unit, or the one designated in the return | 21% of everything the guest pays |
| `cedolare_26` | Any other unit, below the threshold | 26% of everything the guest pays |
| `irpef` | The user's alternative to the cedolare | The **marginal rate the user gives** (their commercialista's figure, surcharges included), on the full gross by default. This file holds no IRPEF brackets and no IRPEF base: the full gross is an upper bound. With the commercialista's deductible items, use `"base": "margin"` |
| `business` | More than 2 apartments from 2026, or a let run as a business | Not computed. Give the pre-tax figures (gross, costs, operating margin, setup) the commercialista needs |

**"Cedolare or forfettario?"** The forfettario is a business regime, so it only arises when the activity is a business: above the threshold, or run as one. Give the threshold count first. Then compute what this file allows (cedolare, and IRPEF if the user has a marginal rate) and leave the business-regime figure to a commercialista. Quote no forfettario rate or coefficient.

**Rent-to-rent.** With the cedolare, the tax is on the gross receipts while the margin is what's left after rent: a thin margin can turn negative after tax. Say it in the verdict. Under ordinary IRPEF instead, sublet receipts are *redditi diversi* and the rent paid to the owner (and other costs specific to the let) can be deducted; with the cedolare nothing is deducted. Show both when the margin is thin and send the choice to a commercialista ([Agenzia Entrate](https://www.agenziaentrate.gov.it/portale/le-locazioni-brevi-e-la-cedolare-secca), [ecnews.it](https://www.ecnews.it/fiscale/fisco-e-patrimonio/imposte-sul-reddito/deducibilita-dei-costi-nelle-locazioni-turistiche-e-brevi/)) — last verified: 2026-12 (owner)

## Not in this file: unverified

Mark each as unverified and refer it to a commercialista (or the notary, for purchase costs) when it matters:

- IRPEF brackets, the IRPEF base for locazioni brevi, deductions
- Forfettario rates, profitability coefficients, social contributions, VAT
- Mortgage interest deductibility
- IMU and purchase taxes: use the figure from the commercialista or the notary as a cost line, never a rate
