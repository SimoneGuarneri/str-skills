# Country layer instead of per-country skills

Each skill runs one generic workflow, then loads a country file: `references/italy*.md` (or, when Italy needs several files, a `references/italy/` folder) for a Subject in Italy, else `references/global.md`. The global file is a checklist of what to look up locally (registration, tax, caps) rather than rules.

Per-country skills (`str-listing-it`, `str-listing-global`) were rejected because they double the skill count and the workflows drift apart. A new country means one new reference file, not a new skill.
