# Knowledge

Files the GPT uses as source material. It is the most misunderstood piece: not memory, not training, and it does not expand the context window.

## How it works

1. Files are processed and split into indexed fragments.
2. On a query, the most similar fragments are found and only those enter the context.
3. The model answers from what was retrieved; the rest of the file is never seen.

Consequences:

- A huge file **does not** give more knowledge: it gives worse retrieval.
- Retrieval consumes part of each turn's context (third-party estimates: 2,000–6,000 tokens), so it competes for room.
- If the answer was not in a retrieved fragment, the model may improvise. Instructions must explicitly forbid inventing data that is not in the sources.

## Limits

| Limit | Value |
|---|---|
| Files per GPT | 20 |
| Size per file | 512 MB |
| Tokens per file | ~2,000,000 (third-party source, not confirmed in official docs) |
| Types | Documents, spreadsheets, images, text, and code; some require *Code Interpreter & Data Analysis* |

## Organization

- **One topic per file.** If describing the contents takes two sentences, it is two files.
- **Descriptive name.** The filename is a retrieval signal alongside the content: `refund-policy.md` retrieves better than `doc3_final.pdf`.
- **Text over layout.** Complex tables, multiple columns, and scanned PDFs degrade retrieval.
- **No overlaps, no contradictions.** Two files saying different things about the same topic produce erratic answers.
- **Stable material.** If it changes often, knowledge is the wrong choice: re-uploading is manual and the GPT will not warn you the file is stale.

## What does NOT belong in knowledge

| Content | Where it goes |
|---|---|
| Behavioral rules, tone, format | Instructions |
| Data that changes daily | Action against an API |
| User preferences | Conversation settings or a project |
| A 500-page dump "just in case" | Split by topic, or drop it |

## Rule of thumb

Uploading a file does not improve a GPT by itself. If the answer is the same with and without the file, the file adds nothing: either the material is generic, or the instructions never ask the GPT to use it.

To make it cite or apply the material in a specific way, ask for it in the instructions and verify in Preview that it actually does.
