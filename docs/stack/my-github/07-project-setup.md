# Project setup

A build order that avoids the two usual failures: writing 400 lines of instructions nobody verified, and adding tools before the instructions work.

## Start from a failure

Pick one task where the agent reliably does the wrong thing. Write down the expected result and the actual one. That gap is the spec for your first customization. If nothing fails, do not add a customization.

## Order of work

| Step | Build | Why this order |
|---|---|---|
| 1 | `AGENTS.md` or `.github/copilot-instructions.md` with 5–10 rules | Highest impact, lowest complexity |
| 2 | `.github/instructions/*.instructions.md` for the folders that differ | Removes noise from the global file |
| 3 | `.github/skills/` for one repeated multi-step workflow | Encapsulates procedure and templates |
| 4 | `.github/agents/` for a role that needs fewer tools or a model | Boundaries, not just prompt text |
| 5 | `.mcp.json` only if a real external system is needed | Adds context and trust cost |
| 6 | `.github/hooks/` for steps that must never be skipped | Deterministic guarantees |

Two things worth postponing until they break: MCP servers and subagents.

## Rule budget

| File | Target |
|---|---|
| Project instructions | ≤ 100 lines |
| One scoped instructions file | ≤ 40 lines |
| `SKILL.md` body | ≤ 150 lines, with resources in separate files |
| Agent body | one role, one output format |

If a file grows past this, the content is usually in the wrong artifact: procedures should be a skill, folders should have scoped instructions, roles should be agents.

## Verification loop

```
write one rule → new chat → same task → compare output + tool activity
```

Checklist per customization:

- [ ] It appears in **Chat: Open Customizations**.
- [ ] It appears for the harness you actually use (Local vs Copilot).
- [ ] A representative task changes in the expected direction.
- [ ] The tool activity matches the role (a reviewer does not edit).
- [ ] No rule duplicates another artifact.
- [ ] Commands and paths in the file are still true.

## Anti-patterns

| Anti-pattern | Why it fails | Fix |
|---|---|---|
| Dumping the whole style guide | Consumes context; the model picks arbitrarily | Rules tied to observed failures |
| Same rules in instructions and agent | Drift and contradictions | One source, referenced |
| Agent with every tool | Role becomes advisory | Restrict `tools` |
| Skill with no `description` | Never auto-selected | Say what it does and when |
| Personal preferences in the repo | Imposed on the team | Move to `~/.copilot` |
| Coding a workflow into instructions | Context cost on every request | Move to a skill |
| Relying on `handoffs` | Local-only | Sequence agents explicitly |
| Storing config in `.vscode/mcp.json` | Deprecated format | `.mcp.json` |

## What to version

Everything under `.github/` and `.mcp.json`: they are project assets and belong in source control with review.

Not versioned: personal instructions, personal skills, `CLAUDE.local.md`, secrets. MCP credentials should be environment references, never literals in `.mcp.json`.

## Minimum viable setup for a new repository

```
.github/copilot-instructions.md   # 8 rules, real commands
.github/skills/test-changes/      # one workflow with a template
.mcp.json                         # only if an external system is required
```

That is enough for most projects. Everything else is justified by a specific, repeated failure.
