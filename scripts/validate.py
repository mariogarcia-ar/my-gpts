"""Check structure, state, cases, stale evals, and some secret patterns."""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

import gptlib
from gptlib import GptError

MIN_CASES = 3
STATE_FIELD_RE = re.compile(r"^\s*(?:state|estado)\s*:", re.I | re.M)
UNKNOWN_LICENSE_RE = re.compile(r"(?i)(?:license|licencia)\s*[:\-]\s*(?:unknown|desconocida)")


class Finding:
    __slots__ = ("level", "message")

    def __init__(self, level: str, message: str) -> None:
        self.level = level
        self.message = message

    def __repr__(self) -> str:
        return f"{self.level}: {self.message}"


def check(gpt: Path, max_age_days: int = 30):
    findings = []

    def add(level: str, message: str) -> None:
        findings.append(Finding(level, message))

    state = gptlib.state_of(gpt)
    if state not in gptlib.STATES:
        add("ERROR", f"'{gptlib.relative(gpt)}' is not inside a state folder ({', '.join(gptlib.STATES)})")
    if not gptlib.NAME_RE.match(gpt.name):
        suggestion = re.sub(r"[^a-z0-9]+", "-", gpt.name.lower()).strip("-")
        add("WARN", f"name '{gpt.name}' should be lowercase with hyphens (suggested: '{suggestion}')")
    if len(gptlib.find_gpts(gpt.name)) > 1:
        add("ERROR", "the same name exists in more than one state")

    readme = gpt / "README.md"
    if not readme.is_file():
        add("ERROR", "missing README.md")
    else:
        text = readme.read_text(encoding="utf-8", errors="replace")
        if STATE_FIELD_RE.search(text):
            add("WARN", "README repeats the state; the folder is the state")
        if "## Origins" not in text:
            add("WARN", "README has no '## Origins' section (source, date, license)")
        elif UNKNOWN_LICENSE_RE.search(text):
            add("WARN", "README records an unknown license")

    instructions = None
    for name in ("instructions.md", "SKILL.md"):
        candidate = gpt / name
        if candidate.is_file() and candidate.read_text(encoding="utf-8", errors="replace").strip():
            instructions = candidate
            break

    team = gptlib.is_team(gpt)
    roles = gptlib.role_instructions(gpt)
    if not instructions:
        what = "instructions.md or SKILL.md (the team orchestrator)" if team else "instructions.md or SKILL.md"
        add("ERROR", f"missing non-empty {what}")

    if team:
        if len(roles) < 2:
            add("ERROR", f"a team needs at least 2 roles under roles/; found {len(roles)}")
        elif len(roles) > 8:
            add("WARN", f"{len(roles)} roles is a lot for one orchestrator; consider splitting the team")
        for role, file in roles:
            if file is None:
                add("ERROR", f"role '{role}' has no non-empty instructions.md")
            if not gptlib.NAME_RE.match(role):
                suggestion = re.sub(r"[^a-z0-9]+", "-", role.lower()).strip("-")
                add("WARN", f"role '{role}' should be lowercase with hyphens (suggested: '{suggestion}')")
        if readme.is_file():
            text = readme.read_text(encoding="utf-8", errors="replace")
            if "## Roles" not in text:
                add("WARN", "team README has no '## Roles' section listing who does what")
            if "handoff" not in text.lower():
                add("WARN", "team README does not describe the handoff between roles")

    def has_knowledge() -> bool:
        if (gpt / "knowledge").is_dir() or (gpt / "references").is_dir():
            return True
        return any((path / "knowledge").is_dir() or (path / "references").is_dir() for _, path in roles)

    if not has_knowledge():
        add("WARN", "missing knowledge/ or references/ directory (at team or role level)")

    cases, source = gptlib.load_cases(gpt)
    if not source:
        add("ERROR", "missing tests.md or evals/evals.json")
    else:
        if not cases:
            add("ERROR", f"{source} has no cases")
        elif len(cases) < MIN_CASES:
            add("ERROR", f"{source} has {len(cases)} case(s); at least {MIN_CASES} required")
        if cases and all(case.assertions == 0 for case in cases):
            add("WARN", "no case has 'Contains:' or 'Does not contain:'; every case is manual")
        for case in cases:
            label = f"case {case.number} ('{gptlib.one_line(case.title, 40)}')"
            if not case.input.strip():
                add("ERROR", f"{label} has no Input")
            if not case.expected.strip():
                add("WARN", f"{label} has no Expected result")
        if team and not any(
            re.search(r"handoff|hand-off|route|routing|delegat|hand ?over", f"{case.title} {case.input} {case.expected}", re.I)
            for case in cases
        ):
            add("WARN", "no case covers routing or handoff between roles; a team fails there first")

    scaffolded = [gpt / "README.md", gpt / "tests.md", instructions]
    scaffolded += [file for _, file in roles if file is not None]
    for path in scaffolded:
        if path is not None and path.is_file() and gptlib.is_scaffold(path):
            add("WARN", f"{gptlib.relative(path)} is still a scaffold; replace the placeholders")

    journal = gptlib.journal_path(gpt)
    if not journal.is_file():
        add("ERROR", "missing journal.md: what changed and what is missing lives there")
    else:
        text = journal.read_text(encoding="utf-8", errors="replace")
        if not re.search(r"^### ", text, re.M):
            add("WARN", "journal.md has no entries")
        recorded = gptlib.last_promotion_state(gpt)
        if recorded and recorded != state:
            add("WARN", f"journal records the last move to {recorded}, but the folder says {state}")
        stamp = journal.stat().st_mtime
        watched = [gpt / "README.md", gpt / "instructions.md", gpt / "SKILL.md", gpt / "tests.md", gpt / "results.md"]
        watched += [file for _, file in roles if file is not None]
        touched = [
            gptlib.relative(path)
            for path in watched
            if path.is_file() and path.stat().st_mtime > stamp + 1
        ]
        if touched:
            add("WARN", "changed after the last journal entry: " + ", ".join(sorted(touched)))

    results = gpt / "results.md"
    if not results.is_file():
        if state == "stable":
            add("ERROR", "stable GPT has no results.md")
        else:
            add("WARN", "no results.md yet; run scripts/run_evals.py before promoting")
    else:
        text = results.read_text(encoding="utf-8", errors="replace")
        match = re.search(r"^-\s*Date:\s*(.+)$", text, re.M)
        stamp = gptlib.parse_date(match.group(1)) if match else None
        if stamp is None:
            stamp = dt.datetime.fromtimestamp(results.stat().st_mtime).astimezone()
        age = (gptlib.now() - stamp).days
        if age > max_age_days:
            add("WARN", f"results.md is {age} days old (limit {max_age_days}); rerun the evals")

    for path, text in gptlib.text_files(gpt):
        if path.name.startswith(".env"):
            add("ERROR", f"environment file inside the GPT: {gptlib.relative(path)}")
        for label, snippet in gptlib.find_secrets(text):
            add("ERROR", f"possible {label} in {gptlib.relative(path)}: {snippet}")

    return findings


