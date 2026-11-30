# Data sources: what they really say

When two sources disagree, the one higher in its tier's reliability order wins, and the report explains the gap. Every figure taken from a source gets the label REAL with the source name and its date ("InsideBnB, 2026-09 snapshot").

## Zero-dependency tier

Works for anyone, no account, no key.

### InsideBnB (open data)

Scraped Airbnb listings, published per city, roughly quarterly, under CC BY 4.0: credit "Inside Airbnb" in the report. Download page: https://insideairbnb.com/get-the-data/

**Italian coverage** (last verified: 2026-11, latest snapshot in brackets):

| Entry on the site | Region | Snapshot |
|---|---|---|
| Bergamo | Lombardia | 2026-09 |
| Bologna | Emilia-Romagna | 2026-09 |
| Florence | Toscana | 2026-09 |
| Milan | Lombardia | 2026-09 |
| Naples | Campania | 2026-09 |
| Puglia | Puglia (whole region) | 2026-09 |
| Rome | Lazio | 2026-09 |
| Sicily | Sicilia (whole region) | 2026-09 |
| Trentino | Trentino-Alto Adige | 2026-09 |
| Venice | Veneto | 2026-09 |

Puglia, Sicily and Trentino are region-wide files: filter by `neighbourhood_cleansed` (the comune) or by coordinates before using them. Any other Italian city has no InsideBnB file: use pasted comps.

**Files per city**: `listings.csv.gz` (detailed listings), `calendar.csv.gz` (365 days ahead per listing), `reviews.csv.gz`, plus `neighbourhoods.geojson` for the zone boundaries. The full column list is in the data dictionary linked from the site.

**How to read `listings.csv.gz`** (one row per listing):
- Filter: `room_type == "Entire home/apt"`, `accommodates` within ±1 of the Subject, `bedrooms` equal, and inside the Zone (`neighbourhood_cleansed`, or `latitude`/`longitude` within the radius).
- Keep only listings that are actually trading: `number_of_reviews_ltm` ≥ 3 (reviews in the last 12 months) and `availability_365` > 0.
- `price` is the nightly **asking price on the scrape date** for the next available night, not an achieved rate: use it as a positioning signal, not as ADR.
- `estimated_occupancy_l365d` and `estimated_revenue_l365d` (present in recent snapshots) come from InsideBnB's review-based model: reviews ÷ an assumed 50% review rate × the average stay (3 nights by default, or the minimum stay if higher), **capped at 70%**. So occupancy above 70% never appears, and a listing with few reviews looks empty. Treat both as a floor-ish market signal; label them REAL with "InsideBnB model" as the source. Method: https://insideairbnb.com/data-assumptions/
- `license` holds the registration code where the host published it: a share of empty values in an Italian zone hints at enforcement risk.
- **Supply growth**: compare listing counts for the Zone between the latest snapshot and the one 12 months earlier ("show archived data" on the download page). This feeds `supply_growth_pct`.

**How to read `calendar.csv.gz`**: `available == "f"` means booked **or** blocked by the host; the two look the same. Read it as an upper bound on occupancy for the next weeks, never as bookings, and never for far dates (most hosts block or leave the far calendar open).

### Comps the user pastes

For cities InsideBnB doesn't cover, or to check its figures. Ask the user to search Airbnb or Booking.com for the Subject's guests and dates in three periods (a high-season week, a low-season week, a weekday mid-season) and paste, per listing: title or ID, zone, guests, bedrooms, nightly price shown, review count, rating, and the link.

- Prices shown are **asking prices**, not achieved rates. Unsold nights sit above what guests pay; expect ADR 10–25% below the asking median and say which correction you used (ESTIMATED).
- Pasted listings carry no occupancy. Take occupancy from InsideBnB for the nearest covered market, a paid export, or official statistics (below), and label the bridge as ESTIMATED.
- Review count is the best free proxy for activity: over the last 12 months, reviews × 2 × average stay ≈ nights sold (same logic as InsideBnB).
- Never store or republish what the user pastes beyond the report itself.

### Web search

For things no dataset has: event calendars (trade fairs, festivals, concerts), new hotels or residences opening in the Zone, municipal rules, building works, transport changes. Cite the page and the date read.

### Official tourism statistics (seasonality)

Arrivals and nights by month, by comune or province, from the national statistics office and the regional tourism observatory. They give the **shape** of the year when no STR dataset does: scale the monthly occupancy profile to the shape of official nights. Italian sources are in `italy.md`; elsewhere see `global.md`.

## Optional tier (paid exports the user already has)

Read them if given; never required.

| Source | Read these columns | Watch out for |
|---|---|---|
| **AirDNA** (MarketMinder export, Rentalizer) | ADR, occupancy, revenue, RevPAR per month; active listings and their year-on-year growth; filters by bedrooms | Occupancy is on **available** nights, not 365: a host open 3 months at 90% shows 90%. Renormalise to 365 (or to open nights) and say so. Revenue on listings with partial history is projected. New listings (<6–12 months) drag averages down. |
| **AirROI** (market metrics, comparables) | `occupancy`, `average_daily_rate`, `rev_par`, `revenue` per month, each with `avg, p25, p50, p75, p90`; `active_listings_count`; `ttm_*` per comparable | Its terms forbid publishing raw or listing-level data: quote aggregates (medians, quartiles) in the report, never the listing rows. |
| **Beyond** (market analytics) | market ADR and occupancy by bedroom count, monthly seasonality curve, booking pace / pickup, lead time, length of stay | ADR is usually net of tourist tax but gross of platform fees: check the definition before subtracting fees, or you count them twice. Its "market" can be wider than the Zone. |
| **PriceLabs** (Market Dashboard export) | ADR and occupancy percentiles (25th/50th/75th/90th) by month, future occupancy (pacing), length of stay, listing count by bedrooms | Future occupancy is bookings so far, not a forecast. Percentile ADR is per bedroom class: match the Subject's. |

If two paid sources disagree, give the range and pick the one whose definitions you could check.

## Contaminations to check on every series

Write each one found in the report, even when it changes nothing.

- **One-off events**: a year with a large event (Olympics, Jubilee, a major fair moved to the city) inflates ADR and occupancy. Isolate it and show the figure without it.
- **Partial season**: data covering only high season, projected to a year, can double the estimate. Typical on the coast.
- **Base-year anomalies**: series starting in 2021–2022 sit on a post-Covid rebound.
- **New supply**: hotel or residence openings, or a listing boom (supply growth above ~15%/yr).
- **Rule changes**: caps on nights, licence freezes, registration enforcement. A strong history in a market about to tighten is not predictive.

## When the data is not enough

Don't fill gaps with plausible numbers. In order:

1. Ask the user for the missing figure, saying exactly what and where to find it.
2. Use the user's own track record on a similar unit, labelled as such.
3. Give a range instead of a point, and use the low end in the conservative scenario.
4. Search the web, citing the source.

With no price reference and no occupancy reference for the Zone, say the analysis cannot be done.
