# Authoring

The body of `instructions.md` is already 80% of a skill. The remaining 20% decides whether it ever activates.

## From `instructions.md` to `SKILL.md`

```markdown
---
name: brutally-honest-critic
description: Edit prose with brutal, concrete criticism instead of praise. Use when the user shares a draft, article, or post and wants it made better, even if they don't ask for criticism explicitly.
---

<the existing instructions, unchanged>
```

Three changes, nothing else:

1. `name` = folder name, lowercase with hyphens.
2. `description` = what it does **and** when to use it.
3. Nothing else. If the instructions were good, they are still good.

## The description is the whole product

Only `name` and `description` are loaded until the skill is selected. The description carries the entire burden of activation.

| Do | Don't |
|---|---|
| Imperative: "Use this skill when..." | "This skill is about..." |
| Describe user intent, not mechanics | Describe your internal steps |
| Be slightly pushy: list contexts, including indirect ones | Rely on the user naming the domain |
| One short paragraph, ≤ 1,024 chars | A truncated essay |

Example of the difference:

- Weak: `Reviews writing.`
- Strong: `Edit prose with brutal, concrete criticism instead of praise. Use when the user shares a draft, article, or post and wants it made better, even if they don't ask for criticism explicitly.`

## What to put in the body

Add what the agent would get **wrong** without you. Delete what it already knows.

| Include | Exclude |
|---|---|
| Project-specific conventions | What a PDF is |
| Non-obvious edge cases and gotchas | Generic best practices |
| Exact commands, paths, tool names | "Handle errors appropriately" |
| One concrete example | Three examples that compete |
| Output template when format matters | Prose describing the format |

A `## Gotchas` section is usually the highest-value part:

```markdown
## Gotchas

- Never praise before criticizing; the first sentence must contain a problem.
- Do not soften with hedges ("perhaps", "maybe") — the criticism loses its effect.
- If the draft is technical, cite the exact line, not the section.
```

Every time you correct the agent during a run, that correction belongs in Gotchas.

## Size and progressive disclosure

- Keep `SKILL.md` **under 500 lines and ~5,000 tokens**. That is the guidance from the format's own authors, not a hard limit.
- Move detail into `references/`, and say **when** to read it: `Read references/rubric.md when scoring a submission.`
- A reference nobody is told to open is a file that never gets opened.
- Put output templates in `assets/` if they are long; inline them if they are three lines.

## Calibrate the control

| Task type | Style |
|---|---|
| Fragile sequence (migrations, deploys) | Prescriptive: exact command, no options |
| Judgment work (review, editing, planning) | Purpose + criteria; let the agent choose the path |
| Tool with many equivalents | One default, alternatives mentioned briefly |

Giving five equal options produces five different behaviors. Pick one default.

## Checklist before `beta`

- [ ] `name` matches folder, valid characters only.
- [ ] `description` says what and when, imperative, under 1,024 chars.
- [ ] Body is under 500 lines; the rest is in `references/`.
- [ ] Each reference file has an instruction about when to open it.
- [ ] Gotchas section exists and came from real corrections.
- [ ] No secrets, no personal paths, no client names.
