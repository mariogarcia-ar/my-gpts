# Lifecycle: create, share, retire

> The product has been retiring since 2026-12-11. This section documents both the historical flow and the current state, because the collection depends on material from GPTs that can no longer be created.

## Who can create (Dec 2026)

| Account | Create | Edit existing |
|---|---|---|
| Personal (Free, Go, Plus, Pro) | No | Yes, until retirement |
| Business / Enterprise / Edu | Per workspace | Per permissions |
| Affected Enterprise | No since 2026-10-26 (except FedRAMP) | Yes, until retirement |
| Mobile | No (use only) | No |

The editor lives at `chatgpt.com/gpts` → *Create*, on the web. Two modes: **conversational** (describe it and let it draft) and **configuration view** (direct fields). For serious work, use the second: it is more explicit and versionable.

## Working in the editor

1. Clear, specific name and description.
2. Instructions (see [02-instructions.md](./02-instructions.md)).
3. Knowledge if there is stable material (see [03-knowledge.md](./03-knowledge.md)).
4. Minimal capabilities (see [04-capabilities.md](./04-capabilities.md)).
5. Actions only if necessary (see [05-actions.md](./05-actions.md)).
6. Four realistic conversation starters, not filler.
7. Test in **Preview** before saving.
8. Create / Update. Changes save as a draft until applied.

**Versions:** the editor's `•••` menu gives history and restore. Restoring a GPT with actions may require reconfiguring authentication.

## Sharing levels

| Level | Scope |
|---|---|
| Invite-only | Creator only; in a workspace, chosen users or groups |
| Anyone at the workspace with the link | Workspace members |
| Your workspace | All members |
| Anyone with the link | Public by link, if the account allows it |
| GPT Store | Public and listed, if account and workspace allow it |

Publishing a GPT does **not** require sharing it publicly. Personal accounts can no longer publish new GPTs.

## Retirement

| Date | Milestone |
|---|---|
| 2026-09-11 | Notice to Enterprise admins |
| 2026-10-26 | New GPT creation ends in affected Enterprise workspaces |
| 2026-12-11 10:00 PT | Standard retirement: GPTs become unavailable |
| 2027-02-28 | FedRAMP and Enterprise with approved deferral; end of Admin plugin migration |

Once retired:

- GPTs disappear from the sidebar.
- Links to unmigrated GPTs return *Not Found*.
- Links to migrated GPTs open the plugin, only if the user has access.
- Existing conversations stay in chat history.

## What the migration carries over

| Element | Moves to the plugin? |
|---|---|
| Instructions | Yes → they become a *skill* |
| Knowledge files | Yes → skill reference files |
| Connected apps | Yes |
| Actions | **No**, they must be rebuilt |
| Chosen model | **No** |
| Sharing and access | **No**: the plugin starts private and is not auto-installed |
| Drafts and unpublished edits | **No**: the last published version migrates |
| Prior chats | They do not move, but remain available |

After migrating, the original GPT becomes read-only until retirement.

## The replacement: plugins = skills + apps

- **Skill**: a package of reusable instructions, with optional resources and scripts. It is the authoring format for the workflow.
- **Plugin**: a distributable package grouping skills and apps.
- A plugin with skills only needs no app connection.

In the new flow, the user invokes a skill/plugin explicitly (`@`) or ChatGPT picks it on its own when the description matches the task. That is why the skill's `description` now does the job the GPT's name and description used to do.

## Lightweight alternative

If the use case was "keep instructions and files together for ongoing work", a ChatGPT **project** covers it: instructions in project settings, attached files, grouped chats. It does not carry actions or sharing.

## Practical consequence

For this collection, what must be preserved and versioned is the pair **instructions + material**, because it is the only portable part. Actions must live separately, with their own schema and auth notes.
