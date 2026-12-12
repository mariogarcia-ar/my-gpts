# Review and automation

Three products that look similar and are not: **code review** reviews a diff, **agentic workflows** run a task in Actions, **automations** run a task on a schedule or event from the Agents tab.

## Code review

Request it from the Reviewers panel on a PR. It usually answers in under 30 seconds.

| Behavior | Detail |
|---|---|
| Output | Comments labeled `High` / `Medium` / `Low`, with suggested changes when possible |
| Default verdict | **Comment** — it does not count toward required approvals |
| Optional | Can be configured to leave `Approve` reviews |
| Fix loop | "Fix with Copilot" on a comment creates a draft instruction for the cloud agent |
| Without a license | Organization members without a Copilot license can use it, if two policies are enabled |

What to configure for quality:

- `.github/copilot-instructions.md` for repository rules. Code review on GitHub also reads `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, and `REVIEW.md`.
- Automatic review on new PRs, if the team wants a baseline.
- Clear severity expectations: the model picks severity, and severity without a definition is noise.

The honest limitation: a review that always says "Comment" cannot block a merge. If you need a gate, combine it with branch protection and a human approval — not with a stronger instruction.

## Agentic workflows

Repetitive repository work defined in **Markdown** and executed as a **GitHub Actions workflow** by a coding agent (Copilot, Claude, Codex, Gemini, or another supported engine).

```
workflows/triage.md        # frontmatter + natural-language instructions
workflows/triage.lock.yml  # compiled Actions workflow
```

| Component | Purpose |
|---|---|
| Frontmatter | Triggers, permissions, allowed write operations ("safe outputs") |
| Markdown body | Instructions the agent follows |
| `gh aw` compile | Produces the `.lock.yml`; commit both files |

Security model, which is the reason this is more than a cron with an API key:

- Agents run in **firewalled containers** with **read-only tokens** by default.
- Writes are limited to declared safe outputs, checked by agentic threat detection.
- The compiled workflow is reviewable before it runs.

Good first candidates: issue triage, CI failure investigation, weekly status summaries, documentation drift. Bad candidate: anything that must be idempotent and sub-second — that is still a script.

## Automations

Tasks defined once and run on a schedule or on repository events, managed from the **Agents** tab. Available in eligible private and internal repositories.

| | Agentic workflow | Automation |
|---|---|---|
| Defined in | Repository Markdown, compiled | Agents tab |
| Runs as | GitHub Actions | Copilot-managed |
| Needs Actions enabled | Yes | No |
| Reviewable diff | Yes, the compiled workflow | Less explicit |
| Best for | Repo-scoped logic that belongs in version control | Personal or team recurring tasks |

If the automation matters to more than one person, it belongs in the repository as an agentic workflow.

## The combination that actually works

1. **Code review** catches the diff-level issues on every PR.
2. **Branch protection** requires one human approval; the agent's approval never counts by default.
3. **Agentic workflow** runs the evals or the linters that must always run, deterministically.
4. **Automation** handles the low-stakes recurring chores nobody wants to file.

Each layer answers a different question. Replacing one with another is how teams end up trusting a "Comment" review as a merge gate.

## Applying it to the collection

An agentic workflow that runs each skill's evals on a schedule turns "stable" into a checked claim:

```markdown
---
on: schedule
permissions: read-only
safe-outputs: [pull_request]
---
For every skill under gpts/stable/*/ with an evals/evals.json,
run its evals and open a pull request only if a case that
previously passed now fails. Do not modify skill instructions.
```

The interesting property: if nothing regressed, the workflow produces nothing. A gate that speaks only when broken gets kept.
