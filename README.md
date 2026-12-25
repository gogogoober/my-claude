# my-claude

My Claude setup in one place.

| Folder | What goes in it |
| --- | --- |
| `plugins/` | Claude Code plugins, one folder each |
| `agents/` | Subagents, one file each |
| `settings/` | Claude settings |
| `hooks/` | Hook scripts |
| `scripts/` | Helper scripts |
| `packages/` | Shared code |
| `system-prompts/` | Output format, coding style, general rules and preferences |

This repo is public. No secrets or private details.

## Install

This repo is the source of truth. Edit files here, not in `~/.claude`.

```sh
./install.sh
```

It links the system prompts, agents and plugins into `~/.claude`, and merges `settings/settings.json`. Run it again after adding a file. A file already in the way is renamed to a backup.

The output style is picked with `/config`.
