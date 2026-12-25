---
name: commit
description: Commit the current changes. Use when asked to commit. Pushes only when the user asks for that too.
model: sonnet
---

# Commit

## Place in workflow

After dev:work or dev:review. Before dev:pr.

Side effects: creates a commit. Pushes the current branch only when asked.

First read [the shared coding rules](${CLAUDE_PLUGIN_ROOT}/skills/shared/SKILL.md).

1. Read the diff and the untracked files. Leave out secrets, unrelated files and leftover debug code, and say what you left out.
   - When a file mixes debug code with wanted changes, stage only the wanted lines, for example with `git apply --cached`. Leave the file on disk as it is.
   - Check `git diff --cached` before committing. Ask only if the lines cannot be separated.
2. Follow the message style in `git log`. Keep it short and say why, not only what.
3. Commit on the current branch, even when it is main. Make a new branch only if the user or the repo asks for one.
4. Push only if the user asked for it in this request. Push the current branch, never force, and say where it went. If they asked for a pull request, go on to dev:pr instead.
