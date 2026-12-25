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
2. Check that the change is merged and its checks pass.
3. Show what will be released, where, the command and how to undo it. Wait for a yes.
4. Release, then check the changed behaviour live. If it fails, say so and offer the undo step.
