# The 2026 graveyard

Everything here was current at some point in the last three years and is now dead or dying. Most tutorials still teach it.

## Killed or sunset

| Product | Date | Replaced by |
|---|---|---|
| ChatGPT plugins (v1) | Apr 9, 2024 | GPTs, then apps, then the plugin directory again |
| OpenAI Assistants API | **Aug 26, 2026** | Responses API + Conversations API |
| OpenAI Agent Builder | **Nov 30, 2026** | Agents SDK code, or Workspace Agents |
| OpenAI Evals (self-serve) | **Nov 30, 2026** | Third-party evals, Promptfoo, SDK loops |
| Custom GPTs (all plans) | **Dec 11, 2026** | Plugins (skills + apps) |
| GPT Store | same date | Plugin directory |
| VS Code Local harness | removal **Feb 2027** | Copilot harness |
| VS Code prompt files | legacy now | Agent skills |
| `.chatmode.md` | renamed | `.agent.md` |
| `.vscode/mcp.json` | deprecated | workspace `.mcp.json`, `~/.copilot/mcp-config.json` |

## What this means in practice

**The no-code layer is not a foundation.** Agent Builder, GPTs, and the original plugin system all promised the same thing — build an agent without code — and all three were retired within roughly two years. The code-and-files layer survived all of them unchanged.

**Migration is lossy, consistently.** From GPTs to plugins: instructions and files move, **actions and the chosen model do not**. From prompt files to skills: workflow moves, **agent, model, and tool selection do not**. Plan for a rebuild, not a port.

**Deprecations arrive with about a year of notice.** Assistants: announced Aug 2025, off Aug 2026. GPTs: announced Sep 2026, off Dec 2026 (faster). Enough time to migrate, not enough to ignore.

## The pattern

| Died | Survived |
|---|---|
| Visual canvases | Markdown files |
| Vendor-hosted agents | Local folders in your repo |
| One vendor's API shape | MCP, `AGENTS.md`, `SKILL.md` |
| Session-bound state | Stateless protocols + explicit handles |

The rule this suggests: **prefer the artifact that lives in your repository and is readable by a text editor.** It is the only thing that has never been retired.

## How to check your own stack

1. Does any part of your agent depend on a hosted builder UI? That part has a death date.
2. Is your knowledge in files under version control? If not, it is at risk.
3. Are you on a session-based tool protocol? MCP became stateless in 2026; the same pressure will hit other protocols.
4. Is your eval suite a product feature or a script you own? Product features get retired.
