---
name: ship
description: Release a change and confirm it works live. Use when asked to deploy or release.
model: sonnet
---

# Ship

## Place in workflow

Last, after dev:pr.

Side effects: releases to a live system, only after a yes to the exact step. Saves `ship` knowledge, only after a yes.

First read [the shared coding rules](${CLAUDE_PLUGIN_ROOT}/skills/shared/SKILL.md) and [the knowledge rules](${CLAUDE_PLUGIN_ROOT}/skills/shared/knowledge.md).

## 1. Load

Run `know get ship` and `know check ship`.

- Nothing saved: learn it from the release docs, scripts, CI and task runner. Ask for everything they do not answer in one message. Never guess a command, a target or an undo.
- `STALE`: reread the changed files and say what is different.

## 2. Check before asking for a yes

- The change is committed, merged and pushed, and its checks pass. If not, say what is missing and stop. Do not fix it as part of releasing.
- The saved release windows and order rules allow it now.
- Read what each release command does, down to the scripts it calls, even when the knowledge is fresh.
- Look at what is live now: what version, and whether the undo step would have something to restore.

If the release would break the live system, do not ask for a yes. Say what would break and offer the fix.

## 3. Show the plan and wait

For each step give the target, the command, how you will check it and how to undo it. Name what will change for users, and anything you could not check. If you learned something worth saving, show it here and ask about saving it as its own question.

End your turn. Only a yes that comes after this counts. Asking to deploy is not that yes, and neither is saved knowledge.

## 4. Release

- One step at a time. After each, run its check against the live system and confirm the changed behaviour, not only that the command succeeded.
- Where the knowledge says `Runs deploy: user`, give the command, wait, then check it yourself.
- A problem found after the yes cancels it: say what you found and ask again.

## 5. When a check fails

Stop releasing. Say what failed, with its output, and what is live now.

Undo without asking only when all of these hold: the knowledge says `Auto rollback: yes`, the plan you showed named that undo step, and there is an earlier version to restore. Then check live again and say you undid it. Otherwise offer the undo step and wait.

## 6. Save

Offer to save what is new: the commands, the order, the check, the undo, or a trap you hit. Sections of the `ship` tag:

- **Facts**: what is released and where
- **Order rules**, **Release rules**: windows, approvals, `Runs deploy: claude|user` (default claude), `Auto rollback: yes|no` (default no)
- **Steps**: a `###` per target, each with Do, Verify and Undo
- **Repo notes and quirks**: traps, dated

Never set either setting unless the user chose it.
