---
name: ticket
description: Read or write a ticket. Use when asked about, or to file, an issue or ticket.
model: sonnet
---

# Ticket

## Place in workflow

First. Before dev:architect or dev:plan.

Side effects: files or edits a ticket, only after showing the text and getting a yes.

First read [the shared coding rules](${CLAUDE_PLUGIN_ROOT}/skills/shared/SKILL.md).

To read a ticket, fetch it with its comments and answer. Change nothing.

To write one:

1. If you cannot tell what the problem is, ask.
2. Check the open tickets for the same problem.
3. State the problem, the scope, what is out of scope, and how to tell it is done. Write the last one as checks someone can run, so dev:plan can copy them into tasks. Say what needs to happen, not how to code it.
4. Show the full title and body in your reply, ask whether to file it as shown, and end your turn there. Only a yes that comes after this counts. Asking for a ticket is not that yes.
