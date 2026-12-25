# Task format

How a todo item is written, so that someone with only that item and the repo can finish it. dev:plan writes it, dev:work and the dev:worker agent read it, dev:review checks against it.

- `subject`: what to do, starting with a verb.
- `activeForm`: the same in "-ing" form.
- `description`: the template below. Keep all five headings, in this order.

```
## Goal
What is true when this is done, and why it is wanted. Include any decision from the conversation this task depends on.

## Files
- path/to/file: what changes in it
- Read: path/to/example: the pattern to follow
- Reuse: name in path/to/helper, or "none, searched for X"

## Do
1. The change, with exact names, signatures and values.
2. Each case it must handle, and what happens in it.

## Out of scope
- What to leave alone, and which other task covers it.

## Check
- The exact command, and the result that means it worked.
```

## Rules

- **It stands alone.** No "as discussed", "like the previous task" or "see the plan". When it builds on another task, name what that task leaves behind: the file, the function and its signature.
- **No open choices.** A limit, a message, a name or an edge case is decided here. If you cannot decide it, ask the user before creating the task.
- **Real paths.** Every path and name was read in the repo, not guessed. Paths are relative to the repo root. A file the task creates is marked "new".
- **One concern.** One worker can finish it in one sitting, and the repo still builds after it. Its tests belong to it, not to a later "add tests" task.
- **The check is runnable.** If only a person can check it, say what to do and what to look for.
- **Dependencies are links.** Use TaskUpdate `addBlockedBy`. Two tasks that edit the same file are linked too, so they never run side by side.
