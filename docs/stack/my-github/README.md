# GitHub Copilot customization for a VS Code project

> Looking for the short version? Start with [../my-github-min/](../my-github-min/README.md). This page is the full reference.

Copilot customization is not one file: it is a set of layers, each with a different trigger, scope, and reliability. The skill is picking the smallest layer that fixes a recurring problem.

> Verified on 2026-12-12 against the VS Code and GitHub documentation. The biggest recent change: **the Local harness is deprecated (removal planned for February 2027)** and **prompt files only work there**. New reusable workflows are written as agent skills.

## Which artifact do I need?

| Need | Artifact | Trigger | Location |
|---|---|---|---|
| Project conventions, always on | Custom instructions | Automatic | `AGENTS.md` or `.github/copilot-instructions.md` |
| Rules that only apply to some files | File-scoped instructions | Glob match | `.github/instructions/*.instructions.md` |
| A multi-step workflow, with scripts or templates | Agent skill | Automatic or `/name` | `.github/skills/<name>/SKILL.md` |
| A role with its own tools and model | Custom agent | Selected, or delegated to | `.github/agents/<name>.agent.md` |
| A step that must run every time | Hook | Lifecycle event | `.github/hooks/*.json` |
| Access to an external system | MCP server | Model calls the tool | workspace `.mcp.json` |
| A bundle to share with others | Agent plugin | Installed | `plugin.json` + `skills/` + `mcp.json` |

## What travels and what does not

A plugin follows the vendor-neutral **Agent Plugins 1.0** spec (`$schema: https://agent-plugins.org/schemas/1.0.0/plugin.schema.json`). Only two component types are portable; the rest are client extensions under a reverse-domain namespace:

| Component | Status in a plugin |
|---|---|
| Skills | Portable — `skills/<name>/SKILL.md` |
| MCP servers | Portable — `mcp.json` at the plugin root |
| Agents, hooks, automations | **Client-specific** — `com.github.copilot/agents/`, `com.github.copilot/hooks/` |

So a plugin can ship your reviewer agent, but only Copilot reads it from there. Skills and MCP servers are what any compatible client loads. See [../stack-2026/01-standards.md](../stack-2026/01-standards.md#agent-plugins-100--how-to-ship-it).

## Six rules

1. **Start with one convention the agent keeps missing.** Not with a folder structure.
2. **Instructions guide; they do not enforce.** Anything that must happen every time is a hook.
3. **One concept per artifact.** Shared conventions in instructions, workflow steps in skills, role rules in agents. Duplicated rules drift and contradict.
4. **Everything is additive.** There is no universal precedence order; conflicting sources produce inconsistent output, not a deterministic winner.
5. **Verify in a new chat**, with the same harness, and check the References section or the tool activity — not just whether the answer looked right.
6. **Prompt files are legacy.** They run only in the Local harness; convert them to skills.

## Recommended layout

```
project/
├── AGENTS.md                          # project-wide conventions (portable)
├── .github/
│   ├── instructions/
│   │   ├── python-tests.instructions.md
│   │   └── react.instructions.md
│   ├── agents/
│   │   └── reviewer.agent.md
│   ├── skills/
│   │   └── test-changes/
│   │       └── SKILL.md
│   └── hooks/
│       └── format.json
└── .mcp.json                          # shared MCP servers
```

Pick one instructions filename: `AGENTS.md` if other agents also work in the repository, `.github/copilot-instructions.md` if it is Copilot-only. Maintaining both is how they start disagreeing.

## Harnesses, not models

The selected **harness** — not the language model — decides which files are read, which frontmatter fields are valid, and how tools are named.

| Harness | Instruction files | Notes |
|---|---|---|
| Copilot | `.github/copilot-instructions.md`, `AGENTS.md` | Native; shared with Copilot CLI and the Copilot app |
| Local (deprecated) | Same, plus `CLAUDE.md` and profile storage | Removed by February 2027 |
| Claude | `CLAUDE.md`, `.claude/rules` | Own format |
| Codex | `AGENTS.md` along the working path | Own discovery rules |

Choosing a Claude model inside a Copilot session does not switch to the Claude harness.

## Documents

1. [Instructions](./01-instructions.md) — repo-wide, file-scoped, nested, and user-level.
2. [Skills](./02-skills.md) — `SKILL.md`, progressive loading, slash commands.
3. [Custom agents](./03-agents.md) — roles, tools, models, subagents.
4. [Hooks](./04-hooks.md) — deterministic steps in the agent lifecycle.
5. [MCP servers](./05-mcp.md) — external tools and portable configuration.
6. [Migration](./06-migration.md) — leaving the Local harness, converting prompt files.
7. [Project setup](./07-project-setup.md) — a build order and a verification loop.
8. [Sources](./08-sources.md) — where each fact comes from.
