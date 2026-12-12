---
name: evaluate-skill
description: Runs a GPT's tests.md cases under gpts/<state>/<name>/ and records the result. Use when changing instructions or before promoting to stable.
---
1. Read the GPT's `instructions.md`, `knowledge/`, and `tests.md`.
2. Run each case without looking at the expected result until you have the answer.
3. Mark each as pass, fail, or not runnable, with the evidence.
4. Compare with `results.md` and flag regressions.
5. Unless this is a scheduled run, update `results.md` with the date and model.
6. After changing an instruction or a case, append the change to `journal.md`: what changed, why, and what remains.
Do not edit instructions or cases during the evaluation.
