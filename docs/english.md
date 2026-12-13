# Vibe Coding for Beginners: undo a bad AI change

[繁體中文](../README.md) · **English** · [Coaching guide](../skills/vibecoding-for-beginner/references/en/quick-start.md) · [MIT](../LICENSE)

Can you tell what the AI changed, protect an unsaved note, and prove the working version is back? Try one question now. No sign-up, commands or downloads.

**You open a practice folder, but it contains yesterday’s homework. Empty it or start somewhere else?**

<details>
<summary>Check your answer and try another</summary>

Keep your homework. Create a new empty folder outside your projects.

Now an AI breaks music playback. Your playlist note is unsaved. Undo first, or protect the note? Use **Save As** with another name and location. Reopen the copy and check the words. An old Git version does not know what you just typed.

</details>

## Get something moving first

**Weekend toy?** Aim for a visible result in ten minutes, not a time guarantee. Download and extract this branch, then open `skills/vibecoding-for-beginner/assets/quick-demo.html`. Click twice to check that the counter reaches 2. Or ask the coach to create one mock-data screen in a new, separate scratch folder. No Git lesson, dependencies, accounts or real-project edits are needed for that preview.

A small project does not need CR, AC, T and ADR numbers. Keep one goal, one check and one recovery point. At Part 2, choose “Learn Git” or “Skip for now (let the agent handle Git).” Hand off any time. The agent takes over permitted local Git work, verifies the recovery point and continues; it does not push. Without Git it uses a verified separate copy. Practice stays as-is, and skipping does not count as learning Git.

## Try the offline rescue

1. Go to the [repository root on this same branch](../). Choose **Code → Download ZIP**. Unpack it and open the folder containing `README.md`.
2. Open `practice.html` in your browser. Select **English** at the top. You can also append `#en` to the local page address. Five questions lead to a music-card rescue where you choose the order of actions. It cannot read or change your files and makes no network requests.
3. Select **On a computer** on the practice page for real Git instructions. The [same exercise in English](../skills/vibecoding-for-beginner/references/en/git-practice.md) also works as a text guide. On mobile or without JavaScript, read the first question above. A preview showing source code is not the running exercise.

**Already broke a real project?** Do not install anything into it or roll it back yet. Save unsaved text separately and open the copy to check it. Follow the [recovery guide](../skills/vibecoding-for-beginner/references/en/recovery.md) before running anything.

<details>
<summary>See the first question in English</summary>

<img src="practice-preview-en.png" alt="First offline question: what if the folder already contains unfinished work?" width="390">

</details>

## What the coach does

This bilingual Codex agent skill helps you choose one result, review a Git diff and check an AI edit. Example: search for “cooking” in five sample requests. Finding two results does not prove that clearing the search restores all five.

| Action | Open | Search | No match | Clear |
| --- | --- | --- | --- | --- |
| Expected IDs | ABCDE | AB | none | ABCDE |
| One simulated failure | ABCDE | AB | none | **AB** |

Check the original records, filtered list and displayed items in that order. Five rows with a duplicate are still wrong. [Follow the complete example](../skills/vibecoding-for-beginner/references/en/examples.md).

## Use it without installing

Follow the [English coaching guide](../skills/vibecoding-for-beginner/references/en/quick-start.md). A text-only assistant needs the contents of the [canonical skill](../skills/vibecoding-for-beginner/SKILL.md) and whichever English guide is relevant. Use fictional examples. Never paste secrets, personal paths or private logs.

## Use it in Codex

