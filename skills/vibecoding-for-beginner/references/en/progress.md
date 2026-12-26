# Global progress
Locate the work when someone feels lost, after each delivered change and at handoff. Skip for prompt-only mode. Compare the actual revision, tests and handoff. A record does not grant permission.

For a routine check with known records use `python -B scripts/progress.py ROADMAP --snapshot SNAPSHOT --lang en --brief`. It returns up to three lines. Stage and task status are separate. A verified task can belong to an open stage. With missing inputs, retain available leads without claiming completion. Use full JSON for diagnostics. Add any material risk or limit from direct observations. A pending review takes priority over stale proof. Continue cannot supply consent.

Run python -B scripts/progress.py ROADMAP --snapshot SNAPSHOT --lang en from the skill folder. Omit the snapshot if unavailable and label the result roadmap-only. See the [example](../../assets/roadmap.json). Reconcile current, priority, task revisions, evidence and outstanding checks each round. Update only authorized files. If unavailable, reconstruct from existing evidence manually without asking for a retelling.

- Share unique task IDs with the snapshot. Status is open, active, decision, blocked, review or done. A done record needs proof and verified_for matching revision. Increment revision on change. The helper cannot inspect evidence authenticity. Resolve unmatched open IDs first.
- Prefer one to three self-contained sentences in chat. Include location, evidence, material limits and the next step or stop. Keep comparisons in the log unless requested. Do not generate or require a dashboard for routine updates. Never derive percentages from stage numbers.
- Example: Booking confirmation passed. The screen showed the date and time. Next I’ll check whether a canceled slot can be booked again.
- Carry out authorized reversible work. Ask one concrete question only at a decision. Offer a manual fallback when blocked. Do not ask someone to repeat “continue”.

## Continue when a tool fails

Resume the agreed task. Try a different permitted read-only source if useful. Respect denials. Exit 2 means incomplete data. Treat evidence as a single-source lead. Check gap and action. If the helper cannot run, follow the same steps manually. Reconcile conflicting revisions first. Pause dependent writes and acceptance, complete independent checks and request only one redacted result if needed.

Example: clearing search should show IDs 7 and 9. If the test file is unreadable, check the isolated demo when available. Otherwise report “Expected 7 and 9. Actual unverified. Only the IDs shown after clearing are missing.” Compare existing results directly. Old tests cannot verify a new build. Continue never approves a preview, memory deletion or publication.

## Live dashboard

From the skill folder run `python -B scripts/dashboard.py ROADMAP --snapshot SNAPSHOT --live` for an authorized local workspace. Open the printed loopback URL privately. Stop with Ctrl+C. The page reads only the two specified JSON inputs, recomputes status and module details about every two seconds and keeps language and expanded sections. An error hides stale results until recovery. Serialize updates. There is no cross-file transaction.

Check tests and revisions before updating approved records. Changes alone never prove acceptance. No repository monitoring, approvals or publication. For an offline export replace --live with --out NEW.html using a fresh path.
