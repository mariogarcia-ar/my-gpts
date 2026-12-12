# Templates

Replace the placeholders. Delete lines that do not apply — shorter is better.

## `AGENTS.md` (or `.github/copilot-instructions.md`)

Same content either way. `AGENTS.md` is the portable one.

```markdown
# Project conventions

* Add HTTP handlers under `src/api/routes`.
* Keep database access in `src/repositories` so handlers stay testable.
* Use the existing error type in `src/errors.ts`; do not return error strings.
* Name tests `test_<behavior>_<condition>` and run `npm test -- <file>`.
* Update the OpenAPI spec when a route changes.
```

Ten lines, all verifiable, nothing that a linter already does.

## `.github/skills/test-changes/SKILL.md`

```markdown
---
name: test-changes
description: Run the tests that cover a code change and report results. Use when validating an edit before committing.
---

# Test changes

1. Find the tests that cover the changed code.
2. Run only those with `npm test -- <file>`.
3. If they fail, report the failing assertion and the smallest fix.
4. Report what passed, what failed, and what could not run.

Do not run the full suite unless asked.
```

## `.github/agents/reviewer.agent.md`

```markdown
---
name: Reviewer
description: Review code for incorrect behavior and missing tests. Read-only.
tools: ['read', 'search']
---
Review the supplied code. Read related files when needed.

Focus on incorrect behavior, unhandled errors, and missing tests.
Report findings with file, line, impact, and a suggested fix.
If you find nothing, say so and list what you could not verify.

Do not edit files or run commands.
```

The `tools` line is what makes it read-only; the last sentence alone is just a preference.

## Optional: a step that must always run

`.github/hooks/format.json`, after editing files:

```json
{
  "version": 1,
  "hooks": {
    "preToolUse": [
      { "type": "command", "command": "node .github/hooks/check.cjs", "timeoutSec": 10 }
    ]
  }
}
```

Use a hook only for something that must be guaranteed. Instructions are guidance; hooks are execution.

## Optional: one external system

`.mcp.json` at the repository root:

```json
{
  "mcpServers": {
    "learn": { "type": "http", "url": "https://learn.microsoft.com/api/mcp" }
  }
}
```

Add this only when the task genuinely needs data outside the repository.
