#!/usr/bin/env python3
"""Routing test: does each query in evals/triggers.json fire the expected skill, or none of ours?

Runs `claude -p` with this repo loaded as a plugin, from an empty temp dir (so the repo's
CLAUDE.md can't hint at skill names), with hooks off, and records every Skill tool call.

    python tools/run_trigger_evals.py [--runs 3] [--skill NAME] [--bare] [--model ID] [--workers 4]

--bare gives a clean environment (no user skills or plugins) but needs ANTHROPIC_API_KEY: use it in CI.
Without it, the run sees your own installed skills too, which is realistic competition.
Billed: each query x run is one short claude session.
"""
# shortcut: skill-creator's run_eval.py tests one skill alone and uses select() on pipes (POSIX only);
# this tests routing across all our skills on any OS. Upgrade if `claude plugin eval` gains routing tests.
import argparse
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OURS = {p.name for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").exists()}


def fired_skills(stream):
    """Names of skills invoked in a stream-json transcript, without the plugin prefix."""
    names = []
    for line in stream.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if not isinstance(ev, dict) or ev.get("type") != "assistant":
            continue
        for block in ev.get("message", {}).get("content", []):
            if block.get("type") == "tool_use" and block.get("name") == "Skill":
                names.append(str(block.get("input", {}).get("skill", "")).split(":")[-1])
    return names


def passed(expect, fired, ours):
    hit = [n for n in fired if n in ours]
    return expect in hit if expect else not hit


def run_query(query, args):
    cmd = ["claude", "-p", query, "--plugin-dir", str(ROOT), "--output-format", "stream-json",
           "--verbose", "--max-turns", "2", "--no-session-persistence",
           "--settings", json.dumps({"disableAllHooks": True})]
    if args.bare:
        cmd.insert(1, "--bare")
    if args.model:
        cmd += ["--model", args.model]
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}  # allow nesting inside a session
    # Windows: a killed claude child can still hold the folder; don't let cleanup abort the whole run.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as cwd:
        try:
            r = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, timeout=args.timeout)
            out = r.stdout
        except subprocess.TimeoutExpired as e:
            out = e.stdout or b""
    return fired_skills(out.decode("utf-8", "replace"))


def self_test():
    stream = "\n".join([
        json.dumps({"type": "system"}),
        "not json",
        json.dumps({"type": "assistant", "message": {"content": [
            {"type": "text", "text": "ok"},
            {"type": "tool_use", "name": "Skill", "input": {"skill": "superpowers:brainstorming"}},
            {"type": "tool_use", "name": "Skill", "input": {"skill": "str-skills:str-market-research"}},
        ]}}),
    ])
    fired = fired_skills(stream)
    assert fired == ["brainstorming", "str-market-research"], fired
    ours = {"str-market-research", "str-listing-writer"}
    assert passed("str-market-research", fired, ours)
    assert not passed("str-listing-writer", fired, ours)
    assert not passed(None, fired, ours)  # one of ours fired on a should-not query
    assert passed(None, ["brainstorming"], ours)
    print("run_trigger_evals self-test: ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--skill", help="only queries expecting this skill (plus the should-not-fire ones)")
    ap.add_argument("--bare", action="store_true")
    ap.add_argument("--model")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=120)
    ap.add_argument("--threshold", type=float, default=0.9)
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        self_test()
        return 0

    cases = json.loads((ROOT / "evals" / "triggers.json").read_text(encoding="utf-8"))
    skipped = [c for c in cases if c["expect"] and c["expect"] not in OURS]
    cases = [c for c in cases if c not in skipped and (not args.skill or c["expect"] in (args.skill, None))]
    jobs = [(c, i) for c in cases for i in range(args.runs)]
    with ThreadPoolExecutor(args.workers) as pool:
        results = list(pool.map(lambda job: (job[0], run_query(job[0]["query"], args)), jobs))

    by_expect, failures = {}, []
    for case, fired in results:
        ok = passed(case["expect"], fired, OURS)
        key = case["expect"] or "(none of ours)"
        good, total = by_expect.get(key, (0, 0))
        by_expect[key] = (good + ok, total + 1)
        if not ok:
            failures.append(f"  expected {key}, fired {fired or 'nothing'}: {case['query'][:90]}")

    print(f"Routing test, {args.runs} run(s) per query, skills found: {', '.join(sorted(OURS))}")
    for key, (good, total) in sorted(by_expect.items()):
        print(f"  {key:<24} {good}/{total}")
    if skipped:
        print(f"  skipped {len(skipped)} queries for skills not built yet")
    if failures:
        print("Misses:\n" + "\n".join(failures))
    good = sum(g for g, _ in by_expect.values())
    total = sum(t for _, t in by_expect.values())
    rate = good / total if total else 1.0
    print(f"accuracy {rate:.0%} (threshold {args.threshold:.0%})")
    return 0 if rate >= args.threshold else 1


if __name__ == "__main__":
    sys.exit(main())
