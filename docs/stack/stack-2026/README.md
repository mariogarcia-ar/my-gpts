# The 2026 agent stack

The stack did not get more layers in 2026. It got **standardized**: the middle of it is now three open formats that any client can read, which means your knowledge survives a change of vendor.

> Checked 2026-12-12. Primary specs verified directly. Model names and prices are deliberately excluded — see [04-sources.md](./04-sources.md#what-i-refused-to-assert).

## The map

| Layer | What it is | Standard in 2026 | Lock-in |
|---|---|---|---|
| 0. Model | The inference engine | No standard; swap freely | Low |
| 1. Harness | The loop that reads files, calls tools, edits code | No standard; **this is the lock-in** | **High** |
| 2. Instructions | Standing project rules | `AGENTS.md` — 60k+ OSS projects | Low |
| 3. Skills | Reusable procedures | `SKILL.md` — agentskills.io | Low |
| 4. Tools | External systems | MCP — spec `2026-07-28` | Low |
| 5. Packaging | Distribution | Agent Plugins 1.0.0 (Aug 2026) | Low |
| 6. Ops | Evals, traces, sandboxes | OTel `gen_ai.*` conventions | Medium |

## The one insight worth keeping

**Your model choice is reversible. Your harness choice is not.**

The harness — Claude Code, Codex CLI, GitHub Copilot, Cursor, Gemini CLI — decides how the agent reads files, spends context, sandboxes execution, and recovers from failure. One widely cited whitepaper claims the same model costs up to **5× more per attempt** and uses **70× more tokens per solved task** depending on the harness wrapping it (vendor whitepaper, unverified independently — see [04-sources](./04-sources.md)).

Practical consequence: **put everything you build in layers 2–4**, which are portable, and treat the harness as replaceable infrastructure.

## The three portable formats

| Format | Answers | Shape |
|---|---|---|
| `AGENTS.md` | How does this project work? | Markdown, no frontmatter |
| `SKILL.md` | How do I perform this task? | Folder: `SKILL.md` + `scripts/`, `references/`, `assets/` |
| MCP server | How do I reach that system? | JSON config pointing at a stdio or HTTP endpoint |

Agent Plugins 1.0.0 is exactly the envelope over the last two:

```
reports-plugin/
├── plugin.json      # manifest
├── skills/          # each subdir with SKILL.md is a skill
└── mcp.json         # MCP servers
```

Two component types only. Clients **must ignore** types they do not support, and must not error when a location is missing. That is why one plugin folder loads in ChatGPT, Codex, Copilot, Cursor, and VS Code.

## What changed in 2026 (the short version)

| Change | Effect |
|---|---|
| MCP made **stateless** (spec `2026-07-28`) | No session header; scale-out is trivial; state moves into explicit handles |
| Agent Skills became an open standard (Dec 2025) | Skills written once run in 40+ clients |
| Agent Plugins 1.0.0 (Aug 2026) | One distribution format for skills + MCP |
| MCP governance → Linux Foundation AAIF | Vendor-neutral; no longer an Anthropic project |
| OpenAI Assistants API sunset (Aug 26, 2026) | Responses API is the only path |
| OpenAI Agent Builder + Evals sunset (Nov 30, 2026) | No-code canvas is gone; export to code |
| Custom GPTs retired (Dec 11, 2026) | Their content survives only as instructions + files |
| VS Code Local harness → removal Feb 2027 | Prompt files are legacy |

The pattern: **no-code surfaces keep dying; file-based portable formats keep winning.**

## What to do with this

1. Keep project rules in `AGENTS.md`, even if you use Copilot, Codex, and Claude on the same repo.
2. Put every repeated workflow in `SKILL.md`, not in a prompt file or a chat history.
3. Reach external systems through MCP, not bespoke integration code inside the agent.
4. Package only when someone else needs it: `plugin.json` + `skills/` + `mcp.json`.
5. Assume the harness will change. Never let institutional knowledge live only in one client's config.

## Documents

1. [Standards](./01-standards.md) — what each format actually specifies, with the rules that matter.
2. [Deprecations](./02-deprecations.md) — the 2026 graveyard, with dates.
3. [Choices](./03-choices.md) — harness, framework, models, retrieval, evals, sandboxes.
4. [Sources](./04-sources.md) — primary vs secondary, and what is not verified.
