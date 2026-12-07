# str-skills

[![CI](https://github.com/SimoneGuarneri/str-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/SimoneGuarneri/str-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Works best with Claude](https://img.shields.io/badge/works_best_with-Claude-D97757)](https://claude.ai)

**AI skills for people who run short-term rentals in Italy.** I wrote these four for the homes I manage. One writes your Airbnb and Booking.com listing, one lists every legal duty for your flat with the official source behind it, one estimates what a property could earn, and the last takes a deal from gross revenue to net, Italian tax included. They work best with Claude, in the Claude app or in Claude Code, though any agent that reads `SKILL.md` folders can run them, and none of them needs an API key. The overview page is at [simoneguarneri.com/en/str-skills](https://simoneguarneri.com/en/str-skills/).

> **In italiano.** Quattro skill che ho scritto per le case che gestisco. Una scrive gli annunci Airbnb e Booking in italiano e inglese, una elenca gli adempimenti (CIN, Alloggiati Web, ISTAT, tassa di soggiorno) con la fonte ufficiale di ogni regola, una stima quanto può rendere un immobile e l’ultima porta un investimento dal lordo al netto, cedolare secca compresa. Scrivi in italiano e ti rispondono in italiano; non servono chiavi API. La pagina di presentazione è su [simoneguarneri.com/str-skills](https://simoneguarneri.com/str-skills/).

## Why this exists

Ask a general chatbot what an Italian host has to do and you tend to get a confident answer that's half right: last year's tourist-tax rate, the old four-apartment threshold, nothing about ISTAT reporting working differently in every region. The rules sit in national law, regional portals and each comune's own regulations, and some of them change every few months.

So these skills don't answer from memory. Each rule lives in a reference file next to a link to its official source and the month it was last checked, and anything a source can't confirm comes out labelled "unverified" rather than stated as fact. Numbers get the same treatment: the math runs in small Python scripts with self-tests, and every figure in a report says whether it came from a named source or from an assumption.

## The four skills

| Skill | Ask it something like | What you get |
|---|---|---|
| **`str-listing-writer`** | *"Scrivimi l'annuncio per il mio bilocale a Trastevere"* | Every Airbnb text field and the Booking.com blocks, in Italian and English, with at least six titles per language and a photo order with captions. A script checks every character limit before you see the text, and an amenity nobody confirmed becomes a question, never a promise to the guest. |
| **`str-compliance-check`** | *"What do I need to rent out my flat in Florence?"* | A checklist in four groups (before listing, per booking, periodic, tax). Each row has a deadline, the portal to use and the official source with its `last verified` month. |
| **`str-market-research`** | *"Quanto rende un trilocale a Bologna su Airbnb?"* | Nightly rate, occupancy and seasonality from public data or comps you paste, three scenarios, gross to net and a 0–100 score broken into its five parts. It asks for your own guess before it shows any data. |
| **`str-deal-analyzer`** | *"Is this flat worth buying at €215k with a 70% mortgage?"* | Gross to net with Italian tax (cedolare secca, the two-apartment threshold), break-even occupancy, payback, a 3×3 sensitivity table, short vs medium vs long-term letting, and a verdict naming the one number that would change it. |

Each skill works on its own. Two of them also hand work to each other:

```mermaid
flowchart LR
    you(["Host or investor"])
    lw["str-listing-writer"]
    cc["str-compliance-check"]
    mr["str-market-research"]
    da["str-deal-analyzer"]
    you -- "write my listing" --> lw
    you -- "is my rental legal?" --> cc
    you -- "how much could it earn?" --> mr
    you -- "what's my net?" --> da
    cc -. "regulation risk" .-> mr
    mr -- "str_handoff block" --> da
```

Market research ends with a short YAML block (`str_handoff`) holding the base-case numbers and where each one came from. Paste it into the deal analyzer and it starts from those figures instead of asking for them again. When the compliance skill is installed, market research runs it to score the regulation risk.

## What the output looks like

<details>
<summary><b>Listing titles</b>, with the character counts the script checked (a flat in Trastevere)</summary>

| # | EN title | Chars |
|---|---|---|
| 1 | Private Roof Terrace • AC • Trastevere 2BR | 42 |
| 2 | [Roof Terrace & AC] Casa Gelsomino Trastevere | 45 |
| 3 | Trastevere 2BR with Roof Terrace - Casa Gelsomino | 49 |

The full run, with the Italian version, every Airbnb field, the Booking blocks and the photo order: [the Trastevere example](skills/str-listing-writer/examples/synthetic-trastevere/output.md)
</details>

<details>
<summary><b>Compliance rows</b> (one private flat in Florence)</summary>

| # | What | Deadline | Where | Source |
|---|---|---|---|---|
| 4 | Get the CIN | Before the first ad | [BDSR](https://bdsr.ministeroturismo.gov.it/) (SPID/CIE) | DL 145/2023 art. 13-ter c.1, last verified: 2026-11 |
| 8 | Register on the Toscana ISTAT portal | Before the first guest | toscana.motouristoffice.it | last verified: 2026-12 |
| 9 | Plan check-in without a key box: banned in Florence, €400 fine | Before the first guest | | Regolamento di Polizia Urbana, last verified: 2026-11 |

Full checklist: [`florence-one-apartment.md`](skills/str-compliance-check/examples/florence-one-apartment.md)
</details>

<details>
<summary><b>The market score</b> (a rent-to-rent flat in Bologna)</summary>

```
POTENTIAL SCORE: 31/100 - NOT ADVISED
--------------------------------------------------------------
Profitability              0.0/30   margin 4% of gross
Robustness                 4.7/25   +5 pt between expected and break-even occupancy
Demand                    14.9/20   comps occupancy 71%, supply +4%/yr
Regulation                 5.0/15   Not verified: stays penalised until it is
Asset and seasonality      6.3/10   off-peak revenue 69%
```

The demand is there; the €950 rent eats the margin. The report names the lever: at €750 a month the score rises to 47/100.

The full report, with the comps, the three scenarios and the handoff block: [the Bologna report](skills/str-market-research/examples/synthetic-bologna/report.md)
</details>

<details>
<summary><b>A deal verdict</b> (buying in Padova with a mortgage)</summary>

> **No, as financed.** The flat works as a rental: a 46% operating margin and break-even at 20% occupancy against 68% expected. The financing doesn't. The mortgage takes €8,945 a year and the cedolare secca, charged on the €29,288 guests pay, takes €6,150, so the base scenario loses **€1,741 a year after tax**.
>
> **Lever: the down payment.** At 45% down the base turns to +€176 a year after tax; at 50% down, +€814.

The same flat scores 80/100 on the market score, which rates the property before financing and tax. The report shows both and lets the cash flow decide.

Full analysis, sensitivity table included: [the Padova report](skills/str-deal-analyzer/examples/synthetic-padova/report.md)
</details>

## Install

**Claude app (claude.ai or desktop)**

First go to Settings → Capabilities and turn on "Create and edit files", since the scripts won't run without it. Then open Customize → Plugins → Add marketplace, enter `SimoneGuarneri/str-skills`, find the plugin under Discover and press Add.

**Claude Code**

```
/plugin marketplace add SimoneGuarneri/str-skills
/plugin install str-skills@str-skills
```

There are no commands to learn. Ask in plain Italian or English and Claude picks the skill from what you wrote.

**Manual install**

- **Other agents:** copy a folder from `skills/` into your agent's skills directory. Each folder carries its own copy of the shared files and needs nothing beyond Python 3 and its standard library; no API keys.
- **One skill on claude.ai:** zip its folder so the folder sits at the root of the zip, then upload it under Customize → Skills → Upload a skill.
- **PDF reports:** reports come out in Markdown. The PDF version needs Playwright, so ask for it in Claude Code or in an agent that has Playwright installed.
- **Optional:** install [humanizer](https://github.com/blader/humanizer) or [anti-ai-slop-writing](https://github.com/jalaalrd/anti-ai-slop-writing) alongside, and the listing and report text gets a second pass through it.

## How it's built

- **A source for every rule.** The reference files hold 131 `last verified` stamps (December 2026), each beside a link to Normattiva, the Gazzetta Ufficiale, the Agenzia delle Entrate or a regional or comune page. CI fails when a stamp turns 12 months old. The data is re-checked at the start of every month, and the compliance skill opens each answer with the month of the last update.
- **REAL or ESTIMATED on every number.** A figure from a named, dated source is REAL; an assumption is ESTIMATED, with the reason beside it. A computed figure takes the weakest label among its inputs, so a guess can't hide inside a total.
- **Your guess comes first.** Market research asks for your own estimate before it opens any data, because a guess made after seeing the numbers only echoes them. The report then puts your guess next to the data and explains each gap.
- **Math in code.** The market score, the deal calculator and the character-limit checker are plain Python (standard library only), each with a `--self-test` built on hand-checked numbers.
- **Italy in depth, a checklist elsewhere.** For Italy the skills know the national rules, the ISTAT portal of each region, tourist tax by comune and city rules for Florence, Venice, Bologna and Milan. Elsewhere they work through a checklist of what to look up locally and how to tell a reliable source from a weak one.
- **No AI-sounding prose.** Listings and market reports follow the style rules in [`shared/style-rules.md`](shared/style-rules.md): facts first, no inflated words, downsides said plainly. If you also have [humanizer](https://github.com/blader/humanizer) or [anti-ai-slop-writing](https://github.com/jalaalrd/anti-ai-slop-writing) installed, every piece of text a guest or reader will see goes through it too. Neither ships with str-skills and neither is required ([ADR 0002](docs/adr/0002-zero-dependency.md)); without them the skills fall back on the rules file.
- **Private files stay out of git.** Overlays like your own brand's tone of voice are git-ignored, so you can keep them next to the skills without publishing them.

The design decisions behind these are written up as ADRs in [`docs/adr`](docs/adr).

## How it's tested

Five layers, described in [`docs/testing.md`](docs/testing.md). The one that matters most is the ablation: every test case runs twice, once with the skills loaded and once as plain Claude, and LLM graders score both against the same checklist. A skill earns its place only by beating the baseline.

| Skill | Test cases | With the skill | Plain Claude |
|---|---|---|---|
| `str-market-research` | 8 | 95% | 45% |
| `str-compliance-check` | 9 | 90% | 56% |
| `str-listing-writer` | 8 | 94% | 75% |
| `str-deal-analyzer` | 8 | 100% | 78% |

Scores come from the latest full run of each suite (November 2026): one run per case for each side, with every check scored by three LLM judges. A same-day repeat of plain Claude on the market cases gave 47% instead of 45%. The ninth compliance case was added in December and scored 100% with the skill against 0% without on its first run.

**Routing.** 51 realistic first messages in English and Italian, typos and near-misses included; 10 of them are rental questions that none of the skills should take, like a reply to a guest review. Over three runs each, 151 of 153 went to the right place, no message reached the wrong skill, and none of the ten triggered one.

**CI on every push** checks each skill's frontmatter (descriptions over 500 characters get silently dropped from Claude's skill list), the shared files against their copies, the age of every `last verified` stamp, every script's self-test, and that each worked example still passes its own scripts.
## Repo layout

```
skills/
  str-listing-writer/       SKILL.md, references/, scripts/, assets/, examples/
  str-compliance-check/     references/italy/ holds the rules
  str-market-research/
  str-deal-analyzer/
shared/      formulas, score script, disclaimer, style rules (copied into the skills that use them)
evals/       test cases per skill, and triggers.json for the routing test
tools/       CI checks and the routing test runner
docs/        testing approach and ADRs
```

## Not legal, tax or financial advice

The compliance and deal skills give you checklists and figures with their sources linked, but before you decide anything, check with a professional: an accountant (commercialista), a lawyer or a financial adviser. The homes and figures in the examples are made up.

## Contributing

To add a country, create `references/<country>.md` in the skill it applies to, with an official link and a `last verified` month on every rule. [CONTRIBUTING.md](CONTRIBUTING.md) has the details and the four checks to run before a pull request.

## About

Built by [Simone Guarneri](https://simoneguarneri.com) out of managing short-term rentals in Italy and writing the software that runs them; the skills have [their own page](https://simoneguarneri.com/en/str-skills/) there. If you build agent tooling or work in hospitality tech and want to compare notes, my contact details are on the site.

MIT licensed.
