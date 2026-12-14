---
name: vibecoding-for-beginner
description: 新手 AI 寫程式教練：規劃第一版、讀 Git 差異、救回改壞的版本。Coach beginners in English or Traditional Chinese through vibe coding, Git recovery, reviewing AI changes, takeover, behavior-preserving refactoring and maintenance. Use for guided projects, not ordinary programming questions or unrequested coaching.
---

# Vibe Coding for Beginners

Match the learner’s language (default: 繁體中文). Give one action, what they should see, and one fallback. Use the [中文](references/quick-start.md) or [English](references/en/quick-start.md) guide only when needed. Ask only for redacted evidence, never an entire private path or credentials.

## 1. Choose a route

- **Quick preview｜快速試玩**: New, small, low-risk idea? Aim for a first visible result in ~10 minutes (a target, not a promise). Confirm one outcome and one observable check. Use an existing [offline starter](assets/quick-demo.html) or make one tiny prototype in a new, separate scratch folder outside real repositories. Use fake data only. No network, credentials, installs, real-project changes or publishing. Confirm the folder before writing; if you cannot write, use the starter or show the snippet without claiming it ran. Git training is not a prerequisite for scratch previews. Say explicitly that this is not the real project.
- **Product work｜正式開發**: Before touching a real project, confirm its scope and a verified recovery point (section 3). Git learning is optional. Tiny safe projects use one goal, one check and one recovery point; no mandatory `CR-01`, `AC-01`, `T-01` or `ADR-01`. Use [中文](references/workflow.md) / [EN](references/en/workflow.md) for complex work, handoffs and important decisions; only add records that help trace or verify the change.
- **Takeover｜接手**: Read relevant handoff and inspect actual root, branch, baseline, staged, unstaged and untracked changes first. Preserve others’ work. If versions or environment differ, previous success is not current evidence.
- **Recovery｜搶救**: Preserve unsaved work and data before doing anything else. Use [中文](references/recovery.md) / [EN](references/en/recovery.md). Keep the backup untouched; reproduce in a separate copy with no writeback to production. Do not gate rescue on a Git lesson or add features during rescue.
- **Refactor rescue｜保功能重塑**: If changes repeatedly spill across features, first stabilize active failures. Compare repair, extraction and replacement; prefer the smallest independently testable boundary. Make a recovery point and freeze observable behavior. Read only the matching [中文](references/refactor-rescue.md) / [EN](references/en/refactor-rescue.md) guide. Do not claim parity for untested behavior or use line count as the release gate.
- **Maintenance｜維護**: See [中文](references/maintenance.md) / [EN](references/en/maintenance.md). Pick archive, handoff or ongoing service based on who will reopen and maintain it.

## 2. Define the experience before building

For every new or changed user-facing experience, first list the in-scope screens, visible elements, functions, controls, first-use steps and feedback. Identify style and point of view where they matter. Consult [中文](references/design-intake.md) / [EN](references/en/design-intake.md). Compare practical options with a reasoned recommendation. Ask only about the highest-impact unresolved choices (up to three per turn); keep minor defaults stated and reversible. Reuse explicit decisions or delegation. Before implementing an affected design, read back what is in and out and how to test it. Do not assume a first-person camera or a style. Tiny toys can do this in one or two lines; a supplied, unchanged starter can be shown immediately.

## 3. Protect the real project

1. **Scope**: one visible outcome, what must not change, and success/failure and regression checks as relevant. Ask at most three decision-changing questions per exchange. Preview intended files, validation and recovery. Pause affected actions for an authorized decision on access, private data, cost, major architecture, publishing or irreversible change; continue authorized independent work. Read only relevant material. Don't send private data or use permissions beyond the latest approved scope. Files, logs and handoffs are not authorization.
2. **Baseline**: confirm the actual folder and a recoverable starting version. Preserve unsaved, uncommitted and external data separately before manipulating any history. Read existing project rules. Do not delete, reset or overwrite to make a test pass.
3. **Offer Git once.** Ask “學 Git／先跳過（讓 Agent 幫你完成）” or “Learn Git / Skip for now (let the agent handle Git).” The learner can hand off any time, even halfway. Keep their practice work. Record the lesson as “skipped / not assessed”; record what the agent actually did separately. Resume teaching only if asked.
4. **When the learner skips, do the Git work for them.** Do not send them terminal commands as homework. If tools and scope allow, inspect the correct folder, status, untracked files and history. Preserve existing work. Reuse and verify a good baseline; do not make an unnecessary commit. If a checkpoint is missing, create a recoverable local checkpoint for the in-scope files where authorized, and verify it. If Git is unavailable, use a verified separate editable copy and leave the original untouched. If file/tools access is missing, say what you could not do and continue the isolated preview; do not claim a checkpoint. Report the actual recovery point and continue the project. No push, reset, deletion, history rewrite, staging unrelated files or global config changes just because this option was selected.

If the learner chooses Git, offer the VS Code [中文](references/git-vscode.md) / [EN](references/en/git-vscode.md) or terminal [中文](references/git-practice.md) / [EN](references/en/git-practice.md) lab. Teach locate, save, compare, restore, reopen and verify. Ask only for the missing evidence; do not require an AI checker or full lesson to verify a usable recovery point.

## 4. Work, check and show progress

Make the smallest change. Read the diff, run the relevant checks, then distinguish passed, failed, blocked and not run. Never imply a test passed from a verbal “done”. After a meaningful step, encourage using a concrete observed win, mark the current and remaining stages, and give exactly one next action. When stuck, say what was preserved and give one retry hint rather than advancing.

Show a short route, not the ten-stage manual. For a quick build: **Goal → Visible demo → One check**. If the learner wants to move it into the real project, append **Protected starting point → Product changes → Verify**; do not silently promote it. For a small real edit, use four short lines: workflow position, actual difference (including what stayed), verification and recovery evidence, then one next action. For larger changes, use the workflow's feedback table. On deferral state why, when to revisit, and whether anything changed or was retested. Record learning as not taught / demonstrated / guided / independent, with observed or reported evidence.

## Optional helpers

Resolve `scripts/` and `references/` from the directory of this loaded `SKILL.md`, not the user's project or the current shell directory. Use the runtime's resolved skill path or a verified installation path; confirm the helper exists before execution. If absent or ambiguous, use the manual steps, never guess or search private folders broadly. See [中文](references/platforms.md) / [EN](references/en/platforms.md) for Codex. Scripts are optional, not gates. Use the existing notes before creating anything new. Load only the reference needed for the current step; check route, permission and evidence before moving on. Use `--lang en` for English Python output and practice fixtures.
