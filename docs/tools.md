# Lifecycle tools

Seven scripts in `scripts/` cover the whole cycle:

```
create or import -> validate -> evaluate -> promote -> package -> maintain
```

They only move files you own and write `results.md` and `journal.md`. Nothing publishes anywhere.

| Stage | Tool | What it does |
|---|---|---|
| Create | `new_gpt.py` | Scaffolds `gpts/draft/<name>/` with README, instructions, knowledge, three stub cases, and a journal |
| Import | `import_gpt.py` | Brings in a prompt file or adapts an existing GPT folder; never overwrites authored content |
| Validate | `validate.py` | Checks structure, state, cases, journal, stale results, and common secret patterns |
| Evaluate | `run_evals.py` | Runs each case against a command and writes `results.md` |
| Promote | `promote_gpt.py` | Moves `draft` -> `beta` -> `stable`; `--demote` moves `stable` -> `beta` |
| Package | `build_plugin.py` | Builds an Agent Plugin under `dist/`, with `--version` |
| Maintain | `journal.py` | Appends to the journal and manages its Pending list |

`scripts/gptlib.py` holds the shared code: name resolution across states, case parsing, `git mv`, and the secret patterns.

## Walkthrough

```bash
python scripts/new_gpt.py my-gpt -d "What it does and when to use it" --license MIT
# or bring in existing material instead of starting empty:
python scripts/import_gpt.py ./old-material my-gpt -d "What it does and when to use it" --origin <url>
# fill in the license and the cases
python scripts/validate.py my-gpt
python scripts/promote_gpt.py my-gpt
python scripts/run_evals.py my-gpt --cmd "ollama run <model>"
python scripts/promote_gpt.py my-gpt
python scripts/build_plugin.py my-gpt --version 0.1.0
```

Each tool resolves the GPT by name across `gpts/draft/`, `gpts/beta/`, and `gpts/stable/`, so the name never changes with the state. Moving a folder uses `git mv` when the files are tracked.

## Case format

`tests.md` holds the cases. Each one starts with `## ` and uses these keys:

| Key | Meaning |
|---|---|
| `Input:` | Text sent to the model on stdin |
| `Expected:` | What a good answer must do; read by the human or the agent |
| `Contains:` | Phrase that must appear; separate several with a pipe character |
| `Does not contain:` | Phrase that must not appear |

```md
## Case 1: typical critique

Input: Here's the intro to my article. Make it better.

Expected:
- Names concrete problems and offers a rewrite.

Contains: cliché | rewrite
Does not contain: great idea
```

A case without `Contains:` or `Does not contain:` is **manual**: `run_evals.py` records it as `manual` and leaves the judgement to you. `promote_gpt.py` refuses to reach `stable` while manual cases exist, unless you pass `--allow-manual`.

The Spanish keys `Contiene:` and `No contiene:` are still accepted, because imported material often uses them.

## Journal

`journal.md` answers two questions: what did I do, and what is missing. It has a
living `Pending` checklist and an append-only `Log`; entries are never rewritten.

```md
# Journal

## Pending

- [ ] Judge the manual cases.

## Log

### 2026-12-12 13:40 · note

- Did: replaced the scaffold with real instructions and three cases.
- Why: the GPT needed a first version.
- Evidence: tests.md
- Next: run the evals.
```

`new_gpt.py`, `import_gpt.py`, and `promote_gpt.py` append their own entry, including
the results summary when one exists. For everything else, write it yourself:

```bash
python scripts/journal.py <name> -m "what changed" --why "the reason" --evidence "case 3" --next "what remains"
python scripts/journal.py <name> --pending "an open item"
python scripts/journal.py <name> --done "part of an open item's text"
python scripts/journal.py <name> --show
```

`validate.py` fails when the journal is missing and warns when an instruction,
case, or result file changed after the last entry: an unlogged change is
indistinguishable from one you forgot.

## Exit codes

| Code | Meaning |
|---|---|
| 0 | No errors. `validate.py` may still print warnings |
| 1 | Errors, a failing case, or a blocked promotion |
| 2 | Bad arguments, for example a name with capitals |

`validate.py --strict` turns warnings into a failure. `promote_gpt.py --force` skips the gates.

## What the tools do not do

- **Text, not quality.** `run_evals.py` checks that phrases appear or do not appear. It cannot tell a good answer from a plausible one; that is what the `manual` label is for.
- **No model of their own.** `--cmd` is any command that reads the prompt on stdin and writes the answer on stdout. Without it there is no run.
- **`evals/evals.json` is counted, not checked.** The tools read that layout for structure, but only `tests.md` carries `Contains:` keys.
- **No marketplace.** `build_plugin.py` writes a local package under `dist/`; publishing is manual and waits for other people to install the plugins.
- **The journal is not evidence.** It explains decisions; `results.md` is what proves the cases pass. Never write "all cases pass" in the journal without a run behind it.
- **Tested with a simulated command, not with a real provider.** The walkthrough above was exercised end to end with a stub model, which proves the plumbing, not the evals.

> First-party material. Written for this repository on 2026-12-12; same license as the repository.
