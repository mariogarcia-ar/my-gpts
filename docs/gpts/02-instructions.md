# Instructions

Instructions are the system prompt: they apply to the whole conversation and define how the GPT responds, what it avoids, and in what format.

## Recommended structure

Six blocks, in this order:

1. **Role and goal** — who it is and what result it delivers.
2. **Inputs** — what it receives and what to do when something is missing.
3. **Procedure** — steps; for flows with decisions, `when X → do Y`.
4. **Output format** — structure, length, what never to include (filler, greetings).
5. **Limits** — what it refuses, how it says so, when it hands off.
6. **Examples** — one short input/output pair; for classifications, one acceptable and one unacceptable.

Separate blocks with headings or explicit delimiters: they help priorities stand out.

## Writing rules

| Do | Avoid |
|---|---|
| Positive, concrete instructions: "Cite the source for every claim" | Lists of prohibitions with no alternative: "Don't make things up" |
| Verifiable sentences | Adjectives: "be helpful", "be professional", "high quality" |
| One brief example | Long examples that compete with the real material |
| Define what happens when data is missing | Assume the model will ask |
| Describe tone through observable traits | "Friendly tone" with no definition |

When a prohibition is unavoidable, pair it with the expected alternative. Official guidance favors positive, concrete instructions over long lists of don'ts.

## Length

There is no official number, but practical evidence converges: **150–300 words** of well-structured instructions outperform blocks of thousands. Every instruction token competes with retrieved material and with the conversation.

Working rule: if an instruction does not change a response you have seen fail, it is dead weight.

## Anti-patterns

- **Contradictions**: "be concise" + "explain every step in detail". The model picks one, not always well.
- **Data in instructions**: price tables or lists that change. They belong in knowledge or an action.
- **Copied policies**: legal paragraphs nobody verifies and the model does not apply reliably.
- **Tone micromanagement**: 40 style rules instead of one sample paragraph.
- **Instructions that restate what the tool already does**: describing how to search the web does not improve the search.

## Template

```text
You are <role> for <audience>. Your goal is <concrete outcome>.

Inputs: <what you receive>. If <data> is missing, ask before answering.

Procedure:
1. <step>
2. When <condition> → <action>
3. <step>

Format: <structure>. Max <n> words. No greetings or closing remarks.

Limits: if <case>, <behavior>. Do not invent data that is not in the sources.

Example:
Input: <...>
Output: <...>
```

## How to validate them

Instructions are not evaluated by reading them but by running them against a fixed prompt suite. See [07-curation.md](./07-curation.md).

Before adding a new rule, reproduce the failure with the same prompt: if it does not reproduce, the problem was not the instructions.
