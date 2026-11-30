# Languages

Italian properties get Italian and English by default. Elsewhere, the host's language plus English. Other languages only on request.

## Write each language, do not translate it

- Write the Italian as an Italian host would write it, then the English as an English-speaking guest would read it. Same facts, same order of fields, same tone. Sentences may differ.
- Italian register: impersonal or "lei" by default; "tu" only if the host's tone uses it (`tones.md`). Avoid calques: "camera matrimoniale", not "camera doppia con letto matrimoniale grande"; "a 10 minuti a piedi", not "a due passi".
- English for Italian properties: British or American spelling, pick one per listing. Metres and m², 24-hour times ("check-in from 15:00"), euro sign before the amount ("€3 per person per night").
- Local names stay local in every language: Trastevere, Piazza di Santa Maria, Stazione Termini, Lungotevere. Translate only generic words (church, square, station) around them.
- Bed sizes in centimetres in both languages: 160 × 200.
- Titles are written per language, not translated: the search words differ ("bilocale", "terrazzo" vs "2BR", "terrace").

## Limits per language

Each language is a separate field with the same limit. German and French run longest; Italian often runs 10–20% longer than English. Put every limited field of every language into the candidates JSON and run `check_limits.py` once for the whole set. Trims that keep the meaning: drop a qualifier, replace a phrase with a number ("a short walk" → "8 min on foot"), shorten the bed description.

## Delivery

Group the output by language, a full set of fields under each heading, so the host pastes each block into the matching language slot of the editor.
