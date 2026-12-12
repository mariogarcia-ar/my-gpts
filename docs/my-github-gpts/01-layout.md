# Layout

One rule decides everything: **a skill is a folder whose name matches its `name` and that contains `SKILL.md`.** Keep that shape in the collection, and packaging becomes mechanical.

## The repository

```
my-gpts/
├── AGENTS.md                  # how to work in this repo
├── README.md                  # collection index + states
├── gpts/
│   ├── <name>/
│   │   ├── SKILL.md           # frontmatter + the instructions
│   │   ├── README.md          # scope, what it does NOT do, changelog
│   │   ├── references/        # knowledge, loaded on demand
│   │   ├── scripts/           # optional, executable helpers
│   │   └── evals/
│   │       └── evals.json     # test cases
│   └── ...
└── docs/                      # these guides
```

`gpts/<name>/` **is** a valid skill directory. Nothing to convert while authoring.

## Repo-level `AGENTS.md`

This is the file that teaches any agent how to maintain the collection. Keep it short:

```markdown
# Working in this repository

* Each GPT is a skill under `gpts/<name>/`, with `SKILL.md` at its root.
* The skill `name` matches the folder: lowercase, digits, hyphens only.
* `description` says what the skill does AND when to use it. Never a slogan.
* Knowledge goes in `references/`, one topic per file, named descriptively.
* Every GPT has at least 3 evals in `evals/evals.json` before leaving `draft`.
* Never paste a whole style guide into `SKILL.md`; link a reference file instead.
* State lives in the root `README.md` table only. Do not duplicate it.
```

Those seven lines prevent most of the mistakes this repository can make.

## How a skill gets discovered

Clients only read their documented locations. The Copilot harness reads `.github/skills/<name>/SKILL.md`, which is **not** `gpts/<name>`.

Three ways to bridge that, in order of preference:

| Approach | Command | Trade-off |
|---|---|---|
| Copy on demand | `cp -r gpts/<name> <project>/.github/skills/` | One step, explicit, works everywhere |
| Symlink while developing | `ln -s "$PWD/gpts/<name>" <project>/.github/skills/<name>` | Instant feedback; needs developer mode on Windows |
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
| GPT | State | Trigger | Replaces |
|---|---|---|---|
| brutally-honest-critic | beta | Brutal editing of prose | Jordan Gibbs' GPT |
| gpt-name | draft | ... | ... |
```

State in one place. Duplicated state in three files cannot be kept consistent by hand, and a stale state is worse than no state.
