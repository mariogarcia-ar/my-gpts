# my-gpts

A curated collection of GPTs for different scenarios, with their material and instructions versioned so they never have to be rewritten from scratch.

## Workflow

Each GPT moves through three states, which keeps refactoring incremental:

| State | Folder | Meaning |
|---|---|---|
| `draft` | `gpts/draft/` | Concept noted down, material incomplete |
| `beta` | `gpts/beta/` | Working prompt in use, still changing |
| `stable` | `gpts/stable/` | Curated and validated: ready to reuse |

The folder is the state: promoting a GPT is a `git mv` to the next folder.

## Lifecycle tools

`scripts/` drives the whole cycle, so the rules live in code instead of memory:

```
create or import -> validate -> evaluate -> promote -> package -> maintain
```

| Stage | Tool |
|---|---|
| Create | `scripts/new_gpt.py <name> -d "<description>"` |
| Import | `scripts/import_gpt.py <source> <name> -d "<description>"` |
| Validate | `scripts/validate.py <name>` or `--all` |
| Evaluate | `scripts/run_evals.py <name> --cmd "<command>"` |
| Promote | `scripts/promote_gpt.py <name>` (`--demote` to go back) |
| Package | `scripts/build_plugin.py <name> --version 0.1.0` |
| Maintain | `scripts/journal.py <name> -m "<what changed>"` (also `--pending`, `--done`, `--show`) |

Full description, case format, and limits: [docs/tools.md](./docs/tools.md).

## Journal

Every GPT keeps a `journal.md`: a dated log of what changed and a `Pending`
list of what is missing. It is the answer to "what did I do, and what is left",
so it is a file, not a memory.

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

Creating, importing, and promoting append their own entry. `validate.py` fails
when the journal is missing and warns when it is older than the files it
describes.

## Structure

```
gpts/
├── draft/
│   └── <gpt-name>/
│       ├── README.md      # What it does, origins, debugging notes
│       ├── instructions.md
│       ├── knowledge/
│       ├── tests.md
│       ├── results.md     # Last eval run, written by run_evals.py
│       └── journal.md     # Dated log of changes + Pending list
├── beta/
└── stable/
docs/gpts/             # Build and curation guide
```

## Where the material comes from

The original material will not always be available: some GPTs will be clones or reconstructions, gathering code and instructions from different sources until a working version exists.

### Sources

- [gptstore.ai](https://gptstore.ai/es/gpts) — most-used GPTs.
- [B3o/GPTS-Prompt-Collection](https://github.com/B3o/GPTS-Prompt-Collection) — extensive collection of system prompts extracted from public GPTs.
- [tjadamlee/GPTs-prompts](https://github.com/tjadamlee/GPTs-prompts) — instructions from well-known GPTs (coding, SEO, writing, analysis).
- [f/prompts.chat](https://github.com/f/prompts.chat) — open repository of prompts and structured roles.
- Official plugin directory (`chatgpt.com/plugins`) — GPTs migrated to the new format.

> Custom GPTs retire on December 11, 2026; their replacement is *plugins* (skills + apps). The GPT Store no longer accepts new publications. Community repositories remain the way to recover old instructions.

## Documentation

- [docs/tools.md](./docs/tools.md) — lifecycle tools: create, import, validate, evaluate, promote, package.
- [docs/my-github-min/](./docs/my-github-min/README.md) — minimal Copilot setup: three files, one page.
- [docs/my-github/](./docs/my-github/README.md) — full Copilot customization reference: instructions, skills, agents, hooks, MCP.
- [docs/stack-2026/](./docs/stack-2026/README.md) — what the 2026 agent stack actually is: standards, deprecations, choices.
- [docs/my-github-gpts/](./docs/my-github-gpts/README.md) — the stack for building the GPTs in this collection: skills, evals, packaging.
- [docs/stack-github/](./docs/stack-github/README.md) — the GitHub agent stack: surfaces, customizations, review, automation, governance.
- [docs/gpts/](./docs/gpts/README.md) — building GPTs: anatomy, instructions, knowledge, capabilities, actions, lifecycle, curation.
- [docs/gpts-best/](./docs/gpts-best/README.md) — best GPTs by category: 51 categories, the ten most rated in each.
