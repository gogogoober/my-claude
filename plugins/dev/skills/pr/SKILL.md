---
name: pr
description: Open a pull request. Use when asked to open or create a PR.
model: sonnet
---

# PR

## Place in workflow

After dev:commit and dev:review. Before dev:ship.

Side effects: pushes the branch and opens a pull request. Being asked for a PR is the approval for both.

First read [the shared coding rules](${CLAUDE_PLUGIN_ROOT}/skills/shared/SKILL.md).

1. Read every commit and the diff against the target branch. If something is uncommitted or an unfixed Must fix is known, say so first.
2. Push the branch. Never push to the main branch and never force push.
3. Open the pull request with what changed, why, and how it was checked. Use the repo's template if it has one.
