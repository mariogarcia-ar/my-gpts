# Instructions

Standing guidance that the agent reads without being asked. Three usable forms, one job: tell the agent how this project works.

## The three forms

| Form | Scope | Activation | File |
|---|---|---|---|
| Repository instructions | Every request in the repo | Always | `.github/copilot-instructions.md` or `AGENTS.md` |
| File-scoped instructions | Matching files only | `applyTo` glob | `.github/instructions/*.instructions.md` |
| Nested instructions | Subtree | Path position | `AGENTS.md` in a subfolder |

`AGENTS.md` is a cross-agent format, not a Codex-only file. In the Copilot harness it can replace or accompany `copilot-instructions.md`. If the repository already has one, do not create a competing copy.

## File-scoped instructions

Frontmatter, then Markdown:

```markdown
---
name: 'Python tests'
description: 'Use when creating or updating Python tests.'
applyTo: 'tests/**/*.py'
---
Reuse fixtures from `tests/conftest.py`.
Name tests `test_<behavior>_<condition>`.
Run `python -m pytest <test-file>` after changing a test.
```

| Field | Required | Meaning |
|---|---|---|
| `name` | No | Display name; defaults to the file name |
| `description` | No | Task description; used for on-demand loading in Local sessions |
| `applyTo` | No | Comma-separated globs; no default pattern |
| `excludeAgent` | No | `code-review` or `cloud-agent`, for GitHub-side features |

`applyTo` is relative to the **workspace root**, not to `.github/instructions`:

| Pattern | Matches |
|---|---|
| `*.py` | `app.py` at the root only |
| `src/**/*.py` | `src/app.py`, `src/api/routes.py` |
| `tests/**/*.py` | `tests/test_app.py`, `tests/unit/test_app.py` |
| `**/*.ts, **/*.tsx` | TypeScript and TSX at any depth |
| `**` | Everything |

A `description` is not an extra condition on `applyTo`: it is a separate, relevance-based loading path (Local). Do not use it as a substitute for a glob.

## Nested `AGENTS.md`

The Copilot harness discovers `AGENTS.md` at the repository root, the working directory, intermediate directories, and along paths to the files it touches. Applicable files are **combined**.

Codex instead builds a chain from the root to the session's working directory, so there the subfolder must be the working directory. Same file, different discovery.

## User and organization scope

| Scope | Location |
|---|---|
| Copilot user | `~/.copilot/copilot-instructions.md`, `~/.copilot/instructions/**/*.instructions.md` |
| VS Code profile (Local) | Profile storage; sync via Settings Sync → *Prompts and Instructions* |
| Organization | Managed on GitHub; availability depends on the client |

Personal preferences belong in user scope. Team conventions belong in the repository.

## Combination and precedence

- All applicable sources are **additive**: personal + repository + organization can all apply.
- There is **no universal precedence order** across harnesses or instruction files.
- In the Copilot harness, a **custom agent's body takes precedence** over custom instructions when they conflict.
- The only reliable fix for a conflict is to remove or narrow the conflicting rule — not to add a compensating rule.

## Writing instructions that work

| Instead of | Write |
|---|---|
| Write good tests. | Reuse fixtures from `tests/conftest.py` and run `python -m pytest <test-file>`. |
| Follow the architecture. | Keep database access in `src/repositories` so handlers stay testable. |
| Follow our style. | Use the existing error type in `src/errors.ts` instead of returning strings. |

- One short statement per requirement; explain only non-obvious constraints.
- Name the command, directory, library, or existing example. Specificity is the whole value.
- Do not restate what the formatter or linter already enforces.
- Keep essential rules in the file itself. A Markdown link to a document does **not** guarantee its content reaches the model.
- Maintain the file with the code: stale commands are worse than no command.

## Settings (Local harness only)

These control Local discovery; native harnesses use their own rules:

| Purpose | Setting |
|---|---|
| Include `.github/copilot-instructions.md` | `github.copilot.chat.codeGeneration.useInstructionFiles` |
| Include matching `.instructions.md` | `chat.includeApplyingInstructions` |
| Include linked instructions | `chat.includeReferencedInstructions` |
| Include root `AGENTS.md` | `chat.useAgentsMdFile` |
| Discover nested `AGENTS.md` | `chat.useNestedAgentsMdFiles` |
| Additional search locations | `chat.instructionsFilesLocations` |

Settings-based code-generation instructions are deprecated: use files.

## Verify

1. Open **Chat: Open Customizations** and confirm the file is listed. This proves discovery only.
2. Start a **new chat** so the conversation that created the rules is not in context.
3. Ask for a small change without repeating the rules.
4. Check the **References** section, then the actual edits and tool calls.

Troubleshoot by stage: not listed → wrong harness, name, or location. Listed but not included → frontmatter or activation. Included but ignored → vague or contradictory rules.
