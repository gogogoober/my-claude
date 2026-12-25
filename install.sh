#!/usr/bin/env bash
# Link this repo's system prompts, agents and plugins into ~/.claude. Safe to run again.
set -euo pipefail

repo="$(cd "$(dirname "$0")" && pwd)"
claude="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"

link() {
  local from="$1" target="$2" backup
  [[ "$(readlink "$target" || true)" == "$from" ]] && return
  mkdir -p "$(dirname "$target")"
  if [[ -e "$target" || -L "$target" ]]; then
    # Backups go outside the folders Claude loads from.
    backup="$claude/backups/my-claude/$(date +%Y%m%d-%H%M%S)-$(basename "$target")"
    mkdir -p "$(dirname "$backup")"
    mv "$target" "$backup"
    echo "backed up $target to $backup"
  fi
  ln -s "$from" "$target"
  echo "linked $target"
}

link_markdown() {
  local file
  for file in "$repo/$1"/*.md; do
    [[ -e "$file" && "$(basename "$file")" != "README.md" ]] || continue
    link "$file" "$claude/$2/$(basename "$file")"
  done
}

link_markdown system-prompts/output-styles output-styles
link_markdown system-prompts/rules rules
link_markdown agents agents

# A plugin folder inside ~/.claude/skills loads as <name>@skills-dir.
for plugin in "$repo"/plugins/*/; do
  plugin="${plugin%/}"
  [[ -f "$plugin/.claude-plugin/plugin.json" ]] || continue
  link "$plugin" "$claude/skills/$(basename "$plugin")"
done

# Settings are merged, not linked, because Claude also writes to that file.
live="$claude/settings.json"
[[ -f "$live" ]] || echo '{}' > "$live"
merged="$(jq -s '.[0] * .[1]' "$live" "$repo/settings/settings.json")"
if [[ "$(jq -S . "$live")" != "$(jq -S . <<<"$merged")" ]]; then
  backup="$claude/backups/my-claude/$(date +%Y%m%d-%H%M%S)-settings.json"
  mkdir -p "$(dirname "$backup")"
  cp "$live" "$backup"
  echo "$merged" > "$live"
  echo "updated $live, backup at $backup"
fi
