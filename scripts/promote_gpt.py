"""Move a GPT between state folders: draft -> beta -> stable, or back with --demote."""
from __future__ import annotations

import argparse
import re
import sys

import gptlib
import validate as validator
from gptlib import GptError

SUMMARY_RE = re.compile(
    r"^-\s*Summary:\s*(\d+) cases,\s*(\d+) passed,\s*(\d+) failed,\s*(\d+) manual\s*$", re.M
)


def results_gate(gpt, allow_manual: bool):
    results = gpt / "results.md"
    if not results.is_file():
        return ["no results.md; run scripts/run_evals.py first"]
    text = results.read_text(encoding="utf-8", errors="replace")
    match = SUMMARY_RE.search(text)
    if not match:
        return ["results.md has no '- Summary:' line; regenerate it with scripts/run_evals.py"]
    total, _, failed, manual = (int(value) for value in match.groups())
    problems = []
    if failed:
        problems.append(f"{failed} of {total} case(s) failed")
    if manual and not allow_manual:
        problems.append(f"{manual} of {total} case(s) are manual; judge them or pass --allow-manual")
    return problems


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="GPT name")
    parser.add_argument("--demote", action="store_true", help="move from stable back to beta")
    parser.add_argument("--allow-manual", action="store_true", help="let manual cases pass the stable gate")
    parser.add_argument("--force", action="store_true", help="skip the structural and results gates")
    args = parser.parse_args(argv)

    try:
        gpt = gptlib.resolve(args.name)
    except GptError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    state = gptlib.state_of(gpt)

    if args.demote:
        if state != "stable":
            print(f"error: --demote only moves stable to beta; '{args.name}' is in {state}", file=sys.stderr)
            return 1
        target, next_step = "beta", "fix what regressed before promoting again"
    elif state == "draft":
        target, next_step = "beta", "run scripts/run_evals.py and then promote again"
    elif state == "beta":
        target, next_step = "stable", "keep results.md current; the weekly workflow reruns the cases"
    else:
        print(f"error: '{args.name}' is already stable", file=sys.stderr)
        return 1

    if not args.force:
        problems = [f.message for f in validator.check(gpt) if f.level == "ERROR"]
        if target == "stable":
            problems += results_gate(gpt, args.allow_manual)
        if problems:
            print(f"cannot move {args.name} to {target}:", file=sys.stderr)
            for problem in problems:
                print(f"  - {problem}", file=sys.stderr)
            print("fix them, or pass --force if you know why they do not apply", file=sys.stderr)
            return 1

    try:
        destination = gptlib.move_gpt(gpt, target)
    except GptError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    evidence = ""
    results = destination / "results.md"
    if results.is_file():
        summary = SUMMARY_RE.search(results.read_text(encoding="utf-8", errors="replace"))
        if summary:
            evidence = "results.md — " + summary.group(0).lstrip("- ").strip()
    gptlib.append_journal(
        destination,
        f"promoted {state} -> {target}",
        [
            ("Did", f"moved the folder from {state} to {target}."),
            ("Evidence", evidence or "none recorded"),
            ("Next", next_step),
        ],
    )

    print(f"{state} -> {target}: {gptlib.relative(destination)}")
    print(f"next: {next_step}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
