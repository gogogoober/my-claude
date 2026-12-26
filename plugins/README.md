# Plugins

One folder per Claude Code plugin, each with its own `.claude-plugin/plugin.json`.

The `dev` plugin keeps its coding rules in `dev/skills/shared/`. Its `bin/know` command stores per-repo knowledge in markdown, described in `dev/skills/shared/knowledge.md`; test it with `python3 -m unittest discover -s plugins/dev/tests`.
