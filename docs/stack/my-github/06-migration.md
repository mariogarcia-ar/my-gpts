# Migration and deprecations

The customization model changed significantly in 2026. Most existing tutorials and repositories describe the previous one. This page lists what is deprecated, what replaces it, and what breaks silently.

## Deprecations at a glance

| Old | New | Impact |
|---|---|---|
| Local harness | Copilot harness (shared with CLI and app) | Local removed by February 2027 |
| `*.prompt.md` prompt files | Agent skills | Prompt files never run in Copilot sessions |
| `.chatmode.md` | `.agent.md` | Rename and move to `.github/agents` |
| `.vscode/mcp.json` | Workspace `.mcp.json`, `~/.copilot/mcp-config.json` | Not read directly by the native runtime |
| Settings-based code-gen instructions | Instruction files | Deprecated |
| `chat.modeFilesLocations` | `chat.agentFilesLocations` (still supported) | Older setting deprecated |
| `infer` in agent frontmatter | `user-invocable` + `disable-model-invocation` | Two separate controls now |

Platform-level retirements (Assistants API, Agent Builder, custom GPTs) are collected in [../stack-2026/02-deprecations.md](../stack-2026/02-deprecations.md); they are outside the editor but they usually explain why a tutorial's code no longer runs.

## Local harness → Copilot

The Local harness is the old in-editor implementation. The Copilot harness is the shared runtime used by VS Code, Copilot CLI, and the Copilot app, and it reads customization files from native folders.

What changes in practice:

- Prompt files stop existing as a concept for new work.
- `handoffs` are Local-only; do not design a workflow around them.
- User customizations move from VS Code profile storage to `~/.copilot/agents` and `~/.copilot/instructions`.
- Extra search locations (`chat.agentFilesLocations`, `chat.instructionsFilesLocations`, `chat.agentSkillsLocations`) are still honored by the editor and forwarded, but other clients do not inherit them.

**Rule:** use native folders. `.github/agents`, `.github/instructions`, `.github/skills`, `.github/hooks`, `~/.copilot/*`, `.mcp.json`.

## Prompt file → skill

Conversion maps:

| Prompt field | Skill |
|---|---|
| `name` | `name` |
| `description` | `description` |
| Argument guidance | `argument-hint` |
| Explicit invocation | `disable-model-invocation: true` |
| `agent`, `model`, `tools` | **Not preserved** |

If the workflow depended on an agent, a model, or a tool set, create or adapt a custom agent instead of converting blindly.

## Migrating safely

1. Commit or back up what you are about to move.
2. Pick a small task that works today; record its expected result and tool activity.
3. Migrate one item.
4. Run the same task in a new session with the destination harness.
5. Compare output **and** tool calls.
6. Only then remove the old copy — never leave two active versions.

Automatic migration removes migrated MCP entries; agent-assisted migration preserves sources by default. Either way, verify before cleanup.

## Signs a file is in the wrong place

| Symptom | Cause |
|---|---|
| Skill missing from `/` | Wrong folder, or invalid `name` characters (fails silently) |
| Agent not in the dropdown | `user-invocable: false`, or the file is in a Local-only location |
| Prompt file does nothing | Session is on the Copilot harness |
| MCP tools absent | Configuration in `.vscode/mcp.json`, or the session was not restarted |
| Instructions ignored | File is in a profile/user location the harness does not read |
