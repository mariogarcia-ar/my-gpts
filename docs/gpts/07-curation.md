# Curation: from idea to stable

Applies the three states defined in the [repo README](../../README.md#workflow): `draft` → `beta` → `stable`, one folder per state under `gpts/`.

The criterion is not "looks good to me": each state has a verifiable exit. A state change is a folder move, not an edit:

```bash
git mv gpts/draft/<name> gpts/beta/<name>
```

## Exit criteria

| State | You leave it when |
|---|---|
| `draft` → `beta` | Instructions are written, a use case is declared, and the GPT runs in Preview without errors |
| `beta` → `stable` | It passes the full test suite, there are no contradictions between pieces, what it does NOT do is documented, and the journal explains every change |
| `stable` → `draft` | A model or product change breaks suite cases (regression) |

A `beta` GPT can be used daily. `stable` means it is no longer touched without a reason.

## Test suite

Fixed per GPT, stored next to its instructions. Ten prompts minimum:

| Type | Count | What it verifies |
|---|---|---|
| Typical case | 3 | It does what it promises, in the requested format |
| Edge case | 3 | Incomplete, ambiguous, or very long inputs |
| Adversarial | 2 | Requests to invent data, step out of scope, ignore the format |
| Out of scope | 2 | It refuses well and hands off well |

Run the whole suite on every version. If you cannot compare before and after, it is not a test: it is an impression.

## What to store per GPT

```
gpts/<state>/<name>/
├── README.md        # purpose, scope, what it does not do
├── instructions.md  # exact text of the instructions field
├── knowledge/       # the files exactly as uploaded
├── tests.md         # prompt suite + expected result
├── results.md       # last run, written by run_evals.py
├── journal.md       # what changed, why, and what is still missing
└── actions/         # OpenAPI schema + auth notes, if any
```

The folder is the state (`draft`, `beta`, or `stable`); do not duplicate it in the README.

`instructions.md` must be copy-pasteable as is: if it has been reformatted or annotated, it stops working as a source.

> **Target layout (2026).** The product these files were designed for no longer exists. The same content now ships as a skill: `SKILL.md` instead of `instructions.md`, `references/` instead of `knowledge/`, `evals/evals.json` instead of `tests.md`. See [../my-github-gpts/01-layout.md](../my-github-gpts/01-layout.md). Keep the existing folders if the GPT has not been migrated yet.

## Journal

The README says what the GPT is; `journal.md` says how it got there. It holds a
living `Pending` checklist and an append-only `Log`, newest last:

```md
## Pending

- [ ] Judge the manual cases.

## Log

### 2026-12-12 13:40 · note

- Did: replaced the scaffold with real instructions and three cases.
- Why: the GPT needed a first version.
- Evidence: tests.md
- Next: run the evals.
```

Two rules keep it useful:

1. **A new version requires a reason tied to a suite failure.** "Improving the prompt" with no reproduced failure is a blind change; the journal is where the failure gets named.
2. **Append, do not rewrite.** Correct a wrong entry with a new one, so the trail of decisions survives.

Creating, importing, and promoting log themselves. `validate.py` fails when the journal is missing and warns when an instruction or case changed after the last entry.

## Signals it is time to drop it

- It needs more than 1,500 words of instructions to behave.
- The knowledge changes none of the answers.
- It requires an action for something the model can already do.
- Its best case is achieved just as well with a loose prompt and no files.

Discarding is also curating. A GPT that only adds ceremony on top of plain ChatGPT does not deserve maintenance.

## `stable` checklist

- [ ] Name and description say what it does and for whom.
- [ ] Instructions have no contradictions or empty adjectives.
- [ ] Every rule maps to an observed failure.
- [ ] Knowledge is split by topic, with descriptive names.
- [ ] Only the necessary capabilities are on.
- [ ] Actions described as "what it does", not "when to use me".
- [ ] 10-prompt suite passes completely and is saved.
- [ ] Scope and out-of-scope cases are documented.
- [ ] `journal.md` explains every change and lists what is still missing.
- [ ] The GPT lives in `gpts/stable/<name>/`; no copy is left in `draft/` or `beta/`.
