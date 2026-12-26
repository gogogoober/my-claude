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

1. Fetch. Read every commit and the diff against the target branch, including commits only the remote branch has.
   - Uncommitted files stay out unless the user says to include them. Name them.
   - If an unfixed Must fix is known, say so and ask before going on.
   - If the commits are on the main branch, ask before moving them to a new one.
2. Push the branch. Never push to the main branch and never force push.
   - If the remote branch has commits yours lacks, rebase your unpushed commits onto them, run the tests again and say so. On a conflict, or if their commits contradict yours, stop and ask.
3. Open the pull request with what changed, why, and how it was checked. Use the repo's template if it has one.
