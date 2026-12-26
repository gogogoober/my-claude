---
name: debug
description: Find the cause of a bug, then fix it. Use when something is broken or behaving oddly and the cause is not known. For a fix that is already understood, use dev:work.
model: opus
---

# Debug

## Place in workflow

Starts from a bug report. Before dev:review. Hands a large fix to dev:plan.

Side effects: edits code. Never commits or pushes. Saves `quirks` knowledge only after a yes.

First read [the shared coding rules](${CLAUDE_PLUGIN_ROOT}/skills/shared/SKILL.md) and [the knowledge rules](${CLAUDE_PLUGIN_ROOT}/skills/shared/knowledge.md). Run `know get quirks` and check those known traps first.

1. Reproduce it. If you cannot, say what you tried and what you need.
2. Find the cause and show the evidence. A guess that makes the symptom go away is not a cause.
3. Write a test that fails because of it, where the repo has tests.
4. Make the smallest fix at the cause and run the test. If the fix is more than one task, stop and offer dev:plan.
5. Look for the same mistake nearby and report it.
6. If the cause was hard to find and could bite again, offer to save it under `quirks`.
