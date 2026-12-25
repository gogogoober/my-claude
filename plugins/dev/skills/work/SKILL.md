---
name: work
description: Implement a change, picking up tasks from the todo list. Use when asked to build, fix or change code, or to continue the plan.
---

# Work

First read [the shared code standards](../shared/code-standards.md).

1. Check TaskList first. If it has open tasks, work from them. If there are none, or TaskList is not available, work from the conversation and skip the task steps below.
2. Take the first pending task that nothing blocks. Read it with TaskGet.
3. Mark it `in_progress` with TaskUpdate.
4. Make the change, keep it small, and run the task's check.
5. Mark it `completed` only if the check passes. Otherwise leave it open and say why.
6. Repeat until no task is ready.
