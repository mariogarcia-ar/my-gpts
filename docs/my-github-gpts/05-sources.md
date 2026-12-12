# Sources and confidence

## Method

Four Tavily searches on collections, GPT→skill conversion, eval tooling, and Copilot plugin creation, plus a review of the guides already in this repository. Everything normative was then read from the primary documentation of each format — the Agent Skills site, the Agent Plugins spec, and the VS Code customization docs — because blog posts on this topic lag the format by months.

## Primary

| Source | What it establishes |
|---|---|
| [Agent Skills specification](https://agentskills.io/specification) | Directory layout, required frontmatter, optional `metadata`, `compatibility`, `allowed-tools` |
| [Best practices for skill creators](https://agentskills.io/skill-creation/best-practices) | Extract from real work, add only what the agent lacks, coherent scope, keep `SKILL.md` under 500 lines / 5k tokens, gotchas, progressive disclosure |
| [Optimizing skill descriptions](https://agentskills.io/skill-creation/optimizing-descriptions) | Description carries the whole triggering burden; imperative and pushy; ~20 trigger queries split 8–10 / 8–10 |
| [Evaluating skill output quality](https://agentskills.io/skill-creation/evaluating-skills) | `evals/evals.json`, with/without comparison, `iteration-N` workspaces, assertions, grading, iteration loop |
| [Agent Plugins 1.0.0](https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.0.0.md) | `plugin.json` + `skills/` + `mcp.json`, two component types, fixed locations, missing location is not an error |
| [VS Code: agent plugins](https://code.visualstudio.com/docs/agent-customization/agent-plugins) | Install from source, `chat.pluginLocations`, `chat.plugins.marketplaces` |
| [VS Code: agent skills](https://code.visualstudio.com/docs/agent-customization/agent-skills) | Skill locations, slash invocation, silent failure on invalid `name` |
| [VS Code: prompt files](https://code.visualstudio.com/docs/agent-customization/prompt-files) | Why `.prompt.md` is not the place for this |

## Secondary

| Claim | Source | Confidence |
|---|---|---|
| Claude-style marketplace uses `.claude-plugin/marketplace.json` | Practitioner guide (fbakkensen) with a full working example | High for Claude, medium for generality |
| Marketplace = Git repo with a registry file, not a hosted service | Same | High |
| Skills can be mirrored between repos with GitHub Actions | Collection write-ups | Medium |

## What is not asserted

- **No character or token limit is claimed for `SKILL.md` beyond the format's own advice.** "Under 500 lines / 5,000 tokens" is guidance from the format authors, not enforcement.
- **No claim that a client reads `gpts/<state>/<name>` directly.** It does not; that is why [01-layout](./01-layout.md) gives explicit bridging options.
- **Eval tooling is described generically.** `skill-creator` and similar helpers exist and change often; the JSON shape is the stable part.
- **Marketplace support in VS Code is experimental** and may change or disappear. The plugin folder format is the durable artifact.

## One caution

The 2026 ecosystem has a large volume of "collection" and "awesome list" content of uneven quality. Skills from unknown publishers are executables with instructions attached: they can run scripts and steer the agent. Review before installing, and prefer reading the `SKILL.md` over trusting a description.
