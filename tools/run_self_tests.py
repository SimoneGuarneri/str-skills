#!/usr/bin/env python3
"""Run `--self-test` on every script in shared/scripts, skills/*/scripts and the testable tools/ scripts.

Every script under a scripts/ folder must support --self-test.
Copies under skills/*/shared/ are skipped: they are byte-identical to shared/ (sync check).
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    scripts = sorted((ROOT / "shared" / "scripts").glob("*.py"))
    scripts += sorted((ROOT / "skills").glob("*/scripts/*.py"))
    scripts += [ROOT / "tools" / "check_staleness.py", ROOT / "tools" / "run_trigger_evals.py"]
    failed = []
    for s in scripts:
        r = subprocess.run([sys.executable, str(s), "--self-test"], capture_output=True, text=True)
        status = "ok" if r.returncode == 0 else "FAIL"
        print(f"{status:4} {s.relative_to(ROOT)}")
        if r.returncode:
            failed.append(s)
            print((r.stdout + r.stderr).strip())
    print(f"self-tests: {len(scripts) - len(failed)}/{len(scripts)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
