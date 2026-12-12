# Surfaces and environments

Two independent choices that people collapse into one: **where you talk to the agent** (surface) and **where the agent runs** (environment).

## Surfaces

| Surface | Use it for | Notes |
|---|---|---|
| GitHub.com (Copilot panel, dashboard) | Ask, plan, delegate, review | Can move a session between surfaces |
| Agents tab in a repository | Start tasks, watch sessions | `github.com/OWNER/REPO/agents` |
| Issue assignment | Hand a scoped task to the cloud agent | Agent researches, implements, opens a PR |
| PR comment (`@agent`) | Iterate on an open PR | Same as asking a human to push a fix |
| GitHub Mobile | Start or steer a session | Read-mostly in practice |
| Copilot CLI | Terminal-native work | Built-in subagents: `explore`, `task`, `general-purpose`, `code-review` |
| IDE | Edit locally with full context | Different rules apply (`AGENTS.md` support differs) |

A session started on one surface can be continued on another when it runs in a cloud sandbox. That continuity is the main reason to prefer cloud over Actions-based execution.

## Environments

| Environment | Continuity | Scoping | Retention | Custom setup |
|---|---|---|---|---|
| Cloud sandbox | Across clients | Multiple repos in one org | For the life of the account | Fixed; no self-hosted runners |
| GitHub Actions | GitHub.com only | Single repository | 28 days | Custom compute, network, self-hosted runners |
| Remote | Depends | Depends | Depends | Your own machine or infra |

Both cloud and Actions sessions draw on the same monthly account compute allowance, which is separate from AI credits.

Practical reading:

- **Cross-repository work → cloud sandbox.** It can change several repos in one session.
- **Exotic dependencies or self-hosted runners → Actions-based.** Cloud sandboxes do not support custom compute.
- **Retention is not archival.** 28 days for Actions-based chat data; do not treat session history as documentation.

## Third-party agents

Coding agents other than Copilot can work the same tasks, in public preview. They are launched from the same places — the Agents tab, an issue assignment, an `@mention` on a PR — and produce the same kind of artifact: a pull request.

They inherit the same security protections and limitations as Copilot. They must be enabled in account settings, organization policies, or enterprise AI controls before anyone can assign work to them.

Design consequence: **the artifact is the contract.** If your repository conventions live in files the agent reads (`AGENTS.md`, instructions, skills), swapping the agent does not change the conventions. If they live in one vendor's settings, it does.

## Who can start work

- No write access to a repository → the session is read-only.
- Organization SSO requirements still apply to sessions.
- Repository owners can disable Copilot for a specific repository even when the plan allows it.

## Mental model

```
surface  = where you type
environment = where it executes
artifact = what comes back (branch, PR, comment, issue)
```

Judge a setup by the artifact and the trace, never by which surface produced it.
