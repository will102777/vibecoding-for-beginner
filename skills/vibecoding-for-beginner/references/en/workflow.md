# From one idea to observable proof

[繁體中文](../workflow.md) · [Examples](examples.md)

Start with: “When ___ happens, ___ can ___ and see ___.” If uncertain, compare ways to solve the same problem. A local demo with fictional users can show a journey, not synchronization. An invited pilot needs accounts, shared state, access tests and support. A public service also needs privacy, abuse handling, budget and ongoing ownership. Recommend one course and name what would change it.

For new or changed screens, first use [design intake](design-intake.md) to inventory visible elements and agree on controls, usage, style and perspective before implementation.

## Find the next missing piece

Use only the row that matters now. Reuse prior evidence only if its assumptions still hold. Show a proposal image for each visible change, including copy, before applying it; wait for approval of that version. Label mockups separately from captured outputs and do not use a mockup as validation. Right before applying, match approval to the image, exact scope, and affected baseline. If any changed, preserve the current work, show a new preview, and ask again. Preserve unrelated edits without restarting the approval. Do not create backup artifacts inside the project tree without explicit approval of the extra path. Use a verified recovery point or authorized separate location, or pause the affected edit.

| Stage | Coach checks | Learner shows |
| --- | --- | --- |
| 00 Inventory | Entry, current state and unsaved work | What must not be lost |
| 01 Explore | Compare approaches | One person and one result |
| 02 Scope | Main path, exceptions, omissions and acceptance | A failure and a non-goal |
| 03 Versions | Recoverable baseline and backup; Git lesson optional | Can opt to do it or review verified agent preservation |
| 04 Structure | Trace one data item and tradeoffs | Input, storage, display, allowed readers |
| 05 Tasks | Order small testable units | First visible outcome and how to test |
| 06 Implement | Preview, narrow change and diff | One change and one thing left intact |
| 07 Verify | Main, error and regression checks | May try one success and one failure, or let the agent test and identify who ran what |
| 08 Deliver | Start, stop, preserve, restore and deploy if needed | A clean rerun |
| 09 Maintain | Owner, cadence, incident plan and next request | A rehearsal and next starting point |

## Add checks for each risk

- Static demo: test the main path, target screen, an empty/error state and another size.
- Local tool: try a copy, predict the write surface and restore a test file.
- Shared data: document roles, storage, interfaces and backups. With fictional users A and B, A→A and B→B must work; A→B and B→A must fail for restricted records. Refusing everyone is still broken. Define write checks separately.
- AI or external service: agree on sources, read/write scope, cost cap, timeout, retries and manual takeover. Simulate an empty result and timeout without making duplicate requests.
- Public, sensitive, charged or irreversible actions: obtain explicit authority. Arrange extra review, isolated rehearsal, monitoring, stop criteria and separate recovery plans for software and data.

## Follow the evidence

Keep confirmed decisions separate from guesses and open questions. Reuse existing conventions. Before adding a dependency compare maturity, docs, examples, cost, future maintenance and removal. In an architecture decision record (ADR), keep the alternatives, evidence, costs and revisit condition.

Connect each change request (CR) to a goal, impact, deferred work, cost or unknowns, a task (T) and its acceptance check (AC). Identify files allowed to change, forbidden areas, existing behavior, dependencies and recovery points. Compare initial and current `git status --short --untracked-files=all`, `git diff`, `git diff --cached` and any commits since the baseline. Inspect untracked files separately; stop to establish ownership of unexpected changes.

For each acceptance check record task, action, expected and actual results, evidence, status (pass / fail / not run / blocked) and missing coverage. Check actual IDs, uniqueness and order where promised. Include a prior working behavior. A passing unit test cannot stand in for the whole journey.

For a major change report the journey and current step, previous/proposed/actual behavior, impact and invariants, tested and unverified outcomes, recovery point and limits, one concept with its reason, and one next action with owner and expected evidence only if work remains. Otherwise mark the slice done and stop. Link the [scope](../../assets/templates/en/PROJECT.md), [architecture](../../assets/templates/en/ARCHITECTURE.md) and [handoff](../../assets/templates/en/HANDOFF.md).
