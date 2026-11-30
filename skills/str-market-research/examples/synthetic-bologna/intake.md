# Synthetic example: intake, blind estimate, pasted comps

Everything here is invented: the flat, the user, the comps, the "InsideBnB" and "OMI" figures. The labels show how a real run would tag them. No real listing data is reproduced (ADR-0003).

## Step 1: intake

**Subject**: 1-bedroom flat, Bolognina, Bologna. 45 m², 2nd floor with lift, 1 bathroom, sleeps 3 (double bed + sofa bed). AC in the bedroom only. No outdoor space, no parking. 12 minutes' walk to Bologna Centrale station, 8 minutes by bus to the trade-fair district. Street-facing living room on a bus route.

**Deal type**: rent-to-rent. Landlord asks €950/month on a 4+4 lease, condo fees included. Tenant pays utilities. Deposit 3 months (€2,850). Setup budget about €7,500 (furniture, linen, small works, photos).

**Constraints known**: the landlord "is fine with Airbnb" but nothing is written yet. Condo rules not seen. No CIN yet.

Missing, carried to the limits section: written sublet consent, condo rules text, the comune's current rules for the Zone.

## Step 2: blind estimate (verbatim)

> ADR around €110, maybe €130 in fair weeks and €85 in August. Occupancy 80%, Bologna is always full with the fairs and the university. Gross about €32,000. Guests: business people for the fairs, couples on a weekend, some parents visiting students. Risks: the street noise, and that the landlord changes his mind. Least sure about: August, and how many fair weeks there really are.

## Step 3: comps the user pasted

Searched Airbnb for 2 guests, entire place, 1 bedroom, Bolognina, three periods (a fair week in October, a mid-week in March, a week in August). Asking price is the mean of the three periods. Review count over the last 12 months read from the listing page.

| ID | Zone | Guests | Bedrooms | Asking €/night (mean) | Reviews 12m | Rating | Note |
|---|---|---|---|---|---|---|---|
| C1 | Bolognina | 3 | 1 | 100 | 46 | 4.82 | |
| C2 | Bolognina | 2 | 1 | 107 | 45 | 4.90 | |
| C3 | Bolognina | 4 | 1 | 110 | 48 | 4.88 | |
| C4 | Navile | 3 | 1 | 105 | 43 | 4.75 | |
| C5 | Bolognina | 3 | 1 | 115 | 48 | 4.93 | renovated, balcony |
| C6 | Bolognina | 2 | 1 | 98 | 40 | 4.61 | ground floor, busy road |
| C7 | Bolognina | 4 | 1 | 119 | 49 | 4.95 | professional host |
| C8 | Navile | 3 | 1 | 112 | 46 | 4.84 | |
| C9 | Bolognina | 5 | 2 | 149 | 51 | 4.87 | |
| C10 | Bolognina | 3 | 1 | 92 | 4 | 4.50 | listed 3 months ago |

## Other inputs (synthetic)

- "InsideBnB, Bologna, 2026-09 snapshot": entire homes, 1 bedroom, Navile district, 2–4 guests, ≥3 reviews in 12 months: 212 listings, median `estimated_occupancy_l365d` 64% (model capped at 70%). Same filter in the 2025-09 snapshot: 204 listings, so supply +4%/yr.
- "Regional tourism statistics, Bologna comune, 2025": monthly nights used for the seasonality shape. Peaks: May, October; trough: August.
- "OMI, 1st semester 2026, zone Bolognina": rent €15.5–19.0/m²/month → €700–855 for 45 m².
- Three furnished monthly lets in the Zone: €1,000, €1,050, €1,100 per month, bills included.

## Step 6b: second interview (summary)

- Cleaning at €35 per turnover and linen at €9: confirmed, the user has a quote from a local cleaner.
- Maintenance reserve 3% of gross: accepted.
- Platform fee 15%: the user will use Airbnb host-only fees; actual rate to be checked in the account. Kept at 15% (ESTIMATED).
- Comps: the user knows C6 and says the road is worse than this flat's. Kept: it is already the lowest ADR.
- Score: agrees the rent is the problem. Would say yes at €750/month.
- Revised blind estimate: "ADR €100, 72%, so maybe €26,000". Gap to base still +9% on gross: the user accepts the base scenario but keeps a more optimistic view on fair weeks.

No assumption changed, so no rerun was needed.
