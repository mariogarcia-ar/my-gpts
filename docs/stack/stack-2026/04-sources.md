# Sources and confidence

## Method

Eleven Tavily searches (`advanced`, 8 results each) on 2026-12-12 across the agent stack: landscape, frameworks, OpenAI platform, MCP, skills, harnesses, models, context engineering, evals, sandboxes, and the plugin format. Every load-bearing claim was then checked against a primary source — a specification, a vendor's own docs, or the standards site. Where only secondary sources agreed, it is marked below.

The 2026 search results are heavily polluted by SEO listicles. There is a whole genre of "best 34 agent harnesses" pages that reuse each other's tables, and a matching genre of "frontier model ranking" pages whose model names do not agree. Anything that could not be anchored to a primary source was dropped rather than repeated.

## Primary sources

| Source | What it establishes |
|---|---|
| [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28) and its [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) | Latest revision is `2026-07-28`; sessions and `Mcp-Session-Id` removed; stateless Streamable HTTP; server-minted handles for cross-call state |
| [Agent Skills](https://agentskills.io) and [specification](https://agentskills.io/specification) | Folder layout, `SKILL.md` as the unit, progressive disclosure |
| [AGENTS.md](https://agents.md) | Format, supported tools, "60k+ open-source projects" |
| [Agent Plugins 1.0.0 spec](https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.0.0.md) | Manifest, fixed component locations, exactly two component types, skip-invalid-component rules, `$schema` requirement, explicit non-goals |
| [OpenAI Assistants migration guide](https://developers.openai.com/api/docs/assistants/migration) | Assistants API sunset Aug 26, 2026 |
| [OpenAI: custom GPT retirement FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq) | Retirement date and what does not migrate |
| [VS Code: prompt files](https://code.visualstudio.com/docs/agent-customization/prompt-files) and [migration](https://code.visualstudio.com/docs/agent-customization/migrate-customizations) | Prompt files are Local-only; Local harness removal planned for Feb 2027; `.vscode/mcp.json` deprecated |

## Secondary sources (corroborated, not primary)

| Claim | Where it comes from |
|---|---|
| MCP donated to the Linux Foundation's Agentic AI Foundation, Dec 2025 | Multiple independent write-ups; the foundation is named consistently, the exact day is not |
| MCP ~10k servers, hundreds of millions of monthly SDK downloads | Vendor blogs and newsletter pieces; treat as order-of-magnitude |
| A2A moved into the AAIF, Aug 2026 | Two independent sources |
| Agent Skills published as an open standard, Dec 18, 2025 | Several sources agree on the date |
| OpenAI Agent Builder and Evals sunset Nov 30, 2026 | Consistent across sources; mirrors the June 3, 2026 notice |
| OTel `gen_ai.*` as the observability portability layer | Numerous platform comparisons agree |
| Snyk audit: 36% of community skills had at least one security flaw | Single source; direction is credible, number is not verified |

## What I refused to assert

**Specific model names and rankings.** Sources disagreed wildly — the same week produced different "top model" tables with names that exist nowhere else, and prices that contradicted each other by 3×. Naming a winner would have added noise, not information. Verify against each provider's pricing page when you need it.

**The 5× cost / 70× token claim.** It comes from a vendor white paper (Keyhole Software) summarizing studies it selected. The direction — harness choice dominates cost — is widely corroborated; the multipliers are not independently reproduced. Quoted in [README](./README.md) with that caveat attached.

**Benchmark percentages.** SWE-bench Verified has saturated, and different sources report different Terminal-Bench versions with different scores for the same model. The only stable statement is that harness and model are now reported separately, which is itself the interesting news.

**Framework "best" rankings.** Every framework comparison is written by someone with a stake in one of them. The table in [03-choices](./03-choices.md) maps situations to defaults, not products to winners.

## Caveats

- **Everything here has a shelf life measured in months.** The format layer is stabilizing; the product layer is not.
- **Adoption numbers come from vendors.** 41% enterprise adoption, half a billion downloads, 10,000 servers — all self-reported or aggregator-reported.
- **Governance is not portability.** A vendor-neutral spec still gets implemented differently per client: `.vscode/mcp.json` is deprecated while `.mcp.json` is native, and both are "MCP support".
