# The GitHub agent stack

GitHub stopped being just where the code lives. It is now a place where agents run, get reviewed, and get governed. This is the map, and what of it applies to a repository that collects skills.

> Verified 2026-12-12 against GitHub's own docs. The docs are mid-transition between "Copilot cloud agent" and "Copilot in the cloud"; both names refer to agents running on GitHub infrastructure, and this guide uses "cloud" for both.

## The five layers

| Layer | Question it answers | Where it lives |
|---|---|---|
| 1. Surface | Where does the agent run? | GitHub.com, Agents tab, issue, PR, CLI, IDE |
| 2. Environment | What machine executes it? | Cloud sandbox, GitHub Actions, remote |
| 3. Knowledge | What does it know about the repo? | `copilot-instructions.md`, `AGENTS.md`, skills, agents |
| 4. Work | What does it do? | Agentic edits, code review, agentic workflows, automations |
| 5. Governance | What is it allowed to do? | Policies, firewall, sandbox, approvals, content exclusion |

Most teams argue about layers 3 and 4 while layer 5 decides whether any of it is usable.

## The decision table

| You want | Use | Not |
|---|---|---|
| An agent to implement an assigned issue | Cloud agent, assign the issue | A long prompt in chat |
| Automatic review on every PR | Code review, optionally auto | Reviewer discipline |
| A repo task on a schedule or event | Agentic workflow or automation | A cron job that shells out to an LLM |
| A repeatable procedure | Skill | Instructions |
| A role with fewer tools | Custom agent | Prompt scolding in instructions |
| Org-wide conventions | Organization instructions or org agents | Copy-pasting files per repo |
| One install for a team | Plugin | Manual file copying |

## What is actually supported where

The single most expensive mistake is writing guidance that only one surface reads. Abbreviated from GitHub's support matrix:

| File / artifact | Cloud agent | Code review | VS Code chat | VS Code code review |
|---|---|---|---|---|
| `.github/copilot-instructions.md` | Yes | Yes | Yes | Yes |
| `.github/instructions/**/*.instructions.md` | Yes | Yes | Yes | No |
| `AGENTS.md` (also `CLAUDE.md`, `GEMINI.md`) | Yes | Yes | Yes | No |
| `REVIEW.md` | No | Yes | No | No |
| Organization instructions | Yes | Yes | No | No |
| `.github/skills/<name>/SKILL.md` | Yes | Yes | Yes | Unspecified |

Two consequences:

1. **`AGENTS.md` now works on GitHub.com for both the cloud agent and code review.** Advice saying otherwise is out of date — that changed during 2026.
2. **VS Code's code review reads less than GitHub's.** If you rely on path-specific rules or `AGENTS.md` for review, the same PR will be reviewed differently depending on where the review ran.

## How this maps to the collection

The collection in this repo is a set of skills. GitHub gives them three homes:

| Need | GitHub mechanism |
|---|---|
| Use a skill in one repo | `.github/skills/<name>/SKILL.md`, versioned with the code |
| Share one skill across many repos | `gh skill` install, or a plugin from a marketplace |
| Enforce a role everywhere | Organization custom agents in `.github-private/agents/` |
| Keep the collection healthy | Agentic workflow that runs the evals on a schedule |

The last one is the interesting one: the same evals you use locally can run as a GitHub Actions job, so `stable` stops being a claim and becomes a check.

## Documents

1. [Surfaces and environments](./01-surfaces.md) — cloud sandbox vs Actions vs remote, and what each can do.
2. [Customizations](./02-customizations.md) — instructions, skills, agents, plugins, MCP, and where each is stored.
3. [Review and automation](./03-review-automation.md) — code review, agentic workflows, automations.
4. [Governance](./04-governance.md) — firewall, sandboxing, approvals, policies, and the limits you cannot configure away.
5. [Sources](./05-sources.md) — what is primary, what is in preview, what I did not assert.
