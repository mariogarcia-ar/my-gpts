# Governance

Everything an agent can do is bounded by four controls. Configure them before expanding what the agent knows, not after.

## 1. Sandboxing

| | Cloud sandbox | Local sandboxing |
|---|---|---|
| Runs | GitHub-hosted isolated Linux env | Your machine |
| Limits | The whole session is off-machine | Which resources commands can reach |
| Repos | Clones every repo the session needs | Your working tree |
| Config | Repository and organization firewall allowlists | OS-level restrictions configured locally |

They are separate technologies with separate settings. A policy for one does not apply to the other — a common assumption that fails silently.

## 2. Network and firewall

Cloud sessions reach the internet through a firewall with allowlists:

- **Recommended allowlist** for common package registries and services.
- **Custom domain rules** for anything else, kept as narrow as possible.
- Organization and enterprise admins manage the policy; repository owners can further restrict.

A session that cannot reach a dependency fails at install time, which looks like a broken agent but is a firewall rule. Check the rule before rewriting instructions.

## 3. Approvals and identity

- The cloud agent **cannot approve a pull request it created** on behalf of the requesting user.
- PRs opened under the agent's own app identity need one additional human approval.
- Approvals and merges remain human actions unless you deliberately configure otherwise.
- Agents get their own identity: give it the smallest permission set that works, and let credentials expire when the task ends.

The design principle: **the agent proposes, the human disposes.** Any setup where that inverts is a policy decision that should be written down, not discovered later.

## 4. Policy and content controls

| Control | Effect |
|---|---|
| Copilot policies per org/enterprise | Enable or disable code review, cloud agent, MCP servers, CLI |
| Content exclusion | Keeps specified files out of Copilot context |
| Rulesets | Restrict which custom agents or workflows can be used |
| Repository-level disable | Owners can turn off Copilot for one repo |
| Agentic workflow safe outputs | Limits writes to declared operations |

Content exclusion is not a security boundary for secrets. Remove secrets from the repository; do not rely on the agent not reading them.

## Cost and quota, briefly

- Compute for cloud and Actions-based sessions draws on a monthly account allowance, separate from AI credits.
- Code review consumes AI credits; a no-license rollout requires explicitly enabling paid usage.
- Budgets exist at organization and enterprise level.

Cost surprises mostly come from parallelism: several cloud sessions running evals in a loop cost more than one developer chatting. Cap it with budgets rather than with instructions.

## Checklist before enabling agents on a repository

- [ ] Firewall allowlist covers the real dependencies and nothing else.
- [ ] Branch protection requires a human approval; agent approvals are not counted.
- [ ] Secrets are not in the repo, and `.env`-style files are excluded.
- [ ] Org policies for code review, cloud agent, and MCP are intentional.
- [ ] Content exclusion covers generated files and vendored dependencies that would pollute context.
- [ ] Budget or spend limit exists for the organization.
- [ ] Someone owns reviewing agent-opened PRs; a queue nobody reads is worse than no agent.
