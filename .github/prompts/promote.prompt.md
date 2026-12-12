---
description: Evaluates a GPT and promotes it to stable if everything passes
agent: curator
argument-hint: GPT name
---
For the GPT `${input:name}` in `gpts/draft/` or `gpts/beta/`: use the
`evaluate-skill` skill, ask the `reviewer` subagent for a review, then run
`python scripts/promote_gpt.py <name>` only if every case passes and there are no
High findings. The promotion logs itself; record the review outcome in the
journal. Otherwise, list what is missing, including the journal's Pending items.
