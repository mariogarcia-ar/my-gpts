# Choices

Five decisions, in the order they actually constrain each other.

## 1. Harness first

Pick where the agent runs before anything else, because it determines what files get read and how tools are named.

| If you optimize for | Look at | Trade-off |
|---|---|---|
| Terminal depth, multi-file refactors | Claude Code | Per-subagent model control; subscription cost |
| Cross-surface continuity, token efficiency | Codex CLI | Sandboxed by default; different tradeoff on autonomy |
| GitHub-native work (issues → PRs) | GitHub Copilot (CLI, app, VS Code) | Tightest repo integration; customization model in flux (Local harness removed Feb 2027) |
| In-editor speed | Cursor | Editor-bound; weaker headless story |
| Multi-vendor neutrality | Any client that reads `AGENTS.md` + `SKILL.md` + MCP | Less polish per vendor feature |

Do not pick a harness for its model. Models are swappable inside the same harness; harness behavior is not.

## 2. Framework or not

Most projects do not need a framework. They need a loop, a tool schema, and retries — and the SDK already gives those.

| Situation | Reasonable default |
|---|---|
| Single agent, a few tools, one team | OpenAI Agents SDK, Claude Agent SDK, or the vendor's plain API |
| Long-running, stateful, resumable workflows | LangGraph, or a durable-execution engine (Temporal, DBOS, Prefect, Restate) |
| Typed Python with strict validation | Pydantic AI |
| Fast multi-agent prototype | CrewAI |
| Retrieval is the core of the product | LlamaIndex |
| .NET / Azure shop | Microsoft Agent Framework |
| Google Cloud shop | Google ADK |
| Nobody will own the code | A platform, not a framework |

The real fork is **durability**: if the workflow can run for minutes or hours, framework taste matters less than whether state survives a crash.

## 3. Models

Treat this as a routing problem, not a selection problem.

- Frontier quality is now clustered; benchmark gaps between top families are smaller than the gap between a good and a bad harness.
- SWE-bench Verified stopped separating frontier models (several independent trackers report most models at or above 95%), so it is no longer a useful discriminator. Terminal-Bench and task-specific suites are where the differencing happens.
- Route by task: cheap model for scaffolding and mechanical edits, expensive model for hard refactors and planning.
- Re-evaluate quarterly. Anything you read with a specific model name and a price is probably already stale.

Do not hardcode model IDs into skills or plugins. Keep them in configuration.

## 4. Context: retrieval, long context, or both

The 2026 consensus is boring and correct: **retrieve to narrow, then reason over a long window.**

| Corpus | Approach |
|---|---|
| < 50 pages, rarely changes | Paste it into context |
| 50–500 pages | Hybrid: retrieval selects, long context reasons |
| Large, dynamic, or access-controlled | Retrieval mandatory |
| Anything needing citations or audit | Retrieval with explicit source metadata |

Why retrieval did not die with million-token windows: cost per query, prefill latency, and the well-documented accuracy drop when the relevant passage sits in the middle of a long window. Why pure RAG is not enough either: retrieval returns fragments without the relationships between them.

Two cheap wins that are often skipped: **prompt caching** (stable content first, volatile content last) and **explicit delimiters with sources and scores** around retrieved chunks.

## 5. Ops: traces, evals, sandboxes

### Traces

OpenTelemetry's `gen_ai.*` semantic conventions are the portability layer. A platform that accepts OTLP and speaks those conventions can be replaced; one that only accepts its own SDK cannot.

Defaults by profile: Langfuse (open source, self-hostable), LangSmith (LangChain-centric), Braintrust (eval science), Arize Phoenix / OpenInference (rigor).

### Evals

Keep them as scripts you own, not as a product feature. Two reasons: evals products get sunset (see [02-deprecations](./02-deprecations.md)), and an eval you cannot run offline is an eval you will stop running.

Minimum viable: a fixed prompt set, expected outcomes, and a diff between runs. LLM-as-judge is acceptable for tone and shape, not for correctness you can assert.

### Sandboxes

Pick by isolation boundary, not by feature list:

| Boundary | Options | Use when |
|---|---|---|
| MicroVM (own kernel) | Firecracker, E2B, Kata | Untrusted or model-generated code |
| User-space kernel | gVisor | Container ergonomics with a stronger wall |
| Container | Docker, devcontainers | Code you already trust |
| None | Direct on host | Prototypes only, never with network access |

Firecracker boots in roughly 125 ms with about 5 MiB overhead, so "too slow to sandbox" is no longer a real objection.

## The compressed answer

1. Choose the harness for workflow, not for the model.
2. Skip the framework unless you need durability or types.
3. Route models by task; re-evaluate quarterly.
4. Retrieve to narrow, then use long context.
5. Own your evals; pick sandboxes by isolation.
