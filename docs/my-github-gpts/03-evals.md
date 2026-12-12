# Evals and states

A state change without evidence is a mood. This page is how `draft` → `beta` → `stable` gets decided by a run, not by taste.

## `evals/evals.json`

```json
{
  "skill_name": "brutally-honest-critic",
  "evals": [
    {
      "id": 1,
      "prompt": "Here's the intro to my article, can you make it better?",
      "expected_output": "Names at least two concrete problems in the first sentence, with no praise before them, and offers a rewrite.",
      "files": ["evals/files/intro.md"]
    },
    {
      "id": 2,
      "prompt": "review this post, make it more direct",
      "expected_output": "Same behavior under a casual, terse prompt.",
      "files": ["evals/files/post.md"]
    }
  ]
}
```

Rules for the prompts:

- **Realistic.** Real users mention paths, names, and context. `"process this"` tests nothing.
- **Varied.** Casual and precise, terse and verbose, one in another language if the skill claims to handle it.
- **At least one boundary.** Malformed input, ambiguous request, or a case where following the skill literally would be wrong.
- **Start with 2–3.** Expand after the first run reveals what you actually need to check.

## The with/without run

Run each case twice: once **with** the skill and once **without** (or against the previous version). Same prompt, clean context, new session each time.

```
brutally-honest-critic-workspace/
└── iteration-1/
    ├── eval-1/
    │   ├── with_skill/      # output + notes
    │   └── without_skill/   # baseline
    └── benchmark.md         # what changed, and what it cost
```

Keeping the baseline is the whole point. If the answer is the same with and without the skill, you have written a file for nothing — and that is a valid, useful finding.

Watch the **traces**, not just the output. An agent that tries three approaches before finding one is telling you the instructions are vague; one that applies an irrelevant rule is telling you the skill is over-scoped.

## Assertions

After the first run, convert the expected outputs into checks you can repeat. Keep them narrow:

| Good assertion | Bad assertion |
|---|---|
| "The first sentence contains no compliment." | "The tone is good." |
| "A rewrite is proposed for every criticism." | "The response is helpful." |
| "Runs `npm test -- <file>` before editing." | "Follows the workflow." |

Use an LLM judge for tone and shape; assert deterministically anything that can be asserted deterministically.

In this repository the deterministic part lives in `tests.md` as `Contains:` and `Does not contain:` phrases, and `scripts/run_evals.py` checks them. Cases with neither key are recorded as `manual`: judge those yourself. See [../tools.md](../tools.md).

## Testing the description separately

Triggering is a different failure from quality. Build about 20 queries: 8–10 that should activate the skill, 8–10 that should not.

```json
[
  { "query": "can you roast my landing page copy", "should_trigger": true },
  { "query": "what's the syntax for a for loop in rust", "should_trigger": false }
]
```

Include indirect phrasing ("my boss hated this intro, help"), casual register, typos, and at least one near-miss that must **not** trigger. If near-misses trigger, the description is too broad; if indirect ones fail, it is too narrow.

## Exit criteria

A state change is a folder move under `gpts/`: `draft/` → `beta/` → `stable/`. The table is the only criterion; there is no state field to edit.

| State | You leave it when |
|---|---|
| `draft` → `beta` | `SKILL.md` + at least 3 evals exist, the skill appears in `/`, and it runs without errors |
| `beta` → `stable` | All evals pass, the description survives the trigger set, gotchas cover every correction made, and what it does NOT do is documented |
| `stable` → `draft` | A model or client change breaks a case that used to pass |
| any → deleted | Without the skill the result is just as good |

Deletion is a legitimate, common outcome. A skill that only adds ceremony is maintenance debt.

## The iteration loop

1. Run all cases.
2. Grade against assertions.
3. Propose changes from the failures **and** the traces.
4. Apply one coherent change.
5. Rerun everything in a new `iteration-N+1/`.
6. Stop when feedback is consistently empty or gains flatten.

Change one thing per iteration. Two changes in one step and you cannot tell which one worked.

## Where the run and the decision are stored

Two files, two jobs:

| File | Holds | Written by |
|---|---|---|
| `results.md` | The last run: date, command, and each case's outcome | `scripts/run_evals.py` |
| `journal.md` | The decision: what changed, why, and what is still missing | `scripts/journal.py`, plus the other lifecycle tools |

`results.md` proves the cases pass; the journal explains why they were touched. A stable GPT needs both, and neither replaces the other.

## Cost discipline

Evals cost tokens. Keep the set small and honest: 3–5 cases for most skills, expanded only when a real regression slips through. A 40-case suite nobody runs is worse than 4 cases run every change.
