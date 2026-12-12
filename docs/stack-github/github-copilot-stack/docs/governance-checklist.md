# Before enabling agents

- [ ] The firewall allows only real dependencies.
- [ ] Branch protection requires a human approval.
- [ ] There are no secrets in the repo; `.env`-like files are excluded.
- [ ] Code review, cloud agent, and MCP policies are defined deliberately.
- [ ] Content exclusion covers generated and vendored files.
- [ ] There is a budget or spending limit.
- [ ] Someone is responsible for reviewing agent PRs: <name>
- [ ] Enterprise only: decide whether `strictPluginOnlyCustomization` applies (it can block loose skills, agents, hooks, or MCP from the repo).
