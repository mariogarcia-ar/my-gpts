# Shipping

Publish only when someone else needs it. Inside your own machine, a copy into `.github/skills/` is enough.

## What travels

An **Agent Plugins 1.0** package is a folder:

```
dist/brutally-honest-critic/
├── plugin.json                  # required manifest
├── skills/
│   └── brutally-honest-critic/
│       ├── SKILL.md
│       └── references/
└── mcp.json                     # optional
```

Only two component types are portable: **skills** and **MCP servers**. Agents and hooks live under a client-specific namespace (`com.github.copilot/`), so they do not travel.

## `plugin.json`

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "brutally-honest-critic",
  "version": "0.2.0",
  "description": "Brutal, concrete editing for prose."
}
```

`$schema` and `name` are required. Do not list `skills/` or `mcp.json` in the manifest: they are discovered from fixed locations.

## Build step

The authored layout (`gpts/<state>/<name>/SKILL.md`) and the packaged layout (`skills/<name>/SKILL.md`) differ only by nesting. `scripts/build_plugin.py` makes that mechanical instead of maintaining two copies:

```bash
python scripts/build_plugin.py <name> --version 0.1.0   # one GPT -> dist/<name>/
python scripts/build_plugin.py                           # the skill kit -> dist/my-gpts-kit/
```

It drops `evals/`, `tests.md`, `results.md`, `journal.md`, and `README.md` from the package: tests and decisions are yours, not the installer's, and the client shows the skill's `description`. If the GPT has no `SKILL.md`, the script generates one from `instructions.md` plus the README's first paragraph and says so; it never edits the authored copy. See [../tools.md](../tools.md).

## Using it locally

| Goal | How |
|---|---|
| Use a package you just built | **Chat: Install Plugin from Source** → the `dist/<name>` folder |
| Keep working live while authoring | `chat.pluginLocations` (experimental) mapping `dist/<name>` to `true` |
| Use it in one project only | Copy the skill folder into `<project>/.github/skills/` |

Installing from source also accepts a Git URL, which is how a teammate gets the whole thing in one step.

## Publishing the collection

Two shapes, both are "a Git repo":

| Ecosystem | Registry file |
|---|---|
| Claude-style marketplace | `.claude-plugin/marketplace.json` listing each plugin and its `source` path |
| VS Code | `chat.plugins.marketplaces` (experimental) pointing at marketplace repositories |

A marketplace is a catalog, not a package store: it lists plugins and where they live. Each plugin keeps its own `plugin.json` and version.

Before publishing, decide one thing: **do you want people to install one GPT, or the whole collection?** Listing each GPT as its own plugin is usually better — a critic skill and a code-review skill have no reason to share a version number.

## Pre-flight

- [ ] `plugin.json` has `$schema` and `name`.
- [ ] Every skill folder name equals its frontmatter `name`.
- [ ] No `evals/`, no `README.md`, no secrets inside the package.
- [ ] Installed once from a clean state and invoked with `/`.
- [ ] Version bumped when behavior changed.
