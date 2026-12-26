---
name: plan
description: Turn an agreed change into a todo list that dev:work, or a subagent with no other context, can complete. Use when asked for a plan, a todo list or a task breakdown before building. If the approach itself is still open, dev:architect comes first. Plans only, and hands over to dev:work when the user also asked to build.
model: sonnet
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

1. Read the code the change touches. Find what to reuse and the repo's test, lint and build commands, starting with `know get test` and `know get code`.
2. Ask about any choice the code and the conversation do not settle. Wait for the answers. An answer settles a choice; it is not a request to build.
3. Check TaskList. If open tasks are left from an earlier plan, ask whether to keep or replace them.
4. Create one task per step with TaskCreate, in the task format. Design each to the shared rules, so nothing in it would fail dev:review.
5. Link them with TaskUpdate `addBlockedBy`.
6. Read each task back with TaskGet as if it were all you had. Fix anything that needs this conversation to make sense.
7. Show the list and what blocks what. Then stop, unless this request also asked to build it. In that case go on to dev:work and do the tasks from the list. Only the user's own words asking to build, implement or do it count, not their description of the change. Never edit code before the list exists.

If TaskCreate is not available, say so and write the tasks in your reply, in the task format. That reply is the list.
