# Break down the experience before building

[繁體中文](../design-intake.md)

Show the user what they will see, do and decide before editing. Look at any supplied references and existing UI first; do not ask for facts already supplied. Scale the detail to the agreed first version.

## 1. Map the first useful journey and inventory each screen

Write who opens it, on what device, for what purpose and what success looks like. Walk from entry to exit. For each in-scope screen or scene, list as many visible pieces as reasonably possible.

| Layer | What to include when applicable |
| --- | --- |
| Screen or scene map | Entry, page order, navigation, return, help/settings, dialogs, exit and where success leads. Do not invent pages just to fill a list. |
| Visible elements | Headings, instructions, imagery, content fields, buttons, icons, search/filters, menus, toast/messages, progress, captions and HUD. Mark the main action and what is hidden by default. |
| Controls and usage | What a first-time user sees and does. Explain inputs, outcomes, feedback, touch/keyboard/mouse/controller if relevant, back/cancel/undo, and what is saved. |
| Alternative states | Empty, loading, error, permission denied, offline, repeated action and narrow layouts where relevant. Name the fallback shown to the user. |
| Style and point of view | Layout, color, typography, tone, sound/motion. For games, compare first-person, third-person, top-down or fixed view when relevant; they change visibility, controls and HUD. For video, consider narrator perspective, camera and captions. |
| Usability | Legibility, touch targets, keyboard focus, feedback that does not rely on color alone, and target device sizes. Name an observable check for the main action. |

Use **screen → visible elements → control/action → feedback or check**. A toy can fit in a line or two. A multi-screen experience gets a small map or list. Explicitly separate existing behavior, new items and things out of scope.

## 2. Ask about choices that change the result

Mark decisions **confirmed / suggested default / needs your choice / not applicable**. Give two or three plausible options per consequential decision. Show what changes on screen and in use, the effort or risk, and which option you recommend and why. When there is a relevant reference, explain the useful pattern rather than copying the whole product.

Ask at most three decision-changing questions per turn. For low-risk details use an existing preference or a stated reversible default. Repeat back any choice the user delegates to you, with your reason. Do not silently decide an unresolved, high-impact design direction.

## 3. Read back the version and its checks before building

Summarize the first journey, selected style or perspective, key controls, what is out and the acceptance checks. Build the affected design after choices are confirmed or delegated. While waiting, inspect read-only or sketch without editing real files. When a request changes, reopen only the affected screens, decisions and checks.

**Example: phone maze.** Start screen: title, Play, Help. Play: maze, character, controls, exit, Pause. Finish: success message and Play Again. No account, leaderboard or save. Compare top-down (easier navigation on touch), first-person (more immersion, harder look controls), and third-person (visible character, walls can obstruct the camera). Recommend top-down to test the maze first. Ask about view, controls and style; state minor defaults. Check that walls block movement, only reaching the exit finishes the game, and replay restarts it.
