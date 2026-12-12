# The stack for building the GPTs

How to turn the collection in this repository into artifacts that still work in 2026: a **skill** per GPT, evaluated, versioned, and packaged only when someone else needs it.

> Verified 2026-12-12. Built from [../my-github-min/](../my-github-min/README.md), [../my-github/](../my-github/README.md) and [../stack-2026/](../stack-2026/README.md). The product the collection was named after retired on 2026-12-11; the content is what survives.

## The stack, in one table

| Job | Use | Why not the alternative |
|---|---|---|
| Author and test | VS Code + Copilot harness (Claude Code and Codex read the same files) | Chat windows leave nothing versioned |
| Store a GPT | One `SKILL.md` folder per GPT | A prompt file is legacy; a custom GPT is retired |
| Store its knowledge | `references/` inside the skill | Uploaded files are gone with the product; retrieval is the same either way |
| Prove it works | `evals/evals.json` + with/without runs | "Looks good to me" is not a state change |
| Share it | Agent Plugins 1.0: `plugin.json` + `skills/` + `mcp.json` | Client-specific bundles only load in one client |
| Repo conventions | `AGENTS.md` at the root | Instructions inside each skill duplicate and drift |

Everything above is plain files. That is the point: the only layer that has never been retired.

## What each piece maps to

Your [README](../../README.md) already has the right shape. Only the names change:

| You have | It becomes | Note |
|---|---|---|
| `instructions.md` | `SKILL.md` body | Same text; add frontmatter |
| (missing) | `SKILL.md` `description` | The single most important line — it decides activation |
| `knowledge/` | `references/` | Loaded on demand, not up front |
| `tests.md` | `evals/evals.json` | Machine-runnable, same content |
| states `draft`/`beta`/`stable` | same, with exit criteria | See [03-evals.md](./03-evals.md) |
| `README.md` per GPT | same | Scope, what it does **not** do, origins |
| `journal.md` | same | What changed, why, and what is still missing |

## The loop

```
real task → extract skill → 2-3 evals → run with/without
   → fix what failed → add gotchas → rerun → stable
```

Five rules that keep the loop honest:

1. **Start from a task you actually did.** A skill synthesized from a generic article is filler; one extracted from a worked example carries your edge cases.
2. **Add only what the agent would get wrong.** Everything else is context cost.
3. **Test the description separately from the body.** A perfect skill that never triggers is a dead file.
4. **Compare with and without the skill.** If nothing improves, the skill is not adding value — delete it.
5. **State changes require a failing eval to justify the change.** Otherwise it is a blind edit.

## Documents

1. [Layout](./01-layout.md) — repo structure, `AGENTS.md`, and how a skill gets discovered.
2. [Authoring](./02-authoring.md) — from `instructions.md` to a `SKILL.md` that triggers.
3. [Evals and states](./03-evals.md) — test cases, the with/without run, exit criteria per state.
4. [Shipping](./04-ship.md) — plugin packaging and the marketplace.
5. [Sources](./05-sources.md) — primary guidance and what is not verified.

## The uncomfortable part

Half of the value of an old GPT was its instructions, and the other half was everything you cannot recover: the actions it called, the model it ran on, the files you no longer have. Reconciling with that is [03-evals](./03-evals.md): a skill you rebuilt and tested is worth more than one you restored and never ran.
