# Airbnb fields

What each field is for, its limit, and how to build it. Tone comes from `tones.md`; prose rules from `shared/style-rules.md`.

## Limits

| Field | Limit | Status |
|---|---|---|
| Title | 50 characters | Airbnb guidance: "try to use fewer than 50 characters"; longer titles are cut in search. [Resource Center: guidelines for your listing title](https://www.airbnb.com/resources/hosting-homes/a/guidelines-for-writing-your-listing-title-533). last verified: 2026-11 |
| Description (the summary at the top) | 500 characters | Not found on an official Airbnb page. Reported consistently by hosts and channel managers (sync fails above 500). Treat as a hard limit until the editor says otherwise. last verified: 2026-11 |
| Photo visual description (alt text) | under 250 characters | [Airbnb Help: visual descriptions](https://www.airbnb.com/help/article/3452). last verified: 2026-11 |
| Your property, Guest access, Interaction with guests, Other details to note, Neighbourhood, Getting around | no limit verified | Keep each readable on a phone: a few short paragraphs. |

Count with `scripts/check_limits.py`, never by eye. Spaces, punctuation and `•` count as one character each. Keep emoji out of limited fields (they may count as two).

If the editor shows a different counter than this table, the editor wins: tell the host, use the editor's number, and flag this file as stale.

## Field order and jobs

Airbnb renamed some fields; older hosts know them as "The space" (now Your property) and "Other things to note" (now Other details to note).

1. **Title** (≤50). See "Titles" below.
2. **Description** (≤500). The hook shown first. Open with the strongest fact (see `shared/style-rules.md` rule 3), then sleeping layout and guest count, then one or two comforts, then location in minutes. One downside belongs here if it is a dealbreaker for some guests (stairs with no lift, a shared bathroom).
3. **Your property.** The tour. Order: one paragraph on what the place is and who it suits; the strongest feature in its own paragraph; rooms (bedrooms with bed sizes, living and kitchen with the appliances actually present, bathrooms with fittings); comfort basics (heating, AC only if present, Wi-Fi speed if known); one closing line.
4. **Guest access.** What is theirs alone, what is shared (building entrance, stairs, lift, courtyard), the floor and lift situation, and the real check-in method (in person, keybox, smart lock, remote opening). Not a second amenity list.
5. **Interaction with guests.** How and when the host is reachable. One or two sentences. No phone numbers or links.
6. **Other details to note.** The operational block, from this run's answers only: stairs and lift, ID upload before arrival (Italy: guests' details go to the police within 24 h), tourist tax amount and how it is paid, parking and ZTL, rubbish sorting, quiet hours, smoking, pets, cameras (outdoor only, say where). Italy: the CIN line goes here too (see `italy.md`).
7. **Neighbourhood.** What the area is like to stay in: character, the street at night, the nearest food shop and café in minutes. Research the real zone; never recycle another property's landmarks. Local names stay in the local language.
8. **Getting around.** Bulleted times by foot and transit to station, airport, centre and the two or three sights guests ask about. Mark approximate times as approximate.

Arrival instructions (door codes, keybox location) go in Airbnb's check-in instructions, which guests see only after booking. Never put codes in public fields.

## Titles

- At least 6 options, each ≤50, verified by the script.
- Lead with the rarest real perk that guests search for: terrace, view, parking in a central area, AC in a hot city, a full kitchen in a room-heavy area. The neighbourhood name is a perk in cities.
- Vary the separator across options: `Terrace • AC • Trastevere`, `[Terrace & AC] Trastevere 2BR`, `Trastevere 2BR with terrace - Casa X`.
- Present strongest first, with the count, and name your pick and why in one line.
- Italian titles get their own options, not a translation of the English ones.

## Things Airbnb removes or penalises in text

Phone numbers, emails, web links and social handles in any public field. Mentions of other platforms or their review scores. Leave these out and tell the host why if their old copy had them.
