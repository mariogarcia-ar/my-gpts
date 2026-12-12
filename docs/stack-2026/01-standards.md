# The four formats

Everything portable in 2026 comes down to four file formats. Each one answers a different question, and none of them is owned by the vendor you happen to use.

## `AGENTS.md` — how the project works

- Plain Markdown, **no frontmatter**, no schema.
- A README for agents: setup commands, test commands, conventions.
- Adopted by Codex, Copilot, Cursor, Zed, Warp, Aider, goose, Amp, Gemini CLI, Jules, Devin, Junie, and others; the project reports 60k+ repositories using it.
- Discovery differs per client: some read only the root file, others read nested files along the path to the working directory.

The governance point that matters: **OpenAI contributed `AGENTS.md` to the Linux Foundation's Agentic AI Foundation**, so it is not a single-vendor convention.

## `SKILL.md` — how to perform a task

A folder, not a file:

```
my-skill/
├── SKILL.md      # required: name, description, instructions
├── scripts/      # optional
├── references/   # optional
└── assets/       # optional
```

Normative rules that break things silently:

| Rule | Detail |
|---|---|
| `name` | Required; matches the directory; lowercase letters, digits, hyphens only; ≤ 64 chars |
| `description` | Required; ≤ 1,024 chars; says what it does **and when to use it** |
| Loading | Progressive: only `name`/`description` are loaded until the skill is selected |
| Invalid names | Slashes, colons, dots, or namespaces → the skill fails to load, often without an error |

Published as an open standard in **December 2025**, hosted at [agentskills.io](https://agentskills.io), with 40+ supporting clients in the showcase. The spec is the source of truth for the format; each client decides where to look for the folders.

## MCP — how to reach a system

An open protocol connecting agents to data sources, tools, and workflows. Two transports that matter: **stdio** (local process) and **HTTP**.

The `2026-07-28` revision is the one to know:

| Change | Consequence |
|---|---|
| Protocol-level sessions removed | No `Mcp-Session-Id` header; Streamable HTTP is stateless |
| List endpoints no longer vary per connection | `tools/list` is cacheable and comparable across clients |
| Cross-call state | Servers mint explicit handles and pass them as ordinary tool arguments |

That single change moved MCP from "a protocol you host carefully" to "a protocol you can put behind a load balancer". Governance moved from Anthropic to the **Linux Foundation's Agentic AI Foundation** (December 2025), with Anthropic, Block, OpenAI, Google, Microsoft, AWS, Cloudflare, and Bloomberg involved.

Practical caution: MCP is a *connection* standard, not a *trust* standard. A server's tool descriptions are prompt input — treat every third-party server as executable code with your credentials.

## Agent Plugins 1.0.0 — how to ship it

Published **August 6, 2026**. The spec is deliberately small.

```
plugin/
├── plugin.json    # manifest, required
├── skills/        # optional; each immediate child with SKILL.md is one skill
└── mcp.json       # optional; {"$schema": ..., "mcpServers": {...}}
```

| Rule | Why it matters |
|---|---|
| Exactly two component types: skills and MCP servers | Anything else is a client extension, outside the format |
| Fixed locations | `plugin.json` cannot override paths or inline components |
| Missing location is not an error | A skills-only plugin is valid, and so is MCP-only |
| Invalid component → skip it, load the rest | One broken skill does not break the bundle |
| No recursive skill search | Nested `skills/a/b/SKILL.md` is not a skill |
| No schema fetch at load time | Clients must recognize `$schema` values they already support |
| `$schema` is required | `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json` |

What it explicitly does **not** define: installation, distribution, permissions, sandboxing, provenance, approval UX. Those stay client-specific — which is why two clients can both "support plugins" and behave very differently.

## How the four fit together

```
AGENTS.md   →  what this project is        (context, always on)
SKILL.md    →  how to do this task         (loaded on demand)
MCP server  →  how to reach that system    (tool call)
plugin.json →  how to ship the last two    (distribution envelope)
```

If you only keep one habit from this document: **write these four files instead of writing prose inside a chat window.**
