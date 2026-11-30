# Tones

Pick one tone per listing and hold it in every field and language. `shared/style-rules.md` applies to both.

## Which tone

In this order:

1. **Reference listing.** If the host gives a listing they like (theirs or another), mirror its register, sentence length and quirks. Use the presets below only to fill gaps.
2. **The host's brand.** If `references/my-brands.md` exists, it maps the host's brands to a tone. Use the brand's tone without asking.
3. **Ask**, offering the two presets with one line each. Never pick silently.

`references/my-brands.md` is private and git-ignored (ADR-0003). Format:

```
| Brand | Tone | Notes |
|---|---|---|
| <brand name> | plain | <house quirks, words to use or avoid> |
```

If a host names a brand that has no row, ask which tone fits and offer to add the row.

## plain

A person showing you round, not a brochure.

- Short sentences, contractions ("it's", "you'll"). Second person.
- Prose, not bullets. Bullets only for the "other details" block and the getting-around times.
- Facts in place of adjectives: "90 m², two bedrooms, light from both sides" over "spacious and bright".
- End the tour with one plain closing line ("An easy place to come back to after a day out.").
- Italian: "tu" is fine in this tone if the host agrees; default to an impersonal register ("l'appartamento ha...", "si trova...").

> "It's 62 m² on the third floor, with no lift. The bedrooms face the courtyard, so they're quiet at night."

## warm

A proud host showing guests round: inviting, precise on facts.

- First person plural for the host ("we", "our guests"), second person for the guest.
- One sensory detail per section, only if true (morning light in the kitchen, the bells of a named church).
- Room-by-room blocks are allowed:

  ```
  In the main bedroom:
  - a double bed, 160 × 200, with cotton linen;
  - a wardrobe with hangers;
  - a window onto the courtyard.
  ```
- Italian: formal "lei" or impersonal register. Warmth comes from the details, not from adjectives.

> "We kept the original beams in the living room. In the afternoon the sun comes through the two windows on Via della Lungara."

## Never mix

A plain listing with one warm paragraph reads like two authors. If the host asks for "a bit warmer", raise the sensory detail inside the plain tone; switching tone means rewriting every field.
