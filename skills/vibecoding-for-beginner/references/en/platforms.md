# Installed skill paths are not project paths

[繁體中文](../platforms.md)

- **Codex** is the primary tested host. `$vibecoding-for-beginner` is explicit Codex invocation, and `agents/openai.yaml` defines Codex UI metadata. Other agents need not use either.
- **Antigravity**: For an existing global plugin that bundles this entire skill, resolve helper paths from the loaded `skills/vibecoding-for-beginner/SKILL.md` directory inside that plugin. See [Agent skills](https://antigravity.google/docs/skills/) and [Codex migration](https://antigravity.google/docs/migration/codex/). This is portable path guidance, not a claim of testing this release in Antigravity.
- **Keep two paths separate.** The script lives under the installed skill, while its argument points to the learner's project. Confirm both before running something like `python "/actual/skill/scripts/init_project.py" "/actual/project"` for a preview. Only add `--write` after checking the preview and permission to write. If either path is uncertain, use the manual guide; do not execute a similarly named script from the working directory.

A stronger reasoning model is a better fit for the full multi-turn workflow. Smaller models may miss later constraints. This is guidance, not a benchmark. Load one relevant guide and confirm one step at a time; do not rely on a model to enforce permissions or to certify unobserved tests.
