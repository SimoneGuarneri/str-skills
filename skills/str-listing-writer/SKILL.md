---
name: str-listing-writer
description: Writes ready-to-paste Airbnb and Booking.com listing text (titles, descriptions, other details, photo order), with character limits checked by script, IT+EN for Italian homes and the CIN included. Use it for any listing text, even one title, one section or a translation - writing, improving, shortening a field to fit, adapting to another language, multi-unit. IT triggers - scrivi annuncio, descrizione Airbnb o Booking, titolo annuncio, migliora, traduci o adatta in inglese l'annuncio.
---

# str-listing-writer

Writes a complete listing from what the host has, asking only for what is missing. Output: every Airbnb text field, Booking.com description blocks, at least 6 titles, a photo order with captions, in IT and EN for Italian properties. Every limited field passes `scripts/check_limits.py` before it is shown.

Every sentence a guest reads follows `shared/style-rules.md`. If `anti-ai-slop-writing` or `humanizer` is installed, use it on the final copy too.

## Rules that hold in every step

- **Facts only.** Write what the host said or the photos show. An amenity nobody confirmed is a question, never a sentence.
- **This run's answers only.** Policies, tax, parking and check-in come from this conversation, never from another property or an earlier run.
- **Downsides go in.** Stairs, no lift, noise, no parking, shared spaces: in the Description if they are dealbreakers, in Other details otherwise. If the host asks to hide one, explain once that surprises cost reviews and refunds; if they insist, leave it out of the Description but keep it in Other details. Never write anything false.
- **No admin data.** Never ask for codice fiscale, IBAN, PEC, PMS PINs, owner contacts or prices. The CIN is the only registration code the skill asks for.
- **No contact details, links or review scores** in any field.
- **A platform's "description" means all its text blocks** (for Booking.com: property, host, neighbourhood), in the default languages, unless the host names one block or one language.

## Step 0: mode

Read the host's first message and pick, asking only if unclear:

- **Single unit** (default): one flat, house or room.
- **Multi-unit**: a residence, B&B, guesthouse or several flats. Read `references/multi-unit.md` now; agree the unit-to-listing grouping before step 1 ends.
- **Import**: the host gives an existing listing (link, text, screenshots) to improve or to move to another platform. Read `references/import.md` now.

Modes combine: a residence can arrive as a Booking page.

Then pick the country layer from the address: Italy → `references/italy.md`; elsewhere → `references/global.md`.

## Step 1: bring what you have

Ask once: "Send whatever you have: a filled intake sheet, an existing listing, photos, or just a few lines about the place." Offer `assets/intake-template.xlsx` (or `.md`) to hosts who like forms; it is never required.

Read everything sent. From photos, work out rooms, beds, bathroom fittings, kitchen level, outdoor space, the view and the **strongest fact** (the one thing that sells the place). If the sheet and the photos disagree, list each conflict and follow the host's answer.

Done when you can state, or have listed as questions: property type, zone, units, guests, bedrooms and beds, bathrooms, floor and lift, the strongest fact, the downsides, and (Italy) the CIN.

## Step 2: amenities in one shot

Ask the host to list amenities freely in one message, or to send photos of each room. Map what they say to platform names with `references/amenity-map.md`.

Then ask, in one batch, only the key amenities still unknown out of these ten:

1. Air conditioning
2. Parking (and ZTL in Italian centres)
3. Stairs and lift (floor, step count)
4. Pets
5. Workspace
6. Kitchen level (full kitchen, kitchenette, none; which appliances)
7. Outdoor space (private or shared, furnished)
8. Accessibility (step-free entrance, step-free shower)
9. Self check-in (and the method)
10. Wi-Fi (speed if known)

If a tappable question tool is available, use it. Ask nothing that steps 1–2 already answered.

## Step 3: policies in one block

One message, skipping what is already known:

1. Minimum nights
2. Check-in and check-out times
3. Cancellation policy
4. Pets allowed, and any fee
5. Cleaning fee
6. Tourist tax: amount, max nights, how it is paid
7. Children (allowed, cots, ages free)
8. Smoking

Add the country layer's questions here: Italy, the CIN if still missing; elsewhere, the `global.md` checklist. Also ask for times on foot or by transit to the station, centre, airport and two or three sights, unless already given.

Done when every policy has an answer or the host said "skip": skipped items become visible placeholders (`[to confirm]`), never guesses.

## Step 4: tone and languages

Follow `references/tones.md`: a reference listing wins; else the host's brand from `references/my-brands.md` if that private file exists; else ask **plain** or **warm**. Languages: IT + EN for Italy, otherwise the host's language + EN, more on request (`references/translations.md`).

## Step 5: write the fields

Read `references/airbnb-fields.md` and write, in each language: Description (≤500), Your property, Guest access, Interaction with guests, Other details to note (with the CIN line and tourist tax wording from `italy.md` for Italy), Neighbourhood, Getting around.

Then read `references/booking-fields.md` and write About the property, About the host, About the neighbourhood. Reshape, never paste the Airbnb text.

Before moving on, check each field against `shared/style-rules.md`: banned words gone, no upgrades, strongest fact first, downsides stated.

## Step 6: check limits

Put every limited item (each language's Description, each title, any alt text) and the Booking blocks (no `limit`, for length) in one JSON file:

```json
{"items": [
  {"label": "EN description", "text": "...", "limit": 500},
  {"label": "IT title 1", "text": "...", "limit": 50},
  {"label": "Booking EN about the property", "text": "..."}
]}
```

```bash
python scripts/check_limits.py candidates.json
```

Multi-unit: add `"listing"` to each item; the script also flags siblings that read as copies. Trim every OVER item, rewrite every DUPLICATE RISK pair, re-run. Done when it prints `all items within limits` and no duplicate warning.

## Step 7: titles

At least 6 per language (per listing in multi-unit), rules in `references/airbnb-fields.md` (Titles). They go through the step 6 script in the same file. Present strongest first with the count, and name your pick in one line.

## Step 8: photo order

Follow `references/photo-shotlist.md`: the order with a one-line caption per photo (IT + EN when bilingual). If the host has no photos yet, give the shot list instead. Multi-unit: one order per listing.

## Step 9: present

One Markdown block per platform and language, fields as plain text the host can paste, with the count next to each limited field. Order:

1. Open questions and placeholders still in the text (CIN, tax, anything `[to confirm]`), at the top.
2. Titles.
3. Airbnb fields.
4. Booking blocks (say they are v1 guidance: the Extranet counter wins).
5. Photo order and captions.

Then offer, without doing it unasked: a single `.md` file with everything, more languages, or a second tone to compare.

## Files

- `references/airbnb-fields.md`: Airbnb fields, verified limits and sources, titles.
- `references/booking-fields.md`: Booking.com blocks (v1 guidance).
- `references/amenity-map.md`: Italian intake labels → Airbnb and Booking names.
- `references/tones.md`: plain and warm, and the private `my-brands.md` overlay.
- `references/multi-unit.md`, `references/import.md`: the two other modes.
- `references/photo-shotlist.md`, `references/translations.md`.
- `references/italy.md`, `references/global.md`: country layer.
- `scripts/check_limits.py`: limits and duplicate check. `scripts/build_intake.py`: regenerates `assets/intake-template.*`.
- `examples/synthetic-trastevere/`: a full worked run.
