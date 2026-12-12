# Sources and method

## Method

Research done with Tavily (`advanced` search, 8 results per query) on **2026-12-12**, with 10 queries: anatomy, instructions, knowledge, capabilities, actions, publishing, product status, API comparison, retirement, and plugins. Every structural claim was then checked against OpenAI's official documentation, which wins over blogs when they conflict.

Secondary sources were used only to confirm dates and for practical heuristics that OpenAI does not publish.

## Official sources

| Document | What was taken |
|---|---|
| [Creating and editing GPTs](https://help.openai.com/en/articles/8554397-creating-and-editing-gpts) | GPT pieces, knowledge limits (20 files × 512 MB), instruction guidance, capabilities, apps vs actions, version history, who can create |
| [Configuring actions in GPTs](https://help.openai.com/en/articles/9442513-gpt-actions-in-the-gpt-builder) | Authentication, schema, `x-openai-isConsequential`, privacy policy, actions unavailable in Pro |
| [Production notes on GPT Actions](https://learn.chatgpt.com/api/docs/actions/production) | Timeouts, TLS, description limits (300/700 characters), payloads, headers, description best practices |
| [GPT Action authentication](https://developers.openai.com/api/docs/actions/authentication) | Auth types and mixing with unauthenticated endpoints |
| [Sharing and publishing GPTs](https://help.openai.com/en/articles/8798868-introducing-the-gpt-store) | Sharing levels and publishing eligibility |
| [Custom GPT retirement and migration FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq) | Retirement dates, what survives, what does not, migration |
| [Plugins in ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt-and-codex) | Plugin definition, skills + apps, directory |
| [Skills in ChatGPT](https://help.openai.com/en/articles/20001066) | What a skill is and how it is shared |
| [Moving custom GPT workflows to plugins](https://learn.chatgpt.com/docs/migrate-custom-gpts) | GPT vs plugin comparison table |
| [Build skills](https://learn.chatgpt.com/docs/build-skills) | `SKILL.md` format, explicit and implicit invocation |

## Secondary sources

Used to corroborate the timeline and construction practices:

- ppc.land — [Custom GPTs face a December 11 shutdown](https://ppc.land/custom-gpts-face-a-december-11-shutdown-as-openai-moves-them-to-plugins)
- FourWeekMBA — [OpenAI Retires Custom GPTs Dec. 11](https://fourweekmba.com/ai-openai-retires-custom-gpts-dec-11-creators-move-to-plugins)
- The AI Hat — [Custom GPT Retirement: December 11](https://theaihat.com/custom-gpt-retirement)
- Taskade — [ChatGPT Plugins (2026)](https://www.taskade.com/blog/chatgpt-plugins)
- valta.si — [Knowledge files: limits, formats, tips](https://valta.si/blog/custom-gpt-knowledge-files)
- Fastio — [Custom GPT token limit and retrieval](https://fast.io/resources/custom-gpt-token-limit)
- CustomGPT.ai — [Best practices for GPT prompts](https://customgpt.ai/customgpt-prompt-best-practices)

## Unconfirmed figures

These numbers appear in secondary sources and are **not** in official documentation. They are offered as orientation, not as contract:

| Figure | Reported value | Status |
|---|---|---|
| Tokens per knowledge file | 2,000,000 | Unconfirmed |
| Context consumed by retrieval | 2,000–6,000 tokens per turn | Third-party estimate |
| Ideal instruction length | 150–300 words | Practical heuristic, no official basis |
| Files per GPT | 10 | **Contradicted**: official docs say 20 |

## Caveats

- **Product in transition.** Between September 2026 and February 2027 the state of GPTs, plugins, and permissions changed several times and may keep changing. Dates and availability depend on the account or workspace: the in-product notice is authoritative.
- **SEO content.** Much of the search material on "how to create a GPT" is outdated or written to rank. Anything that conflicted with official docs was discarded.
- **Third-party prompt collections** (B3o, tjadamlee, prompts.chat) are useful starting material, but they carry no knowledge or actions: they reconstruct only one of the six pieces.

## Note on the original README

The initial claim that "OpenAI closed the GPT Store and replaced it with the plugin directory" is right about the outcome but imprecise about the order: the App Directory was renamed the Plugin Directory in July 2026, and in September the retirement of GPTs was announced for December 11, 2026. The prompt collections remain useful; the product does not.
