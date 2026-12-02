# str-skills

Agent skills for short-term rental hosts and investors. Italy-first, with a global fallback.

Four skills. Each one does a single job, works with no API keys, and runs in Claude Code or any agent that reads `SKILL.md` folders.

| Skill | For | What it does |
|---|---|---|
| `str-listing-writer` | Hosts | Writes Airbnb and Booking.com listings in Italian and English from what you already have (a filled intake sheet, an old listing, or a short chat), and checks every field's character limit by script. |
| `str-compliance-check` | Hosts, investors | Lists the obligations for a property, each with its official source: CIN, Alloggiati Web, ISTAT reporting by region, tourist tax and city rules. Any rule not re-checked in the last 12 months is flagged. |
| `str-market-research` | Investors | Estimates what a property could earn from public data and comps you paste in. It asks for your own estimate before showing the data, then scores the market from 0 to 100. |
| `str-deal-analyzer` | Investors | Takes a property's numbers from gross to net: Italian tax regime, break-even occupancy, a sensitivity table, and short-term vs medium-term vs long-term rental. |

> Status: in testing. All four skills are built and going through the release gate in [docs/testing.md](docs/testing.md).
>
> **Updates:** the regulatory data (tax rates, tourist tax, ISTAT portals, city rules) is re-checked at the start of every month. `str-compliance-check` states the date of the last update at the top of every answer.

## Install

**Claude Code**

```
/plugin marketplace add SimoneGuarneri/str-skills
/plugin install str-skills@str-skills
```

**Any other agent:** copy a folder from `skills/` into your agent's skills directory. Each folder is self-contained.

## Italy first, global fallback

Every skill runs the same workflow everywhere. For a property in Italy it loads its Italy files (`references/italy*.md` or `references/italy/`): national and regional rules, the tax regimes and the regional ISTAT portals. For anywhere else it loads `references/global.md`, a checklist of what to look up locally. To add a country, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Not legal or tax advice

The compliance and deal skills produce checklists and estimates with their sources linked. Check anything that matters with a commercialista or your comune.

## About

Built by [Simone Guarneri](https://simoneguarneri.com) from work on short-term rentals in Italy and the software that runs them.

MIT licensed.
