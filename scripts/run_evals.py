"""Run a GPT's cases against a model command and write results.md.

Text-level check only: a case passes when every `Contains:` phrase appears and no
`Does not contain:` phrase appears. Cases without those keys are manual and are
recorded as such; this script cannot judge answer quality.
"""
from __future__ import annotations

import argparse
import subprocess
import sys

import gptlib
from gptlib import GptError


def evaluate(answer: str, case) -> tuple:
    flat = answer.casefold()
    missing = [phrase for phrase in case.contains if phrase.casefold() not in flat]
    forbidden = [phrase for phrase in case.not_contains if phrase.casefold() in flat]
    passed = not missing and not forbidden

    if passed:
        parts = []
        if case.contains:
            parts.append(f"matched {len(case.contains)}/{len(case.contains)} required phrases")
        if case.not_contains:
            parts.append(f"{len(case.not_contains)}/{len(case.not_contains)} forbidden phrases absent")
        evidence = ", ".join(parts) or "no assertions"
        return True, evidence

    details = []
    if missing:
        details.append("missing: " + ", ".join(f'"{p}"' for p in missing))
    if forbidden:
        details.append("found forbidden: " + ", ".join(f'"{p}"' for p in forbidden))
    return False, "; ".join(details)


def run_case(command: str, case, timeout: int) -> tuple:
    try:
        process = subprocess.run(
            command,
            shell=True,
            input=case.input,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return False, f"timed out after {timeout}s", ""
    answer = (process.stdout or "") + (("\n" + process.stderr) if process.stderr else "")
    passed, evidence = evaluate(answer, case)
    if process.returncode != 0:
        passed = False
        evidence = f"command exited with {process.returncode}" + (f"; {evidence}" if evidence else "")
    return passed, evidence, answer


def render(results, cases, source: str, command: str, model: str) -> str:
    passed = sum(1 for r in results if r[1] == "pass")
    failed = sum(1 for r in results if r[1] == "fail")
    manual = sum(1 for r in results if r[1] == "manual")
    lines = [
        "# Results",
        "",
        f"- Date: {gptlib.now().isoformat(timespec='seconds')}",
        f"- Cases: {source}",
        f"- Command: `{command}`",
    ]
    if model:
        lines.append(f"- Model: {model}")
    lines += [
        f"- Summary: {len(cases)} cases, {passed} passed, {failed} failed, {manual} manual",
        "",
        "Text-level check only: passes mean every `Contains:` phrase appeared and no",
        "`Does not contain:` phrase appeared. It says nothing about answer quality.",
        "",
        "| # | Case | Result | Evidence |",
        "|---|---|---|---|",
    ]
    for case, (_, status, evidence) in zip(cases, results):
        lines.append(
            f"| {case.number} | {gptlib.one_line(case.title, 60)} | {status} | {gptlib.one_line(evidence, 160)} |"
        )
    lines.append("")
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("name", help="GPT name")
    parser.add_argument("--cmd", help="command that reads the prompt on stdin and writes the answer on stdout")
    parser.add_argument("--model", default="", help="model label to record in results.md")
    parser.add_argument("--timeout", type=int, default=180, help="seconds per case (default: 180)")
    parser.add_argument("--dry-run", action="store_true", help="print the cases and exit without running them")
    parser.add_argument("--fail-on-manual", action="store_true", help="exit 1 when a case has no assertions")
    args = parser.parse_args(argv)

    try:
        gpt = gptlib.resolve(args.name)
    except GptError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    cases, source = gptlib.load_cases(gpt)
    if not cases:
        print(f"error: {gptlib.relative(gpt)} has no cases in tests.md or evals/evals.json", file=sys.stderr)
        return 1

    if args.dry_run:
        for case in cases:
            kind = "check" if case.assertions else "manual"
            print(f"{case.number}. {case.title} [{kind}]")
        return 0
    if not args.cmd:
        print("error: --cmd is required unless you use --dry-run", file=sys.stderr)
        return 2

    results = []
    for case in cases:
        if case.assertions == 0:
            print(f"{case.number}. {case.title}: manual (no assertions)")
            results.append((case, "manual", "no assertions"))
            continue
        passed, evidence, _ = run_case(args.cmd, case, args.timeout)
        status = "pass" if passed else "fail"
        print(f"{case.number}. {case.title}: {status} — {gptlib.one_line(evidence, 100)}")
        results.append((case, status, evidence))

    (gpt / "results.md").write_text(
        render(results, cases, source, args.cmd, args.model), encoding="utf-8"
    )
    print(f"\nwrote {gptlib.relative(gpt / 'results.md')}")

    failed = sum(1 for r in results if r[1] == "fail")
    manual = sum(1 for r in results if r[1] == "manual")
    if failed:
        return 1
    if manual and args.fail_on_manual:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
