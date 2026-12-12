---
applyTo: "gpts/**"
---
- The README says what the GPT does, its origins, and debugging notes.
- The state is the folder that contains it (`draft`, `beta`, `stable`); do not duplicate it in the README.
- `journal.md` records what changed, why, and what is still missing; append, never rewrite.
- `instructions.md` covers a single purpose and says when to use it.
- Reference material goes in `knowledge/`, not inside the instructions.
- Every case in `tests.md` has an input and an expected result, and is independent.
