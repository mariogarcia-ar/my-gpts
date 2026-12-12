# GitHub Copilot stack for my-gpts

| Component | File | Activation |
|---|---|---|
| Instructions | `AGENTS.md`, `.github/copilot-instructions.md`, `.github/instructions/` | Automatic |
| Prompts | `.github/prompts/promote.prompt.md` | `/promote` |
| Skills | `.github/skills/` (new-gpt, evaluate-skill, verify-support) | Relevance or `/name` |
| Agents | `.github/agents/` (curator, reviewer) | Selection, handoff, subagent |
| MCP | `.mcp.json` (GitHub, read-only) | Tools |
| Hooks | `.github/hooks/` | `preToolUse` |
| Plugins | `plugin/`, `scripts/build_plugin.py` | `python scripts/build_plugin.py` |
| Spaces and Connectors | `docs/spaces-connectors.md` | Web |
| Extras | `REVIEW.md`, `.github/workflows/evals.md` | Code review, weekly |

## Installation
1. Copy to the repo root, merging with the existing files.
2. Have Python on the PATH (hook and build).
3. Authorize the MCP server the first time you use it. The cloud agent configures MCP in the repo settings.
4. `gh extension install github/gh-aw && gh aw compile evals`.
5. Complete `docs/governance-checklist.md`.

## Compatibility
- Prompt files: VS Code Local harness only, with retirement planned for Feb 2027. The logic lives in skills.
- In the cloud agent only the `bash` variant of the hook runs.
- `dist/` is generated: add it to `.gitignore`.
