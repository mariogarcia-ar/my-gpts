# Custom agents

A custom agent bundles a role, its instructions, its allowed tools, and optionally a model. It replaces the old *custom chat modes* (`.chatmode.md` files are now `.agent.md`).

## When to use one

- A recurring role needs its own instructions **and** a narrower tool set: reviewer, planner, auditor.
- You want an isolated context for delegation (subagent).
- You need to pin or restrict models for a task.

Do not use one to store project conventions: that is instructions. Do not use one for a stateless template: that is a skill.

## File

```markdown
---
name: Reviewer
description: Review code for incorrect behavior and missing tests without editing files
tools: ['read', 'search']
---
Review the code supplied in the request. Read related code and tests when needed.

Focus on:
* Incorrect behavior and unhandled errors.
* Missing tests for important behavior and error cases.

Report only actionable findings, with file and line, the problem, its impact,
and a suggested fix. If you find nothing, say so and note what you could not verify.

Do not edit files or run terminal commands.
```

Save as `.github/agents/reviewer.agent.md`.

## Locations

| Scope | Location | Format |
|---|---|---|
| Workspace | `.github/agents/` | `.agent.md` or `.md` |
| Workspace (Claude) | `.claude/agents/` | Claude agent format |
| User (Copilot) | `~/.copilot/agents/` | `.agent.md` or `.md` |
| Organization | GitHub org configuration | Detected automatically |

## Frontmatter

| Field | Purpose |
|---|---|
| `name` | Display name; defaults to the file name |
| `description` | What it does and when to use it — **required** by the Copilot schema |
| `tools` | Allowed tools; omit to inherit the enabled ones |
| `model` | Preferred model, or an ordered fallback list |
| `model-policy` | `preferred` (default, user may switch) or `required` (blocked if unavailable) |
| `reasoning-effort` | Initial thinking level, if the model supports it |
| `agents` | Custom agents usable as subagents (`*`, `[]`, or a list) |
| `user-invocable` | `false` hides it from the picker but keeps it as a subagent |
| `disable-model-invocation` | `true` prevents other agents from delegating to it |
| `handoffs` | Next-step buttons — **Local harness only** |
| `hooks` | Agent-scoped hooks |
| `target` | `vscode` or `github-copilot`: schema used to interpret the file |

Fields the Copilot schema rejects: `handoffs`, `agents`, `argument-hint`, `advancedOptions`. Fields Local rejects: `skills`, `mcp-servers`. A shared file location is not a shared behavior.

## Tools

In the Copilot harness, `tools` accepts the aliases `execute`, `read`, `edit`, `search`, `agent`, `web`, `todo`, and `*`.

- Client tools use qualified names: `browser/<tool>`, `notebook/<tool>`, `vscode/<tool>`, `<extensionId>/<tool>`.
- An MCP server namespace is `<server>/*`.
- Local's `agent/runSubagent` is not portable; Copilot delegates through its `task` tool.

A role is defined by its tool limits as much as by its prompt. A reviewer that can edit files will eventually edit files: "do not edit" in the body is a suggestion, a missing `edit` tool is a boundary.

## Subagents

An agent can delegate to another agent instead of switching the whole conversation.

- In Local, list candidates in `agents` and include the `agent` tool set.
- In Copilot, delegation happens through the native `task` tool.
- A helper that exists only for delegation: `user-invocable: false`.

Delegation keeps the parent context clean: only the subagent's result returns.

## Handoffs vs subagents

| | Handoff | Subagent |
|---|---|---|
| Effect | Switches the active agent, keeps the conversation | Delegates a task, returns a result |
| Trigger | Button after a response | Model decision or explicit request |
| Support | Local only | Local and Copilot |

A typical chain is planner → implementer → reviewer. In Copilot, express it by invoking each agent in turn rather than relying on `handoffs`.

## Verify

1. The agent appears in the Customizations editor without file errors.
2. It appears in the agent dropdown (or not, if `user-invocable: false`).
3. A representative task produces the expected output **and** the expected tool activity: a reviewer should read and search, and should not claim to have run tests.
4. If it behaves like the default agent, the body is probably too vague; narrow the role instead of adding tools.

Refine one rule at a time, and repeat the same task in a new chat to compare.
