# str-skills

Agent skills for short-term rental hosts and investors. The terms follow CasaData's vocabulary where the two overlap.

## Property and market

**Subject**:
The property a skill works on: type, bedrooms, bathrooms, guests, size in m², address or zone.
_Avoid_: target property, my house

**Zone**:
The area the comps are drawn from: a micro-zone or neighbourhood, or a pin and a radius.
_Avoid_: area, search radius

**Comp**:
One listing near the Subject, used as a benchmark. Missing values stay empty, never estimated.
_Avoid_: comparable, competitor

**Platform**:
A site where guests book: Airbnb, Booking.com, Vrbo, the host's own site.
_Avoid_: OTA, channel (except in "channel mix")

## Metrics

**ADR** (average daily rate):
Room revenue / nights sold.

**Occupancy**:
Nights sold / nights available, always normalised to 365 nights or to the nights the property is deliberately open.

**RevPAR**:
ADR × Occupancy. The figure to compare two properties or two scenarios on.

**Break-even occupancy**:
The occupancy at which the operating margin is zero. The distance between it and the expected occupancy is the deal's margin for error.

**Potential score**:
A 0–100 summary of a deal, built from five weighted parts (profitability, robustness, demand, regulation, asset and seasonality). Always shown broken down. It comes from `score.py`.

**Rental mode**:
STR (short-term, under 30 nights), MTR (medium-term, 1–18 months: students, workers on assignment), LTR (long-term, 4+4 or 3+2 contracts).

## Process

**Blind estimate**:
The user's own guess at ADR, occupancy and revenue, asked for before any data is shown, then compared with the result.

**Source label**:
Every figure in a report is tagged REAL (from a named source) or ESTIMATED (an assumption, with the reason).

**Handoff block**:
The YAML block `str-market-research` hands to `str-deal-analyzer`. It is defined in `shared/str-math.md`.

**Country layer**:
The country-specific reference files a skill loads after its generic workflow: `italy*.md` or the `italy/` folder, else `global.md`.

## Italy

**CIN** (Codice Identificativo Nazionale):
The national ID every short-term rental unit must display in listings and at the entrance.

**CIR** (Codice Identificativo Regionale):
A regional ID that predates the CIN. Some regions still issue it as well.

**Alloggiati Web**:
The Polizia di Stato portal where guests' identities must be sent within 24 hours of arrival.

**ISTAT reporting**:
Monthly arrivals and nights sent through the region's own portal (Ross1000, Turismo5, etc.). The list is in `str-compliance-check`.

**Cedolare secca**:
The flat tax on residential rental income for private individuals. It applies to short-term rental income below the business threshold.

**Business threshold**:
The number of units above which short-term renting counts as a business activity (partita IVA, ordinary tax). The figure and its source are in `str-compliance-check`.

**Tourist tax** (imposta di soggiorno):
A per-guest, per-night tax set by each comune. The host collects it and passes it on: it is neither revenue nor a cost.
