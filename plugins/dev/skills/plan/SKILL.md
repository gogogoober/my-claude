---
name: plan
description: Turn a change into a todo list that dev:work can pick up. Use when asked for a plan before building.
---

# Plan

First read [the shared code standards](../shared/code-standards.md).

1. Read the relevant code and ask only what is unclear. Do not edit code.
2. Create one task per step with TaskCreate, in the order to do them.
   - `subject`: what to do, starting with a verb.
   - `description`: enough for a fresh session: files, what to change, how to check it.
   - `activeForm`: the subject in "-ing" form.
3. Use TaskUpdate to mark which tasks block others.
4. Show the list and stop. Do not start the work.

If TaskCreate is not available, say so and stop.
