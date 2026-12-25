#!/usr/bin/env bash
# TaskCreated hook: reject a task that is missing a section of skills/shared/task-format.md.
set -euo pipefail

description="$(jq -r '.task_description // ""')"
missing=()
for heading in "Goal" "Files" "Do" "Out of scope" "Check"; do
  grep -qx "## $heading" <<<"$description" || missing+=("## $heading")
done

if ((${#missing[@]})); then
  echo "Task not created. The description is missing: $(IFS=,; echo "${missing[*]}"). Follow the dev plugin's skills/shared/task-format.md and create it again." >&2
  exit 2
fi
