# Booking.com fields

**v1: guidance only.** Booking.com does not publish per-field character limits for the Extranet in any partner page found on 2026-11. The only official figure is from the connectivity API: a property description `text` "accepts a maximum of 65,535 characters" ([Booking.com developers: managing property description](https://developers.booking.com/connectivity/docs/property-api/description-endpoint/managing-property-description), last verified: 2026-11). Third-party channel managers quote 2,000 characters for some description fields; that is unconfirmed. So: write to the lengths below, run `check_limits.py` with no `limit` to report lengths, and tell the host to trust the Extranet counter if it shows one.

## How Booking differs from Airbnb

- Much of a Booking page is generated from ticked facilities and room data, not from prose. Getting the facility ticks right (`amenity-map.md`) matters more than the text.
- The host writes in a few separate blocks, usually shown as **About the property**, **About the host** (or property manager) and **About the neighbourhood**. Names vary by account type and Extranet version; ask the host what their screen shows.
- Distances to sights and transport live in a structured surroundings section, not in prose.
- Guests compare many properties fast. Plain facts beat atmosphere more than on Airbnb.

## What to write

| Block | Target length (guidance) | Content |
|---|---|---|
| About the property | 600–1,200 characters | Opening fact, then layout and beds, kitchen level, bathrooms, comfort basics, floor and lift, check-in method. The downsides from the intake, plainly. |
| About the host | 300–600 characters | Who runs it, how they help (arrival, tips), languages spoken. No contact details. |
| About the neighbourhood | 400–800 characters | Character of the zone and times on foot to the main sights and transport. |

Reshape the Airbnb text; do not paste it. Booking's blocks are third person or host-first-person, never "you'll love". Keep the tone chosen in `tones.md`.

Italy: the CIN must appear in every listing (see `italy.md`). If the Extranet shows a licence or registration number field, fill it; if it does not, put the CIN at the end of About the property.

## Leave out

Phone numbers, emails, links, other platforms' names and review scores. Booking's own review scores never cross over to Airbnb either.
