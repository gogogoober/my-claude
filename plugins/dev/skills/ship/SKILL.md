---
name: ship
description: Release a change and confirm it works live. Use when asked to deploy or release.
model: sonnet
---

# Ship

## Place in workflow

Last, after dev:pr.

Side effects: releases to a live system, only after a yes to the exact step.

First read [the shared coding rules](${CLAUDE_PLUGIN_ROOT}/skills/shared/SKILL.md).

1. Find how this repo releases. If it is not written down, ask.
2. Check that the change is merged and its checks pass. If either is not so, say so and stop.
3. Read what the release command does, down to the scripts it calls. If it would break the live system, do not release and do not ask for a yes: say what would break and offer the fix.
4. Show what will be released, where, the command and how to undo it. End your turn there. Only a yes that comes after this counts. Asking to deploy is not that yes.
5. Release, then check the changed behaviour live. If it fails, say so and offer the undo step.

A problem found after the yes cancels it: say what you found and ask again.
