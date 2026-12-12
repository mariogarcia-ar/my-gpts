"""Bloquea comandos destructivos. Es un guardrail, no un límite de seguridad."""
import json
import re
import sys

BLOCKED = [
    r"\brm\s+-[a-z]*(rf|fr)[a-z]*\b",
    r"\bgit\s+push\b.*(--force|\s-f\b)",
    r"\bgit\s+reset\s+--hard\b",
    r"\bRemove-Item\b.*-Recurse.*-Force",
]

data = json.load(sys.stdin)
args = data.get("toolArgs", data.get("tool_input", {}))
if isinstance(args, str):
    try:
        args = json.loads(args)
    except ValueError:
        args = {"command": args}
command = str(args.get("command", "")) if isinstance(args, dict) else ""

if any(re.search(p, command, re.IGNORECASE) for p in BLOCKED):
    print(json.dumps({
        "permissionDecision": "deny",
        "permissionDecisionReason": "Comando destructivo bloqueado por guardrails",
    }))
