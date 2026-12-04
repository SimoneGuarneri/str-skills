# How the skills are tested

There are five layers, from cheapest to most expensive. A skill is published only when it passes the release gate at the bottom. The first release is the exception: see the note under the gate.

## 1. Static checks (free, every push, CI)

| Check | Catches |
|---|---|
| `tools/check_frontmatter.py` | a broken or missing `name`/`description`, or a description over 500 characters: Claude Code fits all skill descriptions into a fixed budget and silently drops skills that don't fit (it happened in eval round 2) |
| `tools/sync_shared.py --check` | a skill's copy of the shared math drifting from `shared/` |
| `tools/check_staleness.py` | a regulatory rule not re-verified in 12 months (also runs monthly) |
| `tools/run_self_tests.py` | a broken script: every script has `--self-test` with hand-checked numbers |
| example checks in `ci.yml` | a worked example that no longer passes its own scripts (character limits, score) |

## 2. Behavioural evals: with the skill vs without (billed, before every release)

Each skill has test cases in `evals/<skill>/<case>/`, in the format `claude plugin eval` reads: `prompt.md` (the user's message, tagged with the skill name), `case.yaml` (what a good result looks like), `graders/` (one checkable statement per file) and `files/` (inputs, if any).

`claude plugin eval` runs every case twice: once with this plugin loaded and once without any plugin (the baseline). It then scores both against the graders. The **delta** is the point: if Claude does just as well without the skill, that part of the skill adds nothing and gets cut or rewritten.

Two kinds of case:

- **One-shot**: the prompt gives everything and says "don't ask, assume and flag". The graders check the output: limits respected, CIN shown, every figure tagged REAL or ESTIMATED, the disclaimer at the top, no banned words.
- **Interview**: the prompt is sparse, like a real first message. The graders check the questions: the intake stays light (grouped, about 10 questions, never codice fiscale or IBAN), the blind estimate is asked for before any data is shown, compliance asks only the facts that change the checklist.

Graders are written about the result ("the EN title is at most 50 characters"), never about the workflow ("it ran check_limits.py"), so they keep working when the skill changes.

Run it:

```
claude plugin eval . --tag str-listing-writer --runs 1 --trust-plugin --allow-tools Write,Edit,Bash,WebSearch,WebFetch --scaffold
```

Each run happens in an isolated home folder, so your own installed skills never leak into either arm: the "without" run really is plain Claude.

**Windows:** Claude Code can't sandbox a shell tool there, so the eval refuses to grant `Bash`. Locally, run with `--allow-tools Write,Edit,WebSearch,WebFetch`: everything is tested except the skills' scripts (limits, score), which the run then reports it couldn't use. The full suite, with Bash, runs in the **evals** GitHub workflow (Actions → evals → Run workflow): Linux, with the sandbox installed. It needs the `ANTHROPIC_API_KEY` secret and stops at $25.

## 3. Routing test (billed, before every release)

`evals/triggers.json` holds 51 realistic first messages, in English and Italian, with typos and near-misses: 10 per skill (11 for market research), plus 10 short-term-rental messages that none of ours should take (a review reply, PriceLabs setup, a cleaning checklist). `tools/run_trigger_evals.py` sends each one to Claude with the plugin loaded and records which skill fires. Most bugs show up here as confusion between neighbours: market research vs deal analyzer, compliance vs the listing writer's CIN note.

```
python tools/run_trigger_evals.py --skill str-market-research --runs 3
```

If a skill misses, fix its `description`. For a description that keeps missing, the skill-creator description optimiser is the next step.

## 4. Owner review (human, every iteration)

Graders catch rule breaks; they can't tell you whether a listing would make you book. Read every with-skill output in the eval report (`evals-report.html`) and write what's wrong. Each fix goes into the skill, and each new failure becomes a new case, so it can't come back.

## 5. Dogfooding on real properties (private, before the first release)

Run each skill on 2–3 of your own properties, with the real inputs in the git-ignored `private/` folder. Every failure becomes a synthetic eval case (same shape, invented data), never a real one (ADR-0003).

## Release gate (per skill)

- [ ] CI green, including the skill's example checks
- [ ] Behavioural evals at `--runs 3`: every case scores ≥ 0.8 with the skill, and the mean delta vs baseline is at least +0.25. Explain any case where the baseline scores as high: the case either tests nothing or the skill adds nothing there.
- [ ] Routing at `--runs 3`: at least 90% of the skill's queries fire it, and none of the "none of ours" queries fire it
- [ ] Owner has read every output in the report and has no open notes
- [ ] Dogfooded on at least 2 real properties
- [ ] Compliance only: owner has clicked every source link once; afterwards, re-verify quarterly (CI flags anything older than 12 months)

## First release (December 2026)

All four skills went public together with some boxes above still open. `str-deal-analyzer` and `str-listing-writer` beat plain Claude by less than +0.25 on average, and a few cases where plain Claude scores as high still lack their one-line explanation. Next round: raise those two skills and explain those cases, then run evals and routing again at `--runs 3` in the evals workflow.

## Iteration loop

Draft → evals at `--runs 1` → read the outputs → fix → repeat. Once the outputs read well, run the gate at `--runs 3`. Keep the case names stable between iterations so results can be compared.
