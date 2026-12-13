# vibecoding for beginner

A Traditional Chinese coaching skill for people building their first project with AI. Learn to define one useful outcome, review a change, save a known version and recover when a feature breaks.

[繁體中文](../README.md) · [Skill instructions](../skills/vibecoding-for-beginner/SKILL.md) · [MIT](../LICENSE)

## Try it

[Download the repository](https://github.com/will102777/vibecoding-for-beginner/archive/refs/heads/main.zip) and unpack it. Copy the entire `skills/vibecoding-for-beginner` directory into `.agents/skills/` in your own project. Check for an existing copy before replacing anything. Open Codex in that project and start a new conversation.

Keep the download, your project and the empty `git-practice` folder separate. Use a second terminal for the Git exercise. Leave the exercise folder free of skill files. To rescue a broken project, start with the text instructions without installing anything in it. Retain an untouched backup and use a separate test copy. Check where all writes go and disable production connections, scheduled jobs and outbound sends in the test environment before running anything.

```text
$vibecoding-for-beginner Please coach me in English. I want to build a
personal expense tracker. Help me choose one result for the first version.
```

The [skill](../skills/vibecoding-for-beginner/SKILL.md) and its guides are Markdown. With a chat tool that cannot access local files, provide the skill text and the relevant guide yourself. See the [no-install quick start](../skills/vibecoding-for-beginner/references/quick-start.md). The original was recognized on Windows with Codex CLI 0.177.4. This release candidate was also detected in an isolated Linux project; automatic triggering and platform-specific validation are tracked in the [release checklist](release-checklist.md).

## What happens next

- Explore an idea without setting up Git. Before product edits, agree on scope and show that you can compare, save and recover a version. Experienced users can supply equivalent evidence.
- Practice in a separate disposable repository. A script can verify the sample commit history. A learner still needs to explain the changes.
- On a broken project, preserve unsaved, staged and untracked work before comparing versions. Database recovery and external side effects need separate handling.
- Keep a [scope note](../skills/vibecoding-for-beginner/assets/templates/PROJECT.md), a [data-flow note](../skills/vibecoding-for-beginner/assets/templates/ARCHITECTURE.md) and a [handoff](../skills/vibecoding-for-beginner/assets/templates/HANDOFF.md). Reuse project documentation where possible.

The optional helpers use Python 3.10+ and the standard library. Git is required to check the exercise or initialize notes inside a Git project. From the downloaded repository, preview missing notes with `python skills/vibecoding-for-beginner/scripts/init_project.py "../my-project"`. Add `--write` only after checking the destination. The preview distinguishes the worktree root from the selected notes directory and flags ignored notes. The tool preserves existing files, case variants, and missing notes still tracked in the index or current commit. Run `python -B -m unittest discover -s tests -v` with Git installed to test the package.

The skill provides guidance. It cannot enforce branch protection, restore external data or certify a learner’s understanding. [Test scenarios](../evals/scenarios.json) are reviewed separately from automated checks.
