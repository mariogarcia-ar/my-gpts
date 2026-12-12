"""Record what changed in a GPT and what is still pending, in its journal.md.

Every state change is logged by the other tools; use this one for the changes
that only you can explain: a rewritten instruction, a case that now fails, a
decision to drop something.
"""
from __future__ import annotations

import argparse
import sys

import gptlib
from gptlib import GptError


def show(gpt) -> int:
    pending = gptlib.pending_items(gpt)
    print(gptlib.relative(gpt))
    print(f"pending: {len(pending)}")
    for item in pending:
        print(f"  - [ ] {item}")
    journal = gptlib.journal_path(gpt)
    if not journal.is_file():
        print("no journal.md yet")
        return 0
    entries = [
        line.strip()
        for line in journal.read_text(encoding="utf-8").splitlines()
        if line.startswith("### ")
    ]
    print(f"entries: {len(entries)}")
    for entry in entries[-3:]:
        print(f"  {entry.lstrip('# ').strip()}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("name", help="GPT name")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-m", "--message", help="what changed: one sentence for the log")
    group.add_argument("--pending", help="add an open item to the Pending list")
    group.add_argument("--done", help="mark a Pending item as done, by its text")
    group.add_argument("--show", action="store_true", help="print pending items and the last entries")
    parser.add_argument("--why", default="", help="reason for the change")
    parser.add_argument("--evidence", default="", help="case, result, or run that supports the change")
    parser.add_argument("--next", default="", help="what remains after this change")
    args = parser.parse_args(argv)

    try:
        gpt = gptlib.resolve(args.name)
    except GptError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    if args.show:
        return show(gpt)

    try:
        if args.pending:
            outcome = gptlib.add_pending(gpt, args.pending)
            print(f"{outcome}: {args.pending}")
            return 0
        if args.done:
            outcome = gptlib.mark_pending_done(gpt, args.done)
            if not outcome:
                print(f"error: no pending item matches '{args.done}'", file=sys.stderr)
                return 1
            print(f"{outcome}")
            return 0
    except GptError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    fields = [("Did", args.message), ("Why", args.why), ("Evidence", args.evidence), ("Next", args.next)]
    gptlib.append_journal(gpt, "note", fields)
    print(gptlib.relative(gptlib.journal_path(gpt)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
