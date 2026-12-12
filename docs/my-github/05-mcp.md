# MCP servers

Model Context Protocol connects the agent to external tools and data: databases, issue trackers, documentation search, browsers. It is how you add capability without writing a custom extension.

## Configuration locations

| Scope | File | Status |
|---|---|---|
| Workspace, shared | `.mcp.json` at the repository root | Native, portable across Copilot clients |
| Personal / global | `~/.copilot/mcp-config.json` (`$COPILOT_HOME/mcp-config.json` if set) | Native |
| Inside a plugin (Agent Plugins 1.0) | `mcp.json` at the plugin root, requires `$schema` | Portable |
| Inside a plugin (Copilot/Claude format) | `.mcp.json` at the plugin root | Client-specific |
| `.vscode/mcp.json` | Editor-managed | **Deprecated** Local format |

Three similarly named files, three different jobs:

- **Workspace `.mcp.json`** — `{"mcpServers": {...}}`, no `$schema`. This is the Copilot convention.
- **Plugin `mcp.json`** — `$schema` **plus** `mcpServers`, no other top-level keys. Required by Agent Plugins 1.0; clients must not fetch the schema at load time.
- **Plugin `.mcp.json`** — what the Copilot and Claude plugin formats expect instead.

`.vscode/mcp.json` is the old default and still appears in most tutorials. The native Copilot runtime does not read it directly; eligible entries can be forwarded, but new configurations belong in `.mcp.json` or the Copilot user file. Existing `.mcp.json` files keep working even when the guided-setup setting is off.

## Protocol state

The current revision is **`2026-07-28`**, and it made MCP stateless: protocol-level sessions and the `Mcp-Session-Id` header are gone, and `tools/list` no longer varies per connection.

Practical effect: a server can run behind a load balancer with several replicas and no sticky sessions. If your server needs cross-call state, mint an explicit handle and pass it as a normal tool argument.

## Workspace format

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    },
    "learn": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

No `$schema` here: `mcpServers` is the only top-level key.

Two transports:

| Transport | Use | Notes |
|---|---|---|
| `stdio` | Local process | Needs the runtime on the host; runs code on your machine |
| `http` | Remote endpoint | Preferred for hosted services; may require auth |

## Adding one

1. Prefer an existing integration: a Copilot connector, a published server, or a plugin that bundles one.
2. **MCP: Add Server** offers *Copilot Global* (personal) or workspace `.mcp.json`.
3. Review publisher, command or endpoint, and requested access before starting it.
4. Approve trust explicitly. A server can run code and reach services with your permissions.

## Referencing tools from an agent

```yaml
tools: ['read', 'search', 'playwright/*']
```

`<server>/*` grants every tool a server publishes. Granting the namespace is coarse: prefer listing the specific tools when the role only needs one or two.

## Security and cost

- A server is code with your credentials. Treat it as a dependency, not as a config line.
- Tool descriptions are instructions the model reads; a malicious server can steer the agent. Use trusted publishers.
- Each connected server adds tool definitions to the context. Many servers mean fewer tokens for the actual task.

## Verify

1. Start a new session after editing configuration — running sessions do not reload it.
2. Ask for a task that needs the service and confirm the tool call happens.
3. Check the server appears in the MCP list and that its tools are enabled for the selected agent.

If a server is listed but never used, the problem is usually tool selection (too many tools, vague descriptions), not the connection.