def report(gpt: Path, findings) -> tuple:
    errors = sum(1 for f in findings if f.level == "ERROR")
    warnings = sum(1 for f in findings if f.level == "WARN")
    print(f"{gptlib.relative(gpt)}")
    for finding in findings:
        print(f"  {finding.level:<5} {finding.message}")
    if not findings:
        print("  OK    no findings")
    pending = gptlib.pending_items(gpt)
    if pending:
        print(f"  NOTE  {len(pending)} pending item(s) in journal.md; run scripts/journal.py <name> --show")
    return errors, warnings


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", nargs="?", help="GPT name")
    parser.add_argument("--all", action="store_true", help="check every GPT under gpts/")
    parser.add_argument("--max-age-days", type=int, default=30, help="days before results.md counts as stale")
    parser.add_argument("--strict", action="store_true", help="treat warnings as failures")
    args = parser.parse_args(argv)

    if not args.all and not args.name:
        parser.error("provide a GPT name or --all")

    try:
        targets = gptlib.gpt_dirs() if args.all else [gptlib.resolve(args.name)]
    except GptError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    if not targets:
        print("no GPTs under gpts/", file=sys.stderr)
        return 1

    errors = warnings = 0
    for gpt in targets:
        e, w = report(gpt, check(gpt, args.max_age_days))
        errors += e
        warnings += w

    print(f"\n{errors} error(s), {warnings} warning(s)")
    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
