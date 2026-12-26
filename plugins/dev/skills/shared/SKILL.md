---
name: shared
description: The coding rules every dev skill and agent works from. Read by the other dev skills, not a task on its own.
user-invocable: false
---

# Shared coding rules

One set of rules. Architect and plan design to them, work and debug write to them, review judges by them.

The repo's own CLAUDE.md or AGENTS.md wins where it disagrees. Each rule is a default: break one only for a reason you can say in one line.

No `model:`, because this is rules-only.

## How strong a rule is

- **Must fix**: work fixes it before finishing. Review reports it as Must fix.
- Everything else: work follows it. Review reports a break as a Suggestion.

A bug, a security hole or a requirement that is not met is always Must fix when the change causes it or makes it worse.

## Less code

- Write the plainest code that solves today's problem. Nothing the task did not ask for: no extra options, flags, config or layers.
- Follow the patterns and style the codebase already has.
- Optimize only a measured problem. Obvious waste is a bug: a query in a loop, an unbounded list.

## Reuse first

- Search for an existing helper or component by what it does, not only by name, before writing one.
- **Must fix:** a new helper that duplicates one already in the repo.
- Extract on the third real use. No interface with one implementer, no wrapper that only renames.

## Structure

- Keep three jobs apart: the entry point (takes input, returns output), the logic (rules and mapping), and the connection (the bare call to an API or data store).
- **Must fix:** business rules in an entry point or a connection.
- One job per function. Return early. Past three parameters, pass an object.
- **Must fix:** logic split so far that a reader has to jump around to follow it.

## Readable code

- Names say intent in the domain's words. Booleans read as questions: `isInactive`, `hasAccess`.
- Name a compound condition before using it.
- Compute values first, then do the side effects in one place. Derive state instead of keeping copies in step.
- Comment only what the code cannot say: a reason, a trap, an outside limit. Three lines at most.

## Errors

- Validate at the boundary: user input, API responses. Trust the data inside.
- **Must fix:** a swallowed error, or a silent default that hides a failure.
- Error messages say what failed and with what.

## Changing existing code

- Every changed line traces to the task. No drive-by renames or reformatting; mention them instead.
- Remove what your change orphaned. Leave older dead code and say so.
- **Must fix:** a public signature, shared type or contract changed without the task asking for it, or with a caller left behind.

## Tests

- Test behaviour that could break: a decision, a mapping, a calculation, a permission. Inputs in, outputs out, through the public surface.
- A bug fix gets one test that fails without the fix.
- Several inputs to one function are one table-driven test.
- **Must fix:** a test that cannot fail when behaviour breaks, or one weakened to make it pass.
- Do not test that markup renders, getters, pass-throughs, or that a mock was called.

## Safety

- **Must fix:** a secret in code, a missing permission check, unescaped or unparameterized input, one user's data reaching another.

## Before calling it done

Run the narrowest check that proves the change, then the repo's type check or build and lint if it has them. Report what you ran and what it said. Never claim a check nobody ran. Remove temp files and debug logging you added.
