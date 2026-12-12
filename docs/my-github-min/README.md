# Minimal Copilot setup

Three files. Everything else is optional and only when something actually breaks.

> Verified 2026-12-12. The deep version, with hooks, MCP, and migration, is in [../my-github/](../my-github/README.md).

## 1. One instruction file

Create **`AGENTS.md`** at the repository root. Plain Markdown, no frontmatter, 5–15 rules.

Copilot reads `AGENTS.md` too, so you get one file that also works in Codex, Cursor, Zed, and a dozen other agents. Use `.github/copilot-instructions.md` only if you want the Copilot-native filename — not both, they drift.

Rules that work:

- Name the real command: `npm test -- <file>`, not "run the tests".
- Name the real folder: handlers go in `src/api/routes`.
- Describe a decision, not a virtue: "keep DB access in `src/repositories`", not "write clean code".
- Skip anything the formatter or linter already enforces.

That is the whole file. If it grows past ~100 lines, the extra content belongs in a skill.

## 2. One skill per repeated workflow

Create `.github/skills/<name>/SKILL.md` for a task you keep explaining: scaffolding a component, running the release, writing tests with your conventions.

```
.github/skills/test-changes/
└── SKILL.md
```

The `name` must match the folder and use only lowercase letters, digits, and hyphens. The `description` is the line that decides whether Copilot ever opens the file: say what it does **and when to use it**.

## 3. One agent, only if you need a role

Create `.github/agents/<name>.agent.md` when you want a fixed role with **fewer tools** — a read-only reviewer, for example.

If the only difference is wording, you do not need an agent: put it in the skill or the instructions.

## Build order

| Step | Do this | Stop when |
|---|---|---|
| 1 | Instruction file with the rules you keep repeating | The agent stops making that mistake |
| 2 | Skill for the workflow you explain most often | `/skill-name` produces the expected steps |
| 3 | Agent for a role that must not edit files | It reviews without touching the code |
| 4 | Everything else | Only if a real problem appears |

## Verify (30 seconds)

1. Start a **new chat** — old context hides the change.
2. Ask for a task that depends on the new file, without repeating its content.
3. Check what it actually did, not what it said it did.

## Do not

| Don't | Why |
|---|---|
| Use prompt files (`.prompt.md`) | Legacy: only the deprecated Local harness runs them |
| Put `.vscode/mcp.json` in a new project | Deprecated; use `.mcp.json` |
| Repeat the same rules in instructions and agent | They drift and contradict |
| Paste a style guide into instructions | Costs context on every single request |
| Rely on `handoffs` | Local harness only |
| Expect an agent or hook to travel in a plugin | Only skills and MCP servers are portable; agents live under a client-specific folder |

## If you ever share this

Package the skill, not the setup. A plugin is `plugin.json` + `skills/` + `mcp.json`; that format loads in any compatible client. Agents and hooks need a client-specific namespace, so they stay local.

## Templates

Copy-paste versions: [templates.md](./templates.md).
