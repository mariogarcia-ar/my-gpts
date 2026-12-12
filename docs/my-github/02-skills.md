# Agent skills

A skill is a folder with a `SKILL.md` plus optional scripts, templates, and references. It packages a **workflow**, where instructions package **conventions**. Skills follow the open [agentskills.io](https://agentskills.io) standard, so they also work in Copilot CLI and the Copilot app.

That standard is now governed under the Linux Foundation's Agentic AI Foundation and implemented by 40+ clients, so the format — not the folder — is what you should learn. `.github/skills/` is only where the Copilot harness looks for it.

## Skill vs instructions

| | Skill | Instructions |
|---|---|---|
| Teaches | A capability or multi-step workflow | Coding standards and context |
| Contains | Instructions, scripts, examples, resources | Instructions only |
| Loads | On demand: when relevant or invoked | Always, or by glob |
| Good for | Testing, debugging, release process, scaffolding | Conventions, review rules, architecture |

The test: if you would say "here is how we do X, step by step, with this template", it is a skill. If you would say "always do X this way", it is an instruction.

## Structure

```
.github/skills/
└── test-changes/
    ├── SKILL.md
    ├── test-template.js
    └── examples/
```

| Scope | Copilot location |
|---|---|
| Project | `.github/skills/` |
| Personal | `~/.copilot/skills/` |

Codex reads `.agents/skills/`; Claude reads `.claude/skills/`. The folder name must match the frontmatter `name`.

## `SKILL.md`

```markdown
---
name: test-changes
description: Run the relevant project tests and report results. Use when validating a code change.
---

# Test changes

1. Identify the tests that cover the changed code.
1. Run them with the commands documented in this repository.
1. Report what passed, what failed, and what could not run.
```

| Field | Required | Rules |
|---|---|---|
| `name` | Yes | Lowercase letters, digits, hyphens; ≤ 64 chars; must equal the directory name |
| `description` | Yes | ≤ 1,024 chars; say **what** it does and **when** to use it |
| `argument-hint` | No | Placeholder shown when invoked as `/name` |
| `user-invocable` | No | `false` hides it from the `/` menu; the model can still load it |
| `disable-model-invocation` | No | `true` makes it manual-only |
| `context` | No | `fork` runs it in a subagent and returns only the result |

Invalid characters in `name` (slashes, colons, dots, namespaces) make the skill **fail silently**. Plugin names are added as prefixes automatically — do not namespace by hand.

## Three-level loading

1. **Discovery** — only `name` and `description` are read, for every installed skill.
2. **Instructions** — `SKILL.md` body enters context when the skill is selected.
3. **Resources** — files are read only when the instructions reference them.

That is why a large library of skills is cheap: unused ones cost a couple of lines. It is also why the `description` is the most important line you will write — it is the only thing the model sees when deciding.

## Invocation

| Configuration | Slash command | Auto-loaded |
|---|---|---|
| Default | Yes | Yes |
| `user-invocable: false` | No | Yes |
| `disable-model-invocation: true` | Yes | No |
| Both | No | No |

Run one as `/test-changes for the auth update`. In a forked context, intermediate reasoning stays out of the main conversation — useful for reviews and investigations that read many files.

## References inside a skill

Use Markdown links or `#file:` with paths relative to `SKILL.md`:

```markdown
Review the [test template](./test-template.js).
```

Use `/` separators so the skill stays portable. Referenced files load only when the agent follows that path.

## Converting a prompt file

A `.prompt.md` only runs in the Local harness, which is deprecated. Conversion creates a skill, maps `name`, `description`, and the argument hint, and adds `disable-model-invocation: true` to preserve manual invocation. The prompt's `agent`, `model`, and `tools` are **not** preserved: if the workflow depends on them, it needs a custom agent.

## Verify

1. Start a new chat and type `/` — the skill must be listed.
2. Run it on a small task and review tool activity.
3. Test automatic selection separately with a request that matches the description.

Discovery proves the file was found; it does not prove the model will choose it, nor that it follows every step. Skills are guidance, like instructions.
