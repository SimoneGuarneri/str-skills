# Multi-unit mode

For a residence, aparthotel, B&B, guesthouse or a building of flats. Airbnb has no "residence" object: each unit, or each group of identical units, is its own listing, and the listings must read as siblings of one property. Everything in the main workflow still applies; this file adds what changes with N listings.

## 1. Decide the listings before writing anything

**Group identical units, split the rest.** Two units share a listing only if a guest would not care which one they get: same layout, beds, guest count, size class, view class, floor situation and price. A kitchen vs no kitchen, 35 vs 50 m², a garden view vs a car park, a terrace: each splits.

Ask:
- Which units exist, and which are interchangeable?
- Are they already grouped as room types in the channel manager or PMS? Use those groups, or availability sync breaks.
- Does one unit have something the others lack (terrace, ground floor, best view)? It usually deserves its own listing and a higher price.

Show the host a grouping table and get a yes **before** writing copy. Regrouping after six listings are written is the most expensive mistake in this mode.

| Listing | Units | Type | m² | Sleeps | Beds | Different because |
|---|---|---|---|---|---|---|
| Garden Double | 1, 2, 3 | Room, no kitchen | 22 | 2 | 1 double | Garden view |
| Two-room Flat | 4, 5 | Flat | 48 | 4 | 1 double + sofa bed | Kitchen |

## 2. Shared and per-unit content

Write shared blocks once and reuse them word for word. Hosts edit them in one place and expect them to match.

| Field | Treatment |
|---|---|
| Neighbourhood, Getting around | Identical |
| Residence intro (first paragraph of Your property) | Identical |
| Other details to note | Identical (same tax, parking, check-in, rules) |
| Guest access | Shared skeleton plus one unit line (floor, kitchen or not, private outdoor space) |
| Description (≤500) | Per unit, visibly different |
| Rest of Your property (the unit tour) | Per unit |
| Titles | Per unit |

**Residence intro**, 3–5 sentences: what the property is (a small residence with N units, not a hotel), where it is and what the building is like, what every guest gets (parking, garden, reception hours, cleaning, Wi-Fi), and one honest line on what it is not (no restaurant, no daily cleaning, no 24-hour desk). Say "inside a residence" in each Description too. Guests who expected a standalone home leave the worst reviews.

## 3. Titles

Format `Unit name @ Property name`, then perks if there is room. The property name appears in every sibling title, spelled identically: that string makes the listings read as one property in search.

If it does not fit in 50, cut in this order: perks down to the single rarest one; a shorter unit name (`Two-room` for `Two-bedroom apartment`); only then abbreviate the property name, keeping it recognisable.

Six or more options per listing; all go through the script.

## 4. Siblings must not read as copies

Platforms push down listings that look duplicated. Before writing each unit, answer in one sentence: what does a guest get here that the sibling units do not have? Build its Description around that answer. Strongest differentiators: kitchen or not, guest count and layout, real m², view, floor and step-free access, private outdoor space.

Rewrite the opening, the capacity sentence and the unit tour per listing. Two Descriptions that differ only in a number mean those units belong in one grouped listing.

## 5. Checking N listings

One candidates JSON for the whole property, every item with a `listing` key and a label ending in ` - <field>`:

```json
{"items": [
  {"listing": "Garden Double", "label": "Garden Double - EN description", "text": "...", "limit": 500},
  {"listing": "Garden Double", "label": "Garden Double - Title 1", "text": "...", "limit": 50},
  {"listing": "Two-room Flat", "label": "Two-room Flat - EN description", "text": "...", "limit": 500}
]}
```

`check_limits.py` groups output by listing and prints DUPLICATE RISK for same-field texts that are 80% or more alike. Rewrite one of each flagged pair and re-run until clean.

## 6. Photos

Per listing: the unit's own best shot first (it is the search thumbnail and must show this unit), then its rooms, then shared facilities, then the area. Shared-facility photos repeat across listings; unit photos never do, unless the listing is a grouped one, in which case caption them "representative unit". See `photo-shotlist.md`.

## 7. Deliverable

One file for the property:

```
# <Property> listings
Unit-to-listing map (for checking the channel manager)
## Shared blocks: residence intro, Neighbourhood, Getting around, Other details to note
## Listing 1: <unit> (units 1, 2, 3)
### Titles · Description (n/500) · Your property · Guest access · Photo order
## Listing 2: ...
```
