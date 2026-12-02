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
| **Reduced rate** | **10%** for contracts at canone concordato under art. 2 c.3 (3+2) and art. 8 L. 431/1998, which includes students living away from home (art. 5 c.2), for homes in the comuni of art. 1 c.1 lett. a–b DL 551/1988 and the other high-tension comuni (*ad alta tensione abitativa*) | same — last verified: 2026-11 |
| **Transitional and student contracts** | 10% applies when the contract is signed at canone concordato (within the accordo territoriale bands) in a high-tension comune; the law names 3+2 and art. 8 L. 431/1998 contracts, and transitorio and student contracts at canone concordato get 10% in practice. At a free rent, or outside those comuni: 21% | same; [FiscoeTasse, Nov 2026](https://www.fiscoetasse.com/new-rassegna-stampa/4685-cedolare-secc-affitti-concordati-2027-aliquote-all1-e-al-5-requisiti-e-agevolazioni.html) — last verified: 2026-12 (owner) |
| **Which comuni qualify** | The CIPE list ([Delibera CIPE 87/2003, annex (PDF)](https://ricerca-delibere.programmazioneeconomica.gov.it/media/docs/2003/E030087allegato.pdf)) plus regional supplements (e.g. [Regione Campania (PDF)](https://www.regione.campania.it/assets/documents/comuni-ad-alta-tensione-abitativa.pdf)). [Confedilizia](https://www.confedilizia.it/locazioni/elenco-comuni-ad-alta-tensione-abitativa/) keeps a combined list. Check the Subject's comune before using 10% | last verified: 2026-12 (owner) |
| **From 2027** | The long-let rules move into the new TUIR (D.Lgs. 117/2026, as amended by D.Lgs. 141 and 148/2026). **Art. 203 c.2:** 21% on the agreed annual rent; **10%** for contracts under art. 2 c.3 L. 431/1998 and art. 39 c.7–9 TUIR, in the DL 551/1988 comuni and the CIPE high-tension comuni. **Art. 205:** 10% also for lets to cooperatives or non-profits sublet to university students, in comuni with a disaster emergency in the five years before 28 May 2014, and in 2016-earthquake *zone rosse*. Art. 204 and 206 hold exclusions and procedure | [Def, art. 203](https://def.finanze.it/DocTribFrontend/getAttoNormativoDetail.do?ACTION=getArticolo&id={D0F9C7A0-0000-C518-B9A1-B2800D24BB1A}&codiceOrdinamento=0000000000002030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000&articolo=Articolo%20203), [Def, art. 205](https://def.finanze.it/DocTribFrontend/getAttoNormativoDetail.do?ACTION=getArticolo&id={D0F9C7A0-0000-C518-B9A1-B2800D24BB1A}&codiceOrdinamento=0000000000002050000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000&articolo=Articolo%20205) — last verified: 2026-12 |
| **Proposed for 2027 (not law)** | Art. 5 of the 2027 budget bill (presented 30 Oct 2026) would cut 10% to **5%**, and to **1%** for tenants under 36, for *new* canone concordato contracts signed in 2027 (rents 2027–2031); renewals and extensions excluded. May change in parliament: use 10% until the budget law is published | [FiscoeTasse, Nov 2026](https://www.fiscoetasse.com/new-rassegna-stampa/4685-cedolare-secc-affitti-concordati-2027-aliquote-all1-e-al-5-requisiti-e-agevolazioni.html) — last verified: 2026-12 (secondary source; re-check when the budget law is published) |

## Elsewhere

`references/global.md`: local contract types, rent control and the tax on long lets are look-ups, not rules held here.
