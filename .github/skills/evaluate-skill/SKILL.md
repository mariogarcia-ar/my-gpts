---
name: evaluate-skill
description: Runs a GPT's tests.md cases under gpts/<state>/<name>/ and records the result. Use when changing instructions or before promoting to stable.
---
1. Run `python scripts/validate.py <name>` and stop on errors.
2. Read the GPT's `instructions.md`, `knowledge/`, and `tests.md` to know what each case expects.
3. Run `python scripts/run_evals.py <name> --cmd "<command>" --model "<label>"`. It sends each case to the command and compares the answer with the `Contains:` and `Does not contain:` phrases without showing you the expected result first.
4. Judge the cases it reported as `manual` yourself, against their `Expected:` text.
5. Compare `results.md` with the previous run and flag regressions.
6. After changing an instruction or a case, log it: `python scripts/journal.py <name> -m "<what changed>" --why "<reason>" --evidence "<case or run>"`.
Do not edit instructions or cases during the evaluation.
