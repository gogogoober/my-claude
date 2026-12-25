# my-claude

This repo is the source of truth for my Claude setup. It is public: no secrets or private details.

## Where things go

| Path | What goes in it |
| --- | --- |
| `system-prompts/output-styles/` | Output formats |
| `system-prompts/rules/` | Coding style, general rules and preferences, one topic per file |
| `plugins/` | Claude Code plugins, one folder each |
| `agents/` | Subagents, one file each |
| `settings/` | Claude settings |
| `hooks/` | Hook scripts |
| `scripts/` | Helper scripts |
| `packages/` | Shared code |

Edit these files here, never through `~/.claude`.

## Wiring it up

Run `./install.sh`. It links the system prompts, agents and plugins into `~/.claude`, and merges `settings/settings.json`.and is safe to run again.

- Run it on a new machine, and after adding, renaming or removing a file, or changing settings.
- It does not remove the old link of a renamed or deleted file. Delete that link by hand.
- It backs up any file in its way. Compare the backup with the repo copy and tell me about differences.
- Pick the output style with `/config`.
