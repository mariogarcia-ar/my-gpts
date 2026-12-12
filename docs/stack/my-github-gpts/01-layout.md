# Layout

One rule decides everything: **a skill is a folder whose name matches its `name` and that contains `SKILL.md`.** Keep that shape in the collection, and packaging becomes mechanical.

## The repository

```
my-gpts/
├── AGENTS.md                  # how to work in this repo
├── README.md                  # collection index
├── scripts/                   # lifecycle tools: create, import, validate, evaluate, promote, package, journal
├── gpts/
│   ├── draft/
│   ├── beta/
│   └── stable/
│       └── <name>/            # same skill layout in every state
│           ├── SKILL.md       # frontmatter + the instructions
│           ├── README.md      # scope, what it does NOT do, origins
│           ├── references/    # knowledge, loaded on demand
│           ├── scripts/       # optional, executable helpers
│           ├── evals/
│           │   └── evals.json # test cases
│           ├── results.md     # last run, written by run_evals.py
│           └── journal.md     # what changed, why, and what is still missing
└── docs/                      # these guides
```

`gpts/<state>/<name>/` **is** a valid skill directory. The state is the folder; there is no state field to keep in sync.

## Repo-level `AGENTS.md`

This is the file that teaches any agent how to maintain the collection. Keep it short:

```markdown
# Working in this repository

* Each GPT is a skill under `gpts/<state>/<name>/`, with `SKILL.md` at its root.
* `state` is `draft`, `beta`, or `stable`; promoting a GPT is a folder move.
* The skill `name` matches the folder: lowercase, digits, hyphens only.
* `description` says what the skill does AND when to use it. Never a slogan.
* Knowledge goes in `references/`, one topic per file, named descriptively.
* Every GPT has at least 3 evals in `evals/evals.json` before leaving `draft`.
* Never paste a whole style guide into `SKILL.md`; link a reference file instead.
* State is the folder only. Do not repeat it in the README or the index.
* Every change appends an entry to `journal.md`; what is missing goes in its Pending list.
```

Those lines prevent most of the mistakes this repository can make.

## How a skill gets discovered

Clients only read their documented locations. The Copilot harness reads `.github/skills/<name>/SKILL.md`, which is **not** `gpts/<state>/<name>`.

Three ways to bridge that, in order of preference:

| Approach | Command | Trade-off |
|---|---|---|
| Copy on demand | `cp -r gpts/<state>/<name> <project>/.github/skills/` | One step, explicit, works everywhere |
| Symlink while developing | `ln -s "$PWD/gpts/<state>/<name>" <project>/.github/skills/<name>` | Instant feedback; needs developer mode on Windows |
| Package as a plugin | see [04-ship.md](./04-ship.md) | One-step install, needs `plugin.json` |

Do not invent a fourth option: there is no documented setting that makes a client read an arbitrary folder as a skill library. `chat.agentSkillsLocations` exists but is Local-harness-only and deprecated.

## Verifying discovery

1. Start a new chat (old sessions cache the inventory).
2. Type `/` — the skill must be listed.
3. Run it once on a small task and check the tool activity, not just the answer.

If it is missing, the order of suspects is always: wrong folder → wrong `name` characters → session not restarted. A skill whose `name` contains a slash, colon, dot, or namespace **fails silently**.

## Where the index lives

One table in the root `README.md`, one row per GPT:

```markdown
| GPT | Folder | Trigger | Replaces |
|---|---|---|---|
| brutally-honest-critic | beta/brutally-honest-critic | Brutal editing of prose | Jordan Gibbs' GPT |
| gpt-name | draft/gpt-name | ... | ... |
```

The folder path carries the state, so the index reads the state without storing a second copy of it. Duplicated state in three files cannot be kept consistent by hand, and a stale state is worse than no state.
