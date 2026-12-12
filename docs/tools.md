# Lifecycle tools

Seven scripts in `scripts/` cover the whole cycle:

```
create or import -> validate -> evaluate -> promote -> package -> maintain
```

They only move files you own and write `results.md` and `journal.md`. Nothing publishes anywhere.

| Stage | Tool | What it does |
|---|---|---|
| Create | `new_gpt.py` | Scaffolds `gpts/draft/<name>/` with README, instructions, knowledge, three stub cases, and a journal; `--team` scaffolds a multi-role team instead |
| Import | `import_gpt.py` | Brings in a prompt file or adapts an existing GPT folder; never overwrites authored content |
| Validate | `validate.py` | Checks structure, state, cases, journal, stale results, team roles, and common secret patterns |
| Evaluate | `run_evals.py` | Runs each case against a command and writes `results.md` |
| Promote | `promote_gpt.py` | Moves `draft` -> `beta` -> `stable`; `--demote` moves `stable` -> `beta` |
| Package | `build_plugin.py` | Builds an Agent Plugin under `dist/`, with `--version` |
| Maintain | `journal.py` | Appends to the journal and manages its Pending list |

`scripts/gptlib.py` holds the shared code: name resolution across states, case parsing, `git mv`, role discovery, and the secret patterns.

## One agent or a team

A GPT in this repository is either a **single agent** or a **team of role agents**. The state
folder, the journal, the cases and the promotion gates are identical; what changes is whether the
work is split by role.

**Single** — one prompt does everything:

```
gpts/<state>/<name>/
├── README.md          # what it does, origins, debugging notes
├── instructions.md    # the agent
├── knowledge/
├── tests.md
├── results.md
└── journal.md
```

**Team** — `instructions.md` is the orchestrator (routing and handoffs) and each role lives in
`roles/<role>/`:

```
gpts/<state>/<name>/
├── README.md          # includes a Roles table and the handoff contract
├── instructions.md    # the orchestrator: classify, route, carry artifacts
├── roles/
│   ├── sa/
│   │   ├── instructions.md
│   │   └── knowledge/
│   ├── ba/ …
│   ├── pm/ …
│   ├── dev/ …
│   └── qa/ …
├── knowledge/         # shared reference material
├── tests.md           # cases: routing, handoff, back-edge, out of scope
├── results.md
└── journal.md
```

Teams exist because one prompt degrades when it has to hold five sets of standards at once: the
architectural trade-off, the requirement, the plan, the code and the test compete for the same
instructions. Split them and each role can be validated on its own artifact.

```bash
# five roles, one folder
python scripts/new_gpt.py delivery-team -d "Turns a request into a designed, planned, built and verified change" --team

# custom roles
python scripts/new_gpt.py pricing-squad -d "Prices new contracts end to end" --team ba,pricing,legal
```

`--team` without a value scaffolds `sa,ba,pm,dev,qa`. Role names follow the same rule as GPT
names: lowercase, digits, hyphens. `validate.py` enforces, for a team:

| Rule | Severity |
|---|---|
| At least 2 roles under `roles/` | error |
| Every role has a non-empty `instructions.md` (or `SKILL.md`) | error |
| Non-empty orchestrator at the root (`instructions.md` or `SKILL.md`) | error |
| More than 8 roles: split the team | warning |
| Role names lowercase with hyphens | warning |
| README has `## Roles` and describes the handoff | warning |
| At least one case covers routing or handoff | warning |
| `knowledge/` at team or role level | warning if absent |

A team is packaged as one skill: `build_plugin.py` copies `roles/` inside the skill and derives
`SKILL.md` from the orchestrator, so the whole team installs and moves between states as a unit.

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

A team follows the same walkthrough; only the scaffold step changes:

```bash
python scripts/new_gpt.py delivery-team -d "…" --team sa,ba,pm,dev,qa
python scripts/validate.py delivery-team   # now also checks roles and the orchestrator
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
- **No orchestration engine.** A team is instructions, not code: there is no runtime that enforces the routing table or the one-bounce rule in `tests.md`. The orchestrator follows the prompt the way any single agent does, and the cases are what catch it when it does not.
- **No model of their own.** `--cmd` is any command that reads the prompt on stdin and writes the answer on stdout. Without it there is no run.
- **`evals/evals.json` is counted, not checked.** The tools read that layout for structure, but only `tests.md` carries `Contains:` keys.
- **No marketplace.** `build_plugin.py` writes a local package under `dist/`; publishing is manual and waits for other people to install the plugins.
- **The journal is not evidence.** It explains decisions; `results.md` is what proves the cases pass. Never write "all cases pass" in the journal without a run behind it.
- **Tested with a simulated command, not with a real provider.** The walkthrough above was exercised end to end with a stub model, which proves the plumbing, not the evals.

> First-party material. Written for this repository on 2026-12-12; same license as the repository.
