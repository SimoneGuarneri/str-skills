# Import mode: starting from an existing listing

Two cases: the host wants an existing listing improved, or the property sells on one platform (often Booking.com) and now needs another. Either way the old listing is a source of facts, not of text.

## Extract facts

From the page, pasted text or screenshots, pull per unit: name, type (room or whole flat), m², beds per room and guest count, kitchen and its appliances, bathroom fittings, view, floor and lift, outdoor space, the full amenity list, policies (check-in/out, cancellation, pets, children, smoking), the CIN if shown, and the photo order. At property level: address or zone, parking, tourist tax, check-in method, languages spoken.

Map Italian facility names with `amenity-map.md`. A Booking page counts as the host's own data: it beats photos on conflicts, but Booking ticks are generous, so check anything that would become the opening fact against the photos.

## Diagnose before rewriting (improve case)

Give the host a short list of what is wrong now, each with the fix, before writing anything. Typical findings:

- Opens with room count or a generic line instead of the strongest fact.
- Banned words or upgrades (`shared/style-rules.md`).
- Downside hidden: stairs, shared bathroom, street noise not mentioned, or mentioned only in reviews.
- Description over or near 500, or titles over 50 (run `check_limits.py` on the current text).
- Missing CIN (Italy).
- Contact details, links, other platforms' names or review scores in the text.
- Amenities in the photos or the tick list that the text never mentions, or the reverse.
- Photo order that does not start with the strongest fact.

## Never carry over

Review scores and review counts from any platform ("rated 9.1 on..."), phone numbers, emails, links, and the old prose sentence by sentence. Rewrite from the facts.

## What the old listing rarely settles

Ask only these, in the normal intake blocks: check-in method and hours, tourist tax figure, ZTL and parking reality, luggage storage, times to station, centre and airport, the tone and languages wanted, and (multi-unit) which units are interchangeable.
