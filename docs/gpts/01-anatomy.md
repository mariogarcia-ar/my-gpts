# GPT anatomy

## Division of labor

Each piece answers a different question. Blurring them is the most common mistake.

| Question | Piece |
|---|---|
| What is it, and for whom? | Name and description |
| How does it always behave? | Instructions |
| Where does it get its data? | Knowledge |
| What can it do beyond answering? | Capabilities / Actions |
| Where does the user start? | Conversation starters |

## Real weight of each piece

Ordered by impact on observable behavior, highest first:

1. **Instructions** — read before every response; they define role, task, constraints, and format.
2. **Knowledge** — high impact if the domain is specific; near zero if the material is generic or the model already knows it.
3. **Name, description, and starters** — they do not change reasoning, but they prime vocabulary and register; they matter for onboarding.
4. **Actions** — powerful, but only when the GPT needs data or effects outside the model. Skip them in a first version.

## What each piece does

### Name and description
The public face: they show up in search, shared links, and previews. The name should say what it does; the description, for whom and with which tasks.

### Instructions
The persistent system prompt. It defines goal, steps, tone, output format, and what to refuse. It is the only layer that always runs. Details in [02-instructions.md](./02-instructions.md).

### Knowledge
Files the GPT consults when it judges it needs them. They are not read in full: fragments are retrieved by similarity. See [03-knowledge.md](./03-knowledge.md).

### Capabilities
Switches for built-in tools: web search, image generation, canvas, data analysis. See [04-capabilities.md](./04-capabilities.md).

### Actions
Connection to your own or third-party APIs through an OpenAPI schema. The call is made by OpenAI's infrastructure, not the user. See [05-actions.md](./05-actions.md).

### Apps
Connections to services the user already has enabled. **A GPT uses apps or actions, not both**: once apps are enabled, the schema's actions are out of play.

### Recommended model
A model suggestion at conversation start. It sets nothing: the user can switch. Models in Pro mode do not support actions.

## Misplacement errors

| Symptom | Usual cause |
|---|---|
| Ignores a written rule | The rule lives in knowledge or the description, not in instructions |
| Invents domain facts | Knowledge holds generic material or is badly split |
| Answers differently every time | Web search enabled without need, or ambiguous instructions |
| Does not know when to call the API | The endpoint description does not explain what it does, or the GPT has no usage instructions |
| Says it cannot, even with the tool enabled | Action auth misconfigured, or domain blocked by the workspace |

## Anatomy of one request

```
user → instructions (always) + starters (first message only)
     → needs material? → retrieve knowledge fragments
     → needs data/effects? → action or app
     → response in the format requested by instructions
```

The key point: only `instructions` is a guarantee. Everything else is conditional and may never fire.
