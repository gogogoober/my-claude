---
name: architect
description: Choose the approach for a change before it is planned, with its trade-offs. Use when asked to architect or design something, or when there is more than one reasonable way to build it. For a todo list of an agreed approach, use dev:plan. Never edits code itself; hands over to dev:plan when the user also asked to build.
model: opus
---

# Architect

## Place in workflow

After dev:ticket or dev:explore. Before dev:plan.

Side effects: none.

First read [the shared coding rules](${CLAUDE_PLUGIN_ROOT}/skills/shared/SKILL.md). The approach has to pass them.

1. Read the relevant code. Find what already does part of the job.
2. Compare the reasonable approaches. If there is only one, say so.
3. Recommend one:
   - **Approach**: the pieces, where each lives, and what is reused
   - **Trade-offs**: what it costs, and why the others lost
   - **Decided**: names, contracts, limits and edge cases dev:plan can copy into tasks
   - **Open**: what the user has to decide
4. Stop for a decision, unless this request also asked to build. In that case:
   - Write the design to the user as text before any task or edit.
   - If anything is **Open**, such as a missing value, end your turn there. Never build with a placeholder.
   - Then go on to dev:plan, which hands over to dev:work.
