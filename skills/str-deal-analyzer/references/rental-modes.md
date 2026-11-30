# Rental modes: STR vs MTR vs LTR

The comparison answers one question: does the short-term premium pay for the extra work and the regulatory risk? STR is under 30 nights, MTR 1–18 months (students, workers on assignment), LTR a 4+4 or 3+2 contract. The formula and the 25–30% rule are in `shared/str-math.md`.

## Method

- **Before financing.** The mortgage is the same in every mode, so leave it out of the comparison. For rent-to-rent the rent paid runs in every mode: the script deducts it from each.
- **Net per mode** = rent received (12 months minus the expected empty months) − the owner's costs in that mode: whatever stays with the owner (property tax, insurance, maintenance, condo charges not passed on, utilities when bills are included). Label each ESTIMATED with the reason.
- **Tax** on the rent at each mode's rate when the rate is known; otherwise compare before tax and say so.
- **STR premium** = (STR net − mode net) / mode net, after tax when every rate is known. Under 25–30%: say plainly that the extra work and the regulatory risk may not be worth it.
- **Rents are inputs.** Ask the user, or point to the references below. A missing rent is a question, never an invented figure.
- **Rent-to-rent:** MTR and LTR mean subletting on those terms, which the lease must allow. If it doesn't, the comparison is "STR or hand the flat back": say so.

## Italy: contract types

Under L. 431/1998 ([Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1998-12-09;431)) — last verified: 2026-11

| Contract | Article | Term | Rent | Mode |
|---|---|---|---|---|
| Free market, "4+4" | art. 2 c.1 | 4 years, renewed 4 | free | LTR |
| Agreed rent, "3+2" (canone concordato) | art. 2 c.3 | 3 years, renewed 2 | within the local agreement's bands | LTR, lower rent, lower tax |
| Transitional (transitorio) | art. 5 c.1 | 1–18 months, reason stated | agreed-rent bands in large comuni | MTR: workers on assignment |
| University students | art. 5 c.2–3 | 6–36 months | agreed-rent bands | MTR in university cities |

The comune's local agreement (accordo territoriale) sets the bands for 3+2, transitional and student contracts: search "accordo territoriale [comune]" and cite the one used.

## Italy: rent references

- **OMI**: the Agenzia delle Entrate publishes a min–max rent in €/m² per month for each OMI zone, every semester. Find the zone on the [Geopoi map](https://www1.agenziaentrate.gov.it/servizi/geopoi_omi/index.htm), multiply by m², label it REAL ("Agenzia delle Entrate – OMI, 1st semester 2026"). OMI lags the market in tight cities: cross-check with 3–5 current ads in the Zone and show both. [OMI quotations](https://www.agenziaentrate.gov.it/portale/web/guest/schede/fabbricatiterreni/omi/banche-dati/quotazioni-immobiliari) — last verified: 2026-11
- **MTR**: furnished monthly lets in the Zone (student and corporate housing ads), minus the expected empty months between contracts (ESTIMATED: state the months).

## Italy: tax on long lets

| Rule | Detail | Source |
|---|---|---|
| **Cedolare secca on long lets** | **21%** of the annual rent agreed by the parties | [D.Lgs. 23/2011 art. 3 c.2](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2011-03-14;23~art3!vig=2026-11-25) — last verified: 2026-11 |
| **Reduced rate** | **10%** for contracts under art. 2 c.3 (3+2 canone concordato) and art. 8 L. 431/1998, for homes in the comuni of art. 1 c.1 lett. a–b DL 551/1988 and the other high-tension comuni (*ad alta tensione abitativa*) listed by CIPE | same — last verified: 2026-11 |
| **Transitional and student contracts** | Not named in the reduced-rate comma: whether 10% applies to them is unverified. Use 21% and ask a commercialista | same — last verified: 2026-11 |
| **Which comuni qualify** | Check the Subject's comune against the lists before using 10%; until then the 10% is unverified | same — last verified: 2026-11 |
| **Text in force** | Normattiva shows this article in force until 31 Dec 2026; what replaces it from 2027 is unverified | same — last verified: 2026-11 |

## Elsewhere

`references/global.md`: local contract types, rent control and the tax on long lets are look-ups, not rules held here.
