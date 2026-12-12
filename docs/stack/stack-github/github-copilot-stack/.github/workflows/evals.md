---
on:
  schedule: weekly
  workflow_dispatch:
permissions:
  contents: read
engine: copilot
tools:
  edit:
  bash: [":*"]
safe-outputs:
  create-pull-request:
    draft: true
---
# Weekly evals

For every GPT under `gpts/stable/*/`, follow
`.github/skills/evaluate-skill/SKILL.md`.

`results.md` is the baseline. Open a pull request only if a case that used to
pass now fails, documenting it in the GPT's `regressions.md` and appending a
journal entry that names the failing case.
If `results.md` is missing, report it in the logs.
Do not modify instructions, cases, or `results.md`.
