# Sources and confidence

## Method

Six Tavily searches on the GitHub agent platform (cloud agent, code review, organization agents, GitHub MCP server, Agent HQ, security), then verification against GitHub's own documentation. That step mattered: the search results were wrong on one central point.

**What Tavily got wrong.** Multiple results, including a synthesized answer, claimed that Copilot code review does not support `AGENTS.md` and needs `*.instructions.md` instead. GitHub's own [support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) lists `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, and `REVIEW.md` as supported for code review on GitHub.com. Anything published before that change reads as authoritative and is wrong.

## Primary

| Source | What it establishes |
|---|---|
| [Custom instructions support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) | Exactly which instruction files each surface reads |
| [GitHub Copilot on GitHub.com and GitHub Mobile](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent) | Surfaces, environments, session continuity, Agent Merge, automations |
| [Agent skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | Project and personal skill locations, `gh skill`, dotfiles for cloud sessions |
| [Custom agents](https://docs.github.com/en/copilot/concepts/customizations/custom-agents) | Profile format, levels, built-in CLI subagents |
| [Preparing to use custom agents in your organization](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-organization/prepare-for-custom-agents) | Org agents live in `/agents` of `.github` or `.github-private` |
| [Plugins for GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/plugins) | Components, which surfaces install plugins, portability caveat |
| [Comparing Copilot customization features](https://docs.github.com/en/copilot/concepts/customizations/comparing-customizations) | The "what problem does each solve" framing |
| [Copilot code review](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review) and [using it](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/request-a-code-review/use-code-review) | Severity levels, comment-vs-approve default, Fix with Copilot, no-license rollout |
| [GitHub Agentic Workflows](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/about-github-agentic-workflows) | Markdown + frontmatter, compiled lock file, firewalled containers, safe outputs |
| [About cloud sandboxes](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes) | Sandbox vs local sandboxing, cross-repo sessions |
| [Setting up the GitHub MCP Server](https://docs.github.com/en/copilot/how-tos/provide-context/use-mcp-in-your-ide/set-up-the-github-mcp-server) | Remote vs local, toolsets, license inheritance |
| [Third-party coding agents](https://docs.github.com/en/copilot/concepts/agent-capabilities/about-agents/about-third-party-coding-agents) | Public preview, launch points, shared protections |

## Secondary

| Claim | Source | Confidence |
|---|---|---|
| "Agent HQ" as the product name for multi-vendor agents on GitHub | Several blog posts | Medium — GitHub's docs describe the capability as *third-party coding agents* and do not use that name prominently |
| Specific tool counts for the GitHub MCP server (46 default, 116 total) | Practitioner write-ups of a public tools report | Medium — changes frequently |
| Agent Merge behavior details | Blog coverage plus the primary page's "Watch and fix" mention | Medium |

## What is not asserted

- **No claim that GitHub's docs are internally consistent.** They are not: the surface is documented both as "Copilot cloud agent" and "Copilot in the cloud", and pages differ on which is current. Where they conflict, the support matrix wins for file formats and the concept pages win for behavior.
- **No pricing numbers.** Allowances and credit rates change; check the billing pages.
- **No claim that org-level custom agents are stable.** They are in public preview and enterprise rulesets can restrict them.
- **No claim about VS Code's code review reading `AGENTS.md`.** The matrix lists only `.github/copilot-instructions.md` for that surface, and I did not find a page that contradicts it.

## Caveat that outranks the rest

This platform changed faster in 2026 than any other part of the stack: cloud agent, code review, agentic workflows, and third-party agents all shipped or changed within the same year, and several features are in preview. Re-verify the support matrix before depending on a specific file being read.
