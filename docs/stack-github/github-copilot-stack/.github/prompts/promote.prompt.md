---
description: Evaluates a GPT and promotes it to stable if everything passes
agent: curator
argument-hint: GPT name
---
For the GPT `${input:name}` in `gpts/draft/` or `gpts/beta/`: use the
`evaluate-skill` skill, ask the `reviewer` subagent for a review, and move the
folder to `gpts/stable/<name>/` only if every case passes and there are no High
findings. Log the move and the review outcome in `journal.md`. Otherwise, list
what is missing, including the journal's Pending items.
