# Capabilities

Switches that give the GPT more than text generation. Each one adds capability and also variability.

## Catalog

| Capability | Purpose | Cost of enabling it |
|---|---|---|
| Web search | Information past the training cutoff, live data | Variable results across sessions; the same prompt can answer differently |
| Image generation | Create images from text | Latency and per-image cost; the GPT starts offering them |
| Canvas | Draft and edit long or structured content | Changes the delivery mode (document instead of chat) |
| Code Interpreter & Data Analysis | Calculations, file analysis, charts | Required for certain knowledge formats; longer responses |
| Apps | Use services the user already connected | Mutually exclusive with actions; requires user authorization |

## Rule: enable the minimum

Every switch widens the space of possible behaviors. A writing GPT does not need web search; a document-analysis GPT does not need image generation.

Control question: **which concrete response fails without this tool?** If there is none, turn it off.

## Web search

- Useful when the correct answer depends on current data.
- Incompatible with deterministic answers: results change depending on which pages get retrieved.
- If enabled, instructions must say what to do with sources (cite them, prioritize them, ignore low-quality results).

## Code Interpreter & Data Analysis

Beyond running calculations, it is a requirement for some knowledge file types. If the GPT works with spreadsheets, it is almost always on.

## Apps

They connect external services the user already authorized. In that mode the GPT does not use `actions`: the two mechanisms do not coexist in the same GPT.

If an app is unavailable to the user, the GPT can still work with everything else, but capabilities that depend on that app cannot.

## Before adding a tool

Official guidance is explicit: **tighten instructions and add examples first**, then add tools. Most quality problems are instruction problems, not missing features.
