---
name: work
description: Implement a change, picking up tasks from the todo list, or from the conversation when there is no list. Use when asked to build, add or change code, or to continue the plan. For a bug whose cause is unknown, use dev:debug.
model: opus
---

# Work

## Place in workflow

After dev:plan, or straight from a request. Before dev:review. Uses the dev:worker agent.

Side effects: edits code and updates tasks. Never commits or pushes.

First read [the shared coding rules](${CLAUDE_PLUGIN_ROOT}/skills/shared/SKILL.md).

## Find the work

1. Check TaskList first. If it has open tasks, work from them. If the request is about something else, say the list is still open and do the request.
2. If there are none, or TaskList is not available, work from the conversation and skip the task steps below.
3. If you are a subagent and your prompt holds a full task in the task format, do that one only.

## Each task

1. Take the first pending task that nothing blocks. Read it with TaskGet and mark it `in_progress`.
2. Do it here, or hand it to a subagent as below.
3. Run the task's check yourself and read the diff against the shared rules. Fix every Must fix.
4. Mark it `completed` only if the check passes. Otherwise set it back to `pending` and say why.
5. Repeat until no task is ready.

If a task is wrong or leaves a choice open, fix its description with TaskUpdate before going on. Ask the user when the choice is theirs.

## In a subagent

Do this when the user asks for subagents or parallel work.

- Start `dev:worker` with the repo path, the subject and the **full description, word for word**. Do not send a task number: a background subagent has no task tools and cannot look it up.
- Run tasks side by side only when nothing links them and their **Files** do not overlap.
- You own the list. The worker reports, you check, you mark.
- A worker that reports "Missing from the task" means the task was thin. Fix the description, then continue that worker.

When the list is finished, say what changed and which checks ran, and offer dev:review.
