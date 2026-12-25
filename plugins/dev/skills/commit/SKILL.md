---
name: commit
description: Commit the current changes. Use when asked to commit. Does not push.
model: sonnet
---

# Commit

## Place in workflow

After dev:work or dev:review. Before dev:pr.

Side effects: creates a commit.

First read [the shared coding rules](${CLAUDE_PLUGIN_ROOT}/skills/shared/SKILL.md).

1. Read the diff. Leave out secrets, unrelated files and leftover debug code, and say what you left out.
2. Follow the repo's message style. Keep it short and say why, not only what.
3. Commit. Do not push.
