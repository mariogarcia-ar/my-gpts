# Building GPTs: a guide

A GPT is not a long prompt. It is a bundle of six pieces, each with a distinct job, and most failures come from putting one piece where another belongs.

> Verified on 2026-12-12 against OpenAI's official documentation. The product is being retired: read [06-lifecycle.md](./06-lifecycle.md) before starting anything new.

## The six pieces

| Piece | Job | Where it lives |
|---|---|---|
| Name and description | Public identity and framing | Editor fields |
| Instructions | Behavior, tone, steps, format, limits | Instructions field |
| Knowledge | Reference material the GPT can consult | Uploaded files |
| Capabilities | Built-in tools (search, images, analysis) | Toggles |
| Actions | External APIs via OpenAPI | Schema + auth |
| Conversation starters | Onboarding: what to ask for | 4 sample prompts |

## Six rules that summarize it

1. **Rules go in instructions; material goes in knowledge.** A file does not define behavior.
2. **Short wins.** 150–300 words of well-structured instructions usually beat 2,000 words of rules.
3. **One topic per knowledge file**, with a descriptive name: the filename is a retrieval signal.
4. **Enable only the needed tools.** Every capability adds variability.
5. **Apps and actions are mutually exclusive**: a GPT uses one or the other, never both.
6. **A GPT is an artifact you test**, not something you publish and forget: fixed prompt suite, version, comparison.

## Hard limits that shape the design

| Limit | Value |
|---|---|
| Knowledge files | 20 per GPT, up to 512 MB each |
| Action timeout | 45 s |
| Action request/response payload | < 100,000 characters each |
| OpenAPI endpoint description | 300 characters |
| OpenAPI parameter description | 700 characters |
| Action transport | TLS 1.2+, port 443, text only |
| Custom headers in actions | Not supported |

## Documents

1. [Anatomy](./01-anatomy.md) — what each piece does and how the work is divided.
2. [Instructions](./02-instructions.md) — how to write them, structure, and anti-patterns.
3. [Knowledge](./03-knowledge.md) — files, retrieval, and how to organize them.
4. [Capabilities](./04-capabilities.md) — built-in tools and when to turn them on.
5. [Actions](./05-actions.md) — APIs, OpenAPI, authentication, and real limits.
6. [Lifecycle](./06-lifecycle.md) — create, share, publish, retire, and migrate.
7. [Curation](./07-curation.md) — states, test suite, and criteria for calling a GPT done.
8. [Sources](./08-sources.md) — where each fact comes from and what remains unverified.

## One GPT or a team of them

The six pieces describe one agent. They also compose: a GPT can be a **team of role agents** — a
solution architect, a business analyst, a PM, a developer and a QA — where each role is its own
instruction set with its own standards, and a thin orchestrator decides who acts and what artifact
travels between them.

A team is not six pieces multiplied; it is the same pieces with the instructions split by role:

| Piece | Single agent | Team |
|---|---|---|
| Instructions | One prompt does everything | Orchestrator routes; `roles/<role>/` holds each specialist |
| Knowledge | One folder | Shared folder plus per-role folders |
| Tests | Behaviour of the whole | Routing, handoff, back-edge, out of scope |

It is worth splitting when one prompt would have to hold competing standards at once — design
trade-offs, requirement discipline, delivery plan, code and verification in the same text — and
each role produces an artifact the next one can be judged against. It is not worth it when the
roles would share 90% of their instructions: that is one agent with a longer prompt.

In this repository, both shapes live in the same folder and move through the same states; see
[../tools.md](../tools.md#one-agent-or-a-team).

## What this means for the collection

The collection keeps its value as **material: instructions and knowledge**, because that is the only part that survives the product's retirement. What does not survive: actions, the chosen model, and sharing configuration. See [06-lifecycle.md](./06-lifecycle.md#what-the-migration-carries-over).

For where skills and plugins fit in the wider 2026 stack, see [../stack-2026/](../stack-2026/README.md).