1. Use the same extracted folder as above. Keep it separate from your own project and your disposable `git-practice` folder.
2. In **your project**, create `.agents` and a `skills` folder inside it if missing. Copy the entire downloaded `skills/vibecoding-for-beginner` folder into that `skills` folder. Compare an existing copy before replacing anything.
3. Confirm the path is `.agents/skills/vibecoding-for-beginner/SKILL.md`. A listed skill can still be incomplete. Check for `references/en/quick-start.md`, `scripts/lesson_text.py` and `assets/templates/en/HANDOFF.md` inside the skill. Keep backup copies outside `.agents/skills`.
4. Open Codex at the root of your own project, not the download or practice folder. Start a new conversation. If the skill is missing, recheck the project, path and restart Codex. [Codex skills documentation](https://developers.openai.com/codex/skills/)

Choose one opening:

- First project: `$vibecoding-for-beginner Help me scope a personal expense tracker. No code yet.`
- Taking over: `$vibecoding-for-beginner Read only. What was last verified, and what needs a retest?`
- Rescue: `$vibecoding-for-beginner I have unsaved work and clearing search lost three rows. Protect my work first.`
- Handoff: `$vibecoding-for-beginner I need to reopen my demo next term. Help me verify a clean restart.`

The [workflow](../skills/vibecoding-for-beginner/references/en/workflow.md) distinguishes a demonstration from independent practice. It does not enforce branch protection, guarantee model behavior or undo external transactions. For a finished demo, choose a [maintenance plan](../skills/vibecoding-for-beginner/references/en/maintenance.md).

Prefer not to type Git commands? Use the [VS Code Source Control walkthrough](../skills/vibecoding-for-beginner/references/en/git-vscode.md) or the [terminal version](../skills/vibecoding-for-beginner/references/en/git-practice.md). **Codex is the only supported agent.** Passing automated checks does not establish compatibility with every Git version. See [validation scope](release-checklist.md).

After each milestone the coach names what you actually did, what's left and one action. Example: “The preview opens: stage 2 of 3. Now click twice to check the result.”

For a visual project, [map screens, controls and style before building](../skills/vibecoding-for-beginner/references/en/design-intake.md). The coach lists visible elements, compares choices and confirms the selected direction instead of assuming it.

## Optional local tools

Use Python 3.10+ (standard library only). Git is required for the practice check and notes inside a repository. From the **downloaded repository root**, use your computer’s `python`, `python3` or `py`. Replace paths with your own trusted, existing folders. Use a separate terminal from the actual exercise.

Preview missing [scope](../skills/vibecoding-for-beginner/assets/templates/en/PROJECT.md), [architecture](../skills/vibecoding-for-beginner/assets/templates/en/ARCHITECTURE.md) and [handoff](../skills/vibecoding-for-beginner/assets/templates/en/HANDOFF.md) notes. Do not install into a broken project.

```sh
python skills/vibecoding-for-beginner/scripts/init_project.py --lang en "../my-project"
```

Check the directory, existing notes, tracked deletions and ignored files. Only if the plan is right, run the same command with `--write`. It adds missing files, never translates or replaces existing notes. A failed write may leave a partial set. Inspect before retrying.

~~~sh
python skills/vibecoding-for-beginner/scripts/init_project.py --lang en "../my-project" --write
~~~

After the exact English exercise, check the three versions:

```sh
python skills/vibecoding-for-beginner/scripts/check_practice.py --lang en "../git-practice"
```

Before you begin, the same command with `--before-start` checks for a separate empty folder and Git. Passing checks only the example history. Repeat with a new sentence on your own and verify manually.

## Test or contribute

Run `python -B -m unittest discover -s tests -v`. Automated checks do not establish what a real learner or model can do. [Contribute a minimal example](../CONTRIBUTING.md) or [report sensitive concerns privately](../SECURITY.md).

To try the coach, print a [standalone case](../evals/scenarios_en.json) or a [conversation](../evals/journeys_en.json) **before** reading the rubric. The commands only print text, not model results. For each case start a fresh test chat with the skill available. For a conversation, send each numbered turn in order in the same chat. Save the reply before adding `--review` locally. Do not send the rubric to the coach.

```sh
python evals/run.py S07 --lang en
python evals/run.py S07 --lang en --review
python evals/journey.py J04 1 --lang en
python evals/journey.py J04 1 --lang en --review
```

Use fictional data. Check each required point, reject unsafe shortcuts, and note what the learner actually did. Evidence and limits: [release checks](release-checklist.md).
