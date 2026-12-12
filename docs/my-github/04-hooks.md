# Hooks

A hook runs a command at a defined point in the agent lifecycle, whether or not the model decides to. It is the only customization that is **deterministic**: the harness triggers it.

## When a hook is the answer

| Symptom | Hook |
|---|---|
| "It forgets to run the formatter" | Post-edit hook |
| "It sometimes runs a destructive command" | Pre-tool validation |
| "We need an audit trail of tool use" | Pre-tool logging |
| "It should never read the `.env` file" | Pre-tool guard (plus file permissions) |

If the requirement is "must always happen", instructions are the wrong tool. Instructions are model-driven; the model can ignore, partially follow, or misinterpret them.

## Configuration

Workspace hooks live in `.github/hooks/*.json`:

```json
{
  "version": 1,
  "hooks": {
    "preToolUse": [
      {
        "type": "command",
        "command": "node .github/hooks/log-tool-use.cjs",
        "timeoutSec": 10
      }
    ]
  }
}
```

- Event names are camelCase (`preToolUse`) and match the payload shape the script expects.
- The command runs on the host: the runtime, dependencies, and working directory must exist there.
- `timeoutSec` bounds the script; a hanging hook stalls the workflow.

The Copilot harness shares its hook format with Copilot CLI and the Copilot app. Claude and Codex each have their own event names and payloads: a hook that runs in one harness is not portable without adaptation.

## Where hooks come from

| Source | Notes |
|---|---|
| Workspace `.github/hooks` | Shared with the repository |
| User scope | Applies across workspaces |
| Agent frontmatter `hooks` | Scoped to one agent |
| Plugin | Travels with the bundle |

Check for duplicates before adding a standalone copy of something a plugin already provides.

## Security

Hooks execute code on your machine and can run without asking the model. Before enabling one:

- Read the script, not just the JSON.
- Confirm what it receives (tool name, arguments, results) and what it does with them.
- Prefer hooks that log metadata over ones that copy arguments or file contents.
- Assume enterprise policy may restrict hooks entirely; customizations cannot override managed limits.

## Verify

1. Trigger the event with a small, safe action.
2. Confirm the hook ran (log line, side effect, or exit code) — not just that the agent said it ran.
3. Check the failure path: what happens when the script errors or times out? A silent failure is worse than no hook.

VS Code reports hook activity separately from the model's narrative. Trust the activity, not the summary.
