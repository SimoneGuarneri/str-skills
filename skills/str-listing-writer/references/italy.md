# Italy

Load for any Subject in Italy, after the generic workflow. These are the rules that change listing text. The full compliance picture (registration, police reporting, ISTAT, tax regime) is the job of `str-compliance-check`; if it is installed, point the host to it, never reproduce it here.

## CIN in every listing

**Rule.** Whoever rents a unit for tourist or short stays must show the CIN outside the building and state it "in ogni annuncio ovunque pubblicato e comunicato" (in every listing, wherever published). Source: [D.L. 145/2023, art. 13-ter, comma 6 (Normattiva)](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2023-10-18;145~art13ter). last verified: 2026-11

**Penalty.** Not showing it: €500 to €5,000 per violation, scaled to the size of the property, and the listing must be removed. Same source, comma 9. last verified: 2026-11

**What the skill does.**
- Ask for the CIN in intake step 1. It is the only admin field the skill asks for.
- Put a `CIN: <host's code>` line at the end of Other details to note on Airbnb and in About the property on Booking, in every language, and remind the host to fill any registration field the platform offers as well.
- No CIN yet: write the listing, leave the line as `CIN: [da inserire prima della pubblicazione]`, and tell the host plainly that publishing without it risks the fine above.
- Multi-unit: each unit has its own CIN. Each listing shows the CIN of the unit or units it covers.
- Some regions also issue a regional code (CIR). Show it too if the host has one; it never replaces the CIN.

## Tourist tax wording

**Rule.** The tourist tax (imposta di soggiorno) is set by each comune, per person per night, up to €5 a night in most comuni, with higher caps allowed in a few cities with very high tourist numbers. Source: [D.Lgs. 23/2011, art. 4, commi 1 and 1-bis (Normattiva)](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2011-03-14;23~art4). last verified: 2026-11

The amount, the maximum number of taxed nights, age exemptions and how it is collected differ per comune and change often. Never state a figure the host did not give in this run. Wording for Other details to note:

- IT: "L'imposta di soggiorno del Comune di <città> è di €<x> a persona a notte, per le prime <n> notti (esenti i minori di <età> anni). Si paga <in contanti all'arrivo / online prima dell'arrivo / è inclusa nel prezzo>."
- EN: "<City> charges a tourist tax of €<x> per person per night for the first <n> nights (under-<age>s are exempt). It is paid <in cash on arrival / online before arrival / included in the price>."

If the host does not know the figure, write the placeholder and tell them to check their comune's website. Do not look it up and present it as certain; if you search, label the figure with the comune page and date.

## Other Italy-specific text

- **Guest ID.** Guests' details go to the police through Alloggiati Web within 24 hours of arrival ([Polizia di Stato, Alloggiati Web](https://alloggiatiweb.poliziadistato.it/), last verified: 2026-11; how this applies to short lets is covered in `str-compliance-check`). Write: IT "Prima dell'arrivo ti chiederemo i documenti di tutti gli ospiti, come previsto dalla legge." / EN "Before arrival we'll ask for ID for every guest, as Italian law requires." Deadline and portal are in `str-compliance-check`.
- **ZTL.** In historic centres say whether the address is inside a limited-traffic zone and that driving in without a permit brings a fine. Ask the host; do not guess the boundary.
- **Stairs and lifts.** Many centro storico buildings have no lift. Say the floor and the step count in the Description if there is no lift.
- **Rubbish sorting** (raccolta differenziata): mention it in Other details if the host expects guests to sort.
- **Check-in hours**: 24-hour format in both languages.
