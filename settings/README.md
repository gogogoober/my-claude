# Settings

`settings.json` holds the settings I want on every machine. `install.sh` merges it into `~/.claude/settings.json`, keeping other settings there. A key in both takes the value here, and a list is replaced, not combined.

Removing a key here does not remove it from `~/.claude`. No secrets.
