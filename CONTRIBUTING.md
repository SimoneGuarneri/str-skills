# Contributing

## Adding a country

Each skill has a country layer: `references/italy*.md` (or a `references/italy/` folder) for Italy and `references/global.md` for everywhere else. To add a country, create `references/<country>.md` in the skill it applies to, for example `skills/str-compliance-check/references/spain.md`.

Every rule, rate or threshold you add needs two things on its line or in its table row:

- a link to the official source: a law, a ministry or regional page, a city ordinance. Blog posts don't count.
- `last verified: YYYY-MM`: the month you checked it against that source.

CI fails on any `last verified` date older than 12 months, so stale rules get noticed.

## Shared files

Edit `shared/`, never the copies inside `skills/*/shared/`. Then run:

```
python tools/sync_shared.py
```

CI fails if a copy differs from its original.

## Data

Use synthetic examples only. Never commit listing-level data from AirROI, AirDNA or another paid source; their terms forbid it. Never commit a real host's intake sheet, which holds a codice fiscale, IBAN and similar data.

## Checks

Run these before opening a PR:

```
python tools/sync_shared.py --check
python tools/check_frontmatter.py
python tools/check_staleness.py
python tools/run_self_tests.py
```

Behavioural evals and the routing test are billed model runs; see [docs/testing.md](docs/testing.md).
