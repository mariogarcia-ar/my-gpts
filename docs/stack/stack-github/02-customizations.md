# Customizations on GitHub

Six mechanisms, in the order you should adopt them.

## 1. Instructions

| Type | Location | Read by |
|---|---|---|
| Repository-wide | `.github/copilot-instructions.md` | Cloud agent, code review, chat, IDEs |
| Path-specific | `.github/instructions/**/*.instructions.md` | Cloud agent, code review, IDEs (not VS Code code review) |
| Agent instructions | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` | Cloud agent, code review, VS Code chat |
| Review-only | `REVIEW.md` | Code review on GitHub.com only |
| Organization | Organization settings | Cloud agent, code review, chat on GitHub.com |
| Personal | Account settings | Chat only |

Start with `.github/copilot-instructions.md` **or** `AGENTS.md` — the one that is read by every surface you actually use. Maintaining both is how they start disagreeing.

## 2. Skills

A folder with `SKILL.md`, loaded on demand.

| Scope | Location |
|---|---|
| Project | `.github/skills/`, `.claude/skills/`, or `.agents/skills/` |
| Personal | `~/.copilot/skills/` or `~/.agents/skills/` |
| Cloud sessions | `.copilot/skills` in your dotfiles repo |

`gh skill` discovers and installs skills from GitHub repositories. That is the closest thing to a package manager for this layer, and it is how a curated collection gets consumed without cloning.

Personal skills do **not** reach Actions-based sessions; only cloud sandboxes get dotfiles personalization.

## 3. Custom agents

A Markdown profile with YAML frontmatter: role, instructions, allowed tools.

| Level | Location | Availability |
|---|---|---|
| Repository | `.github/agents/*.agent.md` | That repo |
| Organization | `/agents` in the org's `.github` or `.github-private` repo | All members, even without repo access |
| Enterprise | Designated `.github-private` repository | Enterprise |
| Personal | CLI only | You |

Organization agents are the sleeper feature: put a `reviewer` in `.github-private/agents/` and every repository in the org gets it without a single PR to each repo. Enterprise owners can restrict them with rulesets.

**Status:** public preview. Treat the format as stable, the behavior as negotiable.

## 4. Plugins

A package that delivers skills, agents, hooks, MCP servers, and surface-specific extensions together.

| Surface | How you install |
|---|---|
| VS Code | Customize panel in chat, or the Agents window |
| Copilot CLI | A registered marketplace |
| Copilot app | Customize |
| Copilot in the cloud | Repository settings |

A plugin can contain components that only work on one surface. Check the surface before assuming a bundle is portable — this is the same portability split described in [../my-github-gpts/04-ship.md](../my-github-gpts/04-ship.md).

## 5. MCP servers

| Option | Notes |
|---|---|
| Remote GitHub MCP server | Hosted by GitHub; recommended default |
| Local GitHub MCP server | On your machine; for custom setups or stricter security |
| Personal MCP servers | Your own tools and context, per session |
| Organization policy | "MCP servers in Copilot" must be enabled for Business/Enterprise |

The GitHub MCP server exposes toolsets — `context`, `repos`, `issues`, `pull_requests`, `search`, and more. Tools inherit the access requirements of the equivalent GitHub feature: a tool that touches the cloud agent needs a paid Copilot license.

Start with the recommended toolsets, not all of them. Every tool description is context the model must read.

## 6. Hooks

Commands the harness runs at fixed points in the agent lifecycle — validation, logging, formatting. Deterministic where instructions are advisory. On GitHub they are configured per surface, so a hook that works locally may not exist in a cloud session.

## Order of adoption

1. Instructions (one file, verifiable rules).
2. Skills for repeated procedures.
3. Organization agents for roles that must not vary per repo.
4. MCP when a real external system is needed.
5. Plugins when someone else must install it.
6. Hooks when a step must never be skipped.
