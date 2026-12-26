# Project memory
Distinguish “what about three?” from adding a button and replacing the count. Only explicit replacement is supported. If no authorized snapshot exists, propose a text-only review. Never read or edit project state in prompt-only mode.

Run python scripts/vibecore.py resume SNAPSHOT from the skill directory. Check actual observations against the real workspace. Items in review need clarification and pending items require checks. over_character_budget uses active JSON characters (--limit), never platform tokens. Offer a batch review at replacement, handoff or high usage. Respect deferrals.

Preview with review SNAPSHOT --key ID --new TEXT. Explain before, after, indirect effects, expired evidence and protected constraints. Investigate missing edges and conflicts. Ask whether to archive the old requirement, separate from any permission to edit UI.

Only with confirmation of this change and destination, reread the latest source and use apply with the same arguments plus --confirm TOKEN --out NEWFILE. The digest detects changed input, it cannot prove consent. Single writer only. Resume from the new snapshot, keep the old one for comparison. This cannot remove platform messages, approve new artwork, verify product behavior or clear pending checks.

For a known task, run python scripts/vibecore.py focus SNAPSHOT --key ID --lang en first. It includes connected decisions, constraints, open checks, review items and prerequisites. omitted counts other items. Offer a batch review if over budget. Never silently trim constraints. With permission to create a first snapshot, follow the [example](../../assets/home.en.json) in a fresh file. Replace sample evidence with verified observations.

## Long-session handoff

Run `python -B scripts/vibecore.py compact SNAPSHOT --key buttons --limit 2000 --lang en` from the skill folder on the latest verified source. This read-only view retains all constraints, decisions, pending work, prerequisites and their observations. Unrelated requirements stay on disk. full_characters and characters measure compact JSON for active data and returned current respectively, excluding history, wrappers and formatting. They do not measure platform tokens.

- On review_due, offer one review of changes, dependent decisions and expiring evidence. Archive only explicit replacements. Defer or Continue grants no approval. Respect deferral until scope or requirements change.
- When evidence_indexed is true, evidence_counts only lists counts. Retrieve original evidence via focus and check the revision before acceptance. Resolve review_ids and keep actual observations distinct from goals. If over_character_budget persists, narrow scope without truncating safeguards.
- Example: “Target three buttons, observed one. Recheck colors and contrast. Keep the no-cost constraint. Archive the old one-button goal and checks in a new snapshot?” Apply only after consent to that exact proposal and path.

## Open decisions after replacement

Include unresolved choices in impact previews, simulated archives, saved copies and handoffs. Check each decision's source and scope even without a snapshot. Preserve explicit constraints. Separate prior observations and suggestions from approved new design decisions.

Example: the old single button had white text on blue. Only three buttons and no paid services were specified. Keep the cost constraint. List button roles and which inherit that style as open. Recheck contrast and clicks. Continue leaves a deferred review paused. Stop when the agreed check is done.
