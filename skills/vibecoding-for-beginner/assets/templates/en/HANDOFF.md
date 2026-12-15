# Handoff

Date, version, stage and last verified stage: ___. Journey: ___ → **here** → ___.
Handoff card: feature ___; changed ___; unchanged ___; tested by ___, result ___, untested ___; recovery location ___ (or unverified).

If unfinished: ___ does ___. If complete: stop here; no extra changes. Paste next time: “Open ___, confirm the current version, and run only an outstanding agreed check. If done, stop without edits.” Open a new scope for new changes.

## Before resuming

Read [scope](PROJECT.md) and [architecture](ARCHITECTURE.md). Record confirmed, assumed, pending and forbidden actions. Use relative paths, roles and redacted evidence.

- Actual environment, repo root, branch, commit and documentation gaps: ___.
- Staged, unstaged, untracked and separately saved work: who owns it, where is the copy and can it be read?
- Last verified journey, version, environment, date, actions and result: ___. Include the working-tree differences or build ID if needed: a matching commit alone does not prove the same build. Current retest: not run.
- For a visible change, record the proposed image or ID, exact confirmed scope, and affected baseline. Compare all three before applying; if they no longer match, show a new preview. This note is not new authorization.
- Data dependencies and backwards compatibility: ___. Authorization for each external action (scope, destination, expiry, latest limits): ___.

| Recovery stage | Date, environment, contents and evidence | Status |
| --- | --- | --- |
| Preservation copy | ___ | Unverified |
| Sample read-back | ___ | Unverified |
| Isolated test restore | ___ | Unverified |
| Authorized live recovery and retest | ___ | Not run |

## Task T-01

Requirement, related change, dependencies and entry criteria: ___. Before / intended / actual change: ___. Kept unchanged: ___. Diff location: ___. Preserve current work, stop, recover code and handle data separately: ___.

| Check | Action | Expected | Actual evidence | Pass, fail, blocked or not run | Missing coverage and smallest retest |
| --- | --- | --- | --- | --- | --- |
| AC-01 | ___ | ___ | ___ | Not run | ___ |

If stuck: minimal reproduction, expected vs. actual, redacted error, changes since last good state, evidence for and against each hypothesis, attempts, stop condition, reversal, remaining risks and observation time.

## Learner and maintenance

Record locating, saving, comparing, undoing, verifying and testing the whole journey separately. For each: not taught / demonstrated / guided / independent; observed or reported evidence; next learner action.

Environment, dependencies, settings by name only, startup and shutdown, clean rerun: ___. Limits, cost and handoff choice: ___. Owner, backup owner, frequency, healthy result, first response and escalation: ___. Tolerable downtime and data loss, last drill and next review: ___.
