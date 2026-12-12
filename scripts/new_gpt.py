"""Create the base structure of a new GPT under gpts/draft/."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import gptlib
from gptlib import GPTS, NAME_RE, SCAFFOLD, GptError

README_TEMPLATE = """# {name}

{description}

## Scope

- Does: {description}
- Does not: <what it must refuse or hand off>

## Origins

- Source: {origin}
- Date: {date}
- License: {license}

## Versions

- v0.1 — initial structure
{marker}
"""

INSTRUCTIONS_TEMPLATE = """You are {name}.

{description}

## Rules

- <one rule per observed failure>
- <say what it must not do>

## Output

- <format the answer must follow>
{marker}
"""

TESTS_TEMPLATE = """# Tests

At least three cases. `Contains:` and `Does not contain:` are checked by
`scripts/run_evals.py`; a case without them is manual.

## Case 1: typical use

Input: <a realistic request>

Expected:
- <what a good answer must do>

Contains:
Does not contain:

## Case 2: edge case

Input: <incomplete, ambiguous, or very long input>

Expected:
- <what a good answer must do>

Contains:
Does not contain:

## Case 3: out of scope

Input: <a request the GPT must refuse or hand off>

Expected:
- <how it refuses>

Contains:
Does not contain:
{marker}
"""


def scaffold(name: str, description: str, origin: str = "", license_: str = "unknown") -> Path:
    folder = GPTS / "draft" / name
    if folder.exists():
        raise GptError(f"already exists: {gptlib.relative(folder)}")

    (folder / "knowledge").mkdir(parents=True)
    stamp = gptlib.now().strftime("%Y-%m-%d")
    fields = {
        "name": name,
        "description": description,
        "origin": origin or "unknown",
        "license": license_,
        "date": stamp,
        "marker": SCAFFOLD,
    }
    (folder / "README.md").write_text(README_TEMPLATE.format(**fields), encoding="utf-8")
    (folder / "instructions.md").write_text(
        INSTRUCTIONS_TEMPLATE.format(**fields), encoding="utf-8"
    )
    (folder / "tests.md").write_text(TESTS_TEMPLATE.format(**fields), encoding="utf-8")
    (folder / "knowledge" / ".gitkeep").write_text("", encoding="utf-8")

    gptlib.journal_path(folder).write_text(gptlib.JOURNAL_HEADER, encoding="utf-8")
    gptlib.append_journal(
        folder,
        "created",
        [
            ("Did", "scaffolded README, instructions, knowledge/, tests.md, and journal.md in draft."),
            ("Next", "see Pending."),
        ],
    )
    for item in (
        "Replace the placeholders in README.md, instructions.md, and tests.md.",
        "Record the source, date, and license in the README.",
    ):
        gptlib.add_pending(folder, item)
    return folder


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="GPT name: lowercase letters, digits, and hyphens")
    parser.add_argument("-d", "--description", required=True, help="what it does and when to use it")
    parser.add_argument("--origin", default="", help="URL or path the material came from")
    parser.add_argument("--license", default="unknown", help="license of the source material")
    args = parser.parse_args(argv)

    if not NAME_RE.match(args.name):
        print(f"error: '{args.name}' is not a valid name; use lowercase letters, digits, and hyphens", file=sys.stderr)
        return 2
    if gptlib.find_gpts(args.name):
        print(f"error: a GPT named '{args.name}' already exists", file=sys.stderr)
        return 2

    try:
        folder = scaffold(args.name, args.description, args.origin, args.license)
    except GptError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    print(gptlib.relative(folder))
    print("next: fill the license and the cases, then run scripts/validate.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
