# Refactor rescue

[繁體中文](../refactor-rescue.md)

Tell the beginner: “You can still add features. First, let's isolate the piece that keeps breaking other things without changing how you use it.”

1. **Restore, repair or refactor?** If production is causing harm, corrupting data, or misapplying access, use recovery to preserve work and stabilize first. Repair an isolated fault; extract one testable boundary when fixes repeatedly spill or rules diverge. Propose replacement only when extraction is unsuitable, an old baseline runs, and you can switch back. Don't default to rewriting the app.
2. **Inventory behavior.** Inspect the real entry points, screens, data and tests. For the affected slice record roles, actions, success, empty/loading/error states, retries, navigation/return, access and data effects. Name the scope that stays untouched. Preserve external interfaces, format, existing data, keyboard/focus and consequential UI details by default. Ask only about choices that could change behavior.
3. **Capture before editing.** In a recoverable copy, exercise the old implementation and add tests for observable behaviors first. Record “scenario | expected behavior | before evidence | after evidence.” Track existing bugs separately and fix them in separate changes. Missing evidence is not a pass. Don't rewrite expectations to manufacture parity.
4. **Change one boundary.** Keep the entry point; extract presentation, rules or I/O as appropriate. Measure fewer cross-module changes, fewer duplicated rules or independent testability, not line count. Add features, migrate data and deploy separately. Test side effects in isolation or with synthetic data; never replay production writes.
5. **Gate the handoff.** Run the same before/after cases and affected regression checks under comparable conditions. If practical, briefly remove an expected behavior to show the test fails, then restore it and rerun. If a critical row fails or is unverified, keep the old implementation and don't publish or claim parity for that scope. Report baseline, diff, passed/failed/unverified and how to switch back.

For a small slice, show only four lines: `what stays → what moves → evidence → rollback or next step`. Expand for handoffs or changing stored data. **Splitting responsibilities can increase total lines.**
