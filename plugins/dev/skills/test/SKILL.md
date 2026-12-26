---
name: test
description: Decide what to test and prove a change works by running it. Use when asked to test a change or whether it works. For judging the code itself, use dev:review.
model: sonnet
---

# Test

## Place in workflow

After dev:work or dev:debug. Before dev:commit.

Side effects: may add or change tests. Saves `test` knowledge only after a yes. Never changes the code under test.

First read [the shared coding rules](${CLAUDE_PLUGIN_ROOT}/skills/shared/SKILL.md), mainly **Tests**, and [the knowledge rules](${CLAUDE_PLUGIN_ROOT}/skills/shared/knowledge.md).

The change is what is uncommitted, or else the commits not yet on the main branch. If there is neither, say there is no change to test, ask what to test and end your turn. Add no tests.

Run `know get test` and `know check test`. Use the saved commands before working them out again.

1. List what the change could break, from the tasks' **Check** sections if there are any, and the diff.
2. Run the existing tests that cover it. Add one only where the shared rules call for it.
3. Use the change the way a person would, when it can be run.
4. Report what passed, what failed with its output, and what was not tested. A failure goes to dev:debug.
5. If the commands, what they need or how to try the change by hand took work to find and are not saved, offer to save them under `test`.
