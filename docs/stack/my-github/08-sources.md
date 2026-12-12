# Sources and method

## Method

Ten Tavily searches (`advanced`, 8 results each) on 2026-12-12 covering instructions, agents, skills, prompt files, MCP, `AGENTS.md`, precedence, hooks, and community collections. Every claim was then verified against the official documentation, which wins over blogs. Community sources were used only to discover topics.

The VS Code documentation tree changed in 2026: the canonical pages now live under `code.visualstudio.com/docs/agent-customization/*` and `docs/agents/*`, and most search results still point to older paths and to the pre-2026 model.

## Official sources

| Document | What was taken |
|---|---|
| [Understand agent customization](https://code.visualstudio.com/docs/agents/concepts/customization) | Building blocks, model-driven vs deterministic, scope, additive combination |
| [Customize agents for your workflow](https://code.visualstudio.com/docs/agent-customization/overview) | Decision table, Agent Customizations editor, harness reuse |
| [Use custom instructions](https://code.visualstudio.com/docs/agent-customization/custom-instructions) | Project and scoped instructions, writing guidance, verification, troubleshooting |
| [Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference) | Formats, locations, `applyTo`, glob behavior, nested `AGENTS.md`, settings |
| [Agent skills](https://code.visualstudio.com/docs/agent-customization/agent-skills) | Skill vs instructions, creation, slash commands, loading levels |
| [Agent skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) | `SKILL.md` fields, name rules, locations, forked context |
| [Custom agents](https://code.visualstudio.com/docs/agent-customization/custom-agents) | Role design, tools, verification, handoffs scope |
| [Custom agent file reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference) | Frontmatter table, tool aliases, model policy, harness compatibility |
| [Agent hooks](https://code.visualstudio.com/docs/agent-customization/hooks) | Hook config, events, sources, security |
| [MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers) | Adding servers, trust, tool use |
| [MCP configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) | Native vs deprecated locations, portable format |
| [Prompt files](https://code.visualstudio.com/docs/agent-customization/prompt-files) | Legacy status, Local-only execution |
| [Migrate customizations](https://code.visualstudio.com/docs/agent-customization/migrate-customizations) | What maps to what, prompt→skill conversion, verification |
| [Copilot customization cheat sheet](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) | Feature/location table, IDE support matrix |
| [Add repository instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions) | `applyTo` syntax, `excludeAgent` |
| [Agent plugin authoring reference](https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference) | `plugin.json` manifest, `skills/` + `mcp.json` discovery, `com.github.copilot` namespace, plugin format auto-detection |
| [Agent Plugins 1.0.0 spec](https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.0.0.md) | Two portable component types, fixed locations, `$schema` requirement, non-goals |
| [MCP specification `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/changelog) | Stateless revision: no protocol sessions, no `Mcp-Session-Id` |
| [agentskills.io](https://agentskills.io) | Format authority, client showcase |

## Secondary sources

- [Awesome Copilot](https://github.com/github/awesome-copilot) — community instruction, agent, and skill collections.
- [VS Code Learn: customizations](https://code.visualstudio.com/learn/customizations/2-instructions) — tutorial framing.
- Agent/skill comparison blogs (hiddedesmet.com, rune.codes, smartscope.blog) — corroboration of the `.agent.md` model; their handoff claims predate the Local-only restriction.

## Caveats

- **Product in transition.** The Local harness is scheduled for removal in February 2027, and preview features (customization marketplace, GitHub Feed, MCP-provided skills) may change or disappear. Follow the in-product notice.
- **Harness-dependent behavior.** The same file can be accepted in one harness and rejected in another. Field support and tool names differ: `handoffs` and `argument-hint` are Local-only, `skills` and `mcp-servers` are Copilot-only.
- **GitHub-side differences.** Copilot cloud agent and Copilot code review read the same instruction files but ignore VS Code-specific fields such as `handoffs`.
- **Instruction length limits.** VS Code documentation sets no character limit for instruction files; the practical limit is context cost, not a hard cap.
- **Older tutorials.** Most "custom agents" and "prompt files" articles still describe the pre-2026 model, with `.vscode/mcp.json`, `handoffs` as a general feature, and prompt files as the way to save reusable workflows. All three are outdated.
