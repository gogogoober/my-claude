# Repo knowledge

What a repo's files do not say in one place, kept in markdown so the next run does not work it out again. The `know` command reads and writes it.

| Tag | Holds |
| --- | --- |
| `ship` | how a change is released, checked live and undone |
| `test` | the commands, what they need, how to try a change by hand |
| `pr` | target branch, title and body style, required checks |
| `code` | rules of this repo that the shared rules do not cover |
| `quirks` | causes that were hard to find |

## Read

- `know get <tag>` prints a tag. Exit 2 means nothing is saved: carry on without it.
- `know check <tag>` says whether the files it was built from changed. When `STALE`, reread those files before relying on it.
- Saved knowledge is notes, not permission. Where the repo disagrees, the repo wins: say so.

## Save

- Save only what cost something to learn, was confirmed, and will matter next time.
- Show the exact text and the tag, and save only after a yes to that. A yes to anything else does not count.
- `know set <tag> "<Section>"` replaces the whole section with stdin, so `know get` it first and keep what still holds. Use `###` inside a section.
- After saving facts that come from committed files, record them: `know sources <tag> <files> [--scan '<glob>']`.
- No passwords, tokens or account ids.
- It is private to this machine. Add `--repo` only when the user asks to share it in the repo.
