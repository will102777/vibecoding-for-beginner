# Preserve first. Then decide what to undo.

[繁體中文](../recovery.md) · [Start here](quick-start.md)

**Real work at risk?** Stop adding features. Leave the original intact. If production is losing data, disclosing access or duplicating charges, recommend stopping affected actions and alerting the owner. Isolating a service or contacting others requires authorization.

## Keep four kinds of evidence

1. In the editor, use Save As to put unsaved work in a secure separate location without replacing originals. Reopen the copy and compare. Record when, where, version and ownership without sharing private paths.
2. In a trusted project, identify root, branch, commit, staged and unstaged differences, untracked files and important ignored content. Read separately: `git rev-parse --show-toplevel`, `git status -sb --untracked-files=all`, `git --no-pager log -5 --oneline`, `git --no-pager diff --cached`, `git --no-pager diff`. No commits? Record that. A new branch does not save unsaved editor text.
3. Keep a readable preservation copy outside the project. Preserve staged and working versions separately. Check external Git data, untracked and ignored files, databases and settings. Spot-check key files. Keep private copies and logs out of the repository.
4. Collect minimal steps, expected vs. actual results, redacted errors or absence of logs, and changes since the last good run. Include relevant configuration, service, dependency and data differences. Record unknowns instead of guessing.

## Use a different test copy

Do not use the preservation copy as a workbench. Before installing, running, testing or changing files in a test copy:

- Verify output paths and links cannot write back to the original or backup. A .git file can point elsewhere; check `git rev-parse --show-toplevel --git-dir --git-common-dir`.
- Use fake data and isolated settings. Confirm active database and service destinations, including environment overrides. Never paste connection strings.
- Disable real sends, charges, scheduled jobs, automatic sync and outbound writes **in the test environment**, not production. If any boundary is uncertain, stay read-only or use a new fake-data example.

## Test the smallest explanation

For missing search results, compare the original list, filtered list and displayed records. Predict what would disprove your hypothesis. If there is no new evidence, stop stacking changes. If several features broke, compare the same case on the current and last verified versions in comparable isolated environments. If the old one also fails, vary one dependency, setting, service or dataset at a time. Record failed attempts and ask for review when needed.

## Recovery is not one action

State what to keep, what to undo, who is affected, possible loss and how to return to the current snapshot. Wait for an authorized choice before overwriting, affecting others or exceeding scope.

- Code: isolate only known changes. For a discrete shared mistake, evaluate an additional reversing commit on a test copy. Dependencies, merges and conflicts require review. Avoid hard resets, bulk deletion and forced pushes.
- Deployment: check deployed versions, settings and compatibility. A local Git change does not roll back a running service.
- Data: check backup time, trial restoration, newer records and acceptable loss. Never overwrite new orders blindly. Consider a compatible forward repair.
- External actions: Git does not recall a message or payment. A timeout means unknown. Check receipts and confirm duplicate prevention in a simulated environment before any authorized retry.

Retest the original failure, whole journey, neighboring behaviors and data integrity. In the [handoff](../../assets/templates/en/HANDOFF.md), separately label copy creation, sample read-back, isolated test restore and authorized live recovery. Each needs its own evidence. Record remaining risks, owner and observation period. Without a reliable backup, recovery is not guaranteed.
