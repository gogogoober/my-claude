---
name: plan
description: Turn an agreed change into a todo list that dev:work, or a subagent with no other context, can complete. Use when asked for a plan, a todo list or a task breakdown before building. If the approach itself is still open, dev:architect comes first. Never edits code.
model: opus
hooks:
  TaskCreated:
    - hooks:
        - type: command
          command: '"${CLAUDE_PLUGIN_ROOT}"/scripts/check-task.sh'
---

# Plan

## Place in workflow

After dev:architect or dev:ticket, when there was one. Before dev:work.

Side effects: creates tasks. A hook rejects a task that is missing a section, for the rest of the session.

First read [the shared coding rules](${CLAUDE_PLUGIN_ROOT}/skills/shared/SKILL.md) and [the task format](${CLAUDE_PLUGIN_ROOT}/skills/shared/task-format.md).

1. Read the code the change touches. Find what to reuse and the repo's test, lint and build commands.
2. Ask about any choice the code and the conversation do not settle. Wait for the answers.
3. Check TaskList. If open tasks are left from an earlier plan, ask whether to keep or replace them.
4. Create one task per step with TaskCreate, in the task format. Design each to the shared rules, so nothing in it would fail dev:review.
5. Link them with TaskUpdate `addBlockedBy`.
6. Read each task back with TaskGet as if it were all you had. Fix anything that needs this conversation to make sense.
7. Show the list with its links and stop. Do not start the work.

If TaskCreate is not available, say so and stop.
