# str-skills

Public agent skills for short-term rental hosts and investors. Italy-first, global fallback. MIT.

## Rules

- Each skill lives in `skills/<name>/`: `SKILL.md` under 200 lines, details in `references/`, scripts in `scripts/` (each one supports `--self-test`), and a worked example in `examples/`.
- `description` frontmatter carries English and Italian trigger words, in 500 characters at most and with no `: ` (CI checks both). Longer descriptions get skills dropped from Claude's list.
- Country layer: generic workflow, then `references/italy*.md` (or a `references/italy/` folder) or `references/global.md` (ADR-0001).
- No required API keys; other skills are soft dependencies only (ADR-0002).
- Synthetic data only; private overlays (`my-brands.md`, `*.private.*`) are git-ignored (ADR-0003).
- Edit `shared/`, then run `python tools/sync_shared.py`. Never edit `skills/*/shared/` (ADR-0004).
- Every regulatory rule carries an official source link and `last verified: YYYY-MM`.
- Prose for guests follows `shared/style-rules.md`.
- Before you're done: `python tools/sync_shared.py --check`, `check_frontmatter.py`, `check_staleness.py`, `run_self_tests.py`.
- Testing: `docs/testing.md`. Every new behaviour or fixed failure gets an eval case in `evals/<skill>/<case>/` (the `claude plugin eval` format). A skill ships only when it passes the release gate there.

Spec and build plan: `.scratch/str-skills/spec.md` (local only: `.scratch/` is git-ignored).

## Agent skills

### Issue tracker

Issues live as local markdown files under `.scratch/<feature>/`. See `docs/agents/issue-tracker.md`.

### Triage labels

Default five canonical labels (needs-triage, needs-info, ready-for-agent, ready-for-human, wontfix), recorded as a `Status:` line in each issue file. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` + `docs/adr/` at repo root. See `docs/agents/domain.md`.
