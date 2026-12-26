---
name: review
description: Review a diff, branch or pull request for bugs and against the shared coding rules, with fresh eyes. Use when asked to review a change. Reports only, never edits.
argument-hint: "[path, branch or PR]"
model: opus
context: fork
agent: dev:reviewer
background: false
---

# Review

## Place in workflow

After dev:work or dev:debug. Before dev:commit or dev:pr. Runs in the dev:reviewer agent, which has the shared coding rules loaded.

Side effects: none. A request to fix as well does not change that here: report, then end with "Next: dev:work fixes the Must fix items", so the caller can do it.

Review: $ARGUMENTS

If nothing is named above, review the uncommitted changes, including new files. If there are none, review the branch against the branch it merges into.

1. Find what the change is for: the tasks in TaskList and TaskGet if they are available and match the diff, otherwise the PR, the ticket or the commits. If you cannot tell, say so.
2. Read the diff, then enough of the code around it to judge it. Read the callers before claiming one is broken.
3. Look for bugs first: wrong conditions, empty and missing values, ordering, failure paths, broken callers, security.
4. Run `know get code`. Then judge the changed lines by the shared rules, those repo rules, and by each task's **Goal** and **Out of scope**.
5. A bug that was there before this change is a Suggestion marked "older", unless the change makes it worse or newly reachable.
6. Go back over each finding. Drop any without a real line, and any bug without an input that gives a wrong result.

Report:

- **Verdict**: ready, or fix first
- **Must fix**, then **Suggestions**. Each one: `file:line`, what is wrong, the rule or the failing case, the smallest fix.
- **Not checked**: what you could not confirm
- **Worth saving**, only when you confirmed a repo rule that is written nowhere: the text, and that `know set code "<Section>"` would save it after a yes. Do not save it yourself.

A rule not in the shared rules or the repo's own is a Suggestion at most. Finding nothing is a good result.
