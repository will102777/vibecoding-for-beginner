# Follow one fictional project

[繁體中文](../examples.md) · [Workflow](workflow.md)

The data, conversations and outcomes below are examples, not customer results.

## First conversation

**Learner:** “Make me an amazing app.”

**Coach:** “Tell me one thing you want this app to help with.”

Wait. Follow up one question at a time: “How would you know it helped?” Then “What must we keep as it is?” Stick to discussion while the audience, existing work, privacy limits, costs or deadlines are unclear.

The learner needs to demonstrate neighborly help next week. A single-device demo can switch between two fictional people. An invited pilot can verify synchronization but needs accounts, access checks and support. Recommend the demo unless two-device interaction is a requirement. Ask for that decision first.

**Scope:** One neighbor posts a request, another responds, they use a simulated contact button and the requester closes it. Empty titles fail. A different user cannot close it. No real messages. Before editing, verify the actual project baseline. Offer [Git practice](git-practice.md) or let the agent preserve the work; do not mark skipped practice as learned.

## Small change: a red button

For someone who already demonstrated version recovery and verified the baseline, show the blue and red versions side by side and wait for confirmation before editing. Check contrast, keyboard focus and a single submission. Check red does not conflict with warning conventions. A sample closeout:

- **Journey:** Post → Browse → Reply → Contact → Close. Only Post changed.
- **Difference:** Blue became red. Text, focus behavior, permissions and submission stayed the same.
- **Evidence:** One item appeared after one desktop keyboard submission. Phone untested. The color change can be undone independently.
- **Your turn:** Submit once on the phone and check that the text is legible and only one new item appears.

## “Also add search, private messages, points and matching”

Ask if the problem is finding a request or reaching its author. Keep search on already visible public titles. Private messaging changes storage, moderation and readers. Defer points until participation is measured. Test matching with fake data separately; external sharing and cost need authorization.

Assume search alone is chosen. CR-01 touches only list display; preserve all five fictional records. A and B have “cooking” in their titles. No private messages, backend or schema changes. Cost unknown.

| Check | Action | Expected | Simulated result |
| --- | --- | --- | --- |
| AC-01 | Open | A B C D E once each | Pass |
| AC-02 | Search cooking | A B only | Pass |
| AC-03 | Search absent word | Empty state | Pass |
| AC-04 | Clear | A B C D E once each | **Fail: A B only** |

Hold delivery. In an isolated copy compare original data, filtered data and rendered IDs after clearing. If the original shrank, check replacement of the source list. If only the filtered data shrank, check the remaining filter. If both contain five, check the display refresh. A result of C and D is still wrong, as are five rows with duplicate A. After an evidence-based repair, rerun all four checks plus Reply and Close. Stop if no new evidence appears.

**Example handoff:** “Demo, browse step. AC-01–03 passed; AC-04 failed. Reply and Close not retested. Learner recognized removed and added lines, but independent diagnosis is unverified. Missing branch, commit, ownership, readable backup and last working evidence. Next: inspect actual Git state without edits.” If deferred, record why and when to reconsider. Confirm the original main flow before delivery.

## Another test: simulated phone sign-in

Decide supported regions, format, expiry, retry limits, resend behavior and session duration before implementation. With fake messages only, test a valid number (one request), malformed input (none), immediately before / at / after expiry with independent test codes, duplicate submission of a used code, old vs. new code after resend, retry boundaries, refresh and log-out. Where policy is missing, mark it pending. Choose one case, connect it to a task, state the visible result, and test one existing behavior alongside it.
