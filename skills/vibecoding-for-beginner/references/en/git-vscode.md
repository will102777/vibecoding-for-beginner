# Fix one broken line from VS Code, without typing commands

[繁體中文](../git-vscode.md) · [Terminal version](git-practice.md) · [VS Code official quickstart](https://code.visualstudio.com/docs/sourcecontrol/quickstart)

Git must still be installed. Work in a new empty practice folder outside every project and the download. Stop if you see any existing files, another repository, or unsaved work. Never use Discard Changes in this lab. Give the learner one observed win and the number of steps left after each milestone.

| Terminal action | VS Code click |
| --- | --- |
| `git init`, `git status` | **Source Control** (branch icon) → **Initialize Repository**; check **Changes** |
| `git diff`, `git add` | Click the file in **Changes** → **+** on that file → inspect it in **Staged Changes** |
| `git commit`, `git log` | Enter a message → **Commit**; inspect **Source Control Graph** |
| Recovery effect of `git revert` | Read the good version, copy it back, then **Commit**; history survives, but this is not the same command |

1. **Open the right folder.** Create an empty `git-practice` folder in File Explorer or Finder. Use a fresh name if that one exists. Check hidden files in the file manager. In VS Code, use **File → Open Folder…** on the folder itself. Confirm its name in Explorer, then open **Source Control**. Only select **Initialize Repository** if it shows no other repository. If Git is missing, install it and restart VS Code or do the offline simulation without claiming real Git practice.
2. **Save the good version.** Create `practice.txt` in VS Code Explorer and save one line: **Help request sent**. Do not add punctuation or quotation marks. Click **+** next to that file in **Changes**. Click it again under **Staged Changes** to verify that only the intended line is included. Enter “Save working version” and choose plain **Commit**, not Sync, Push or Publish. If Git requests an identity, stop; do not enter real details or change global settings. Ask the coach to set a fictional local identity for this practice repository, or use step 2 of the [terminal guide](git-practice.md) without restarting initialization.
3. **Read the broken change.** Change the line to **Help request failed** and save. Click the file under **Changes** to see the before and after. If nothing shows, check that you saved and that the change isn't already staged. Say what went wrong, stage just that file, and commit with “Simulate broken change”. There should be two commits. **− / Unstage** keeps edits; **Discard** loses them.
4. **Bring back the good line.** Ensure there are no other changes. In **Source Control Graph**, open the earlier of the two commits and click `practice.txt` to read the line added then. If the graph is hidden, look under the Source Control **… → Views** menu; labels can vary by version. Name the wrong commit and predict the restored line. Close the old diff and open the current file from Explorer. Copy back the good line and save. Check the diff, stage only that file and commit “Restore working version”. This makes a third commit; it does not erase history or require Reset or Discard. If you cannot see the correct older content, stop rather than guessing.
5. **Reopen and prove it.** Close and reopen `practice.txt` from Explorer. Confirm **Help request sent**, an empty Changes/Staged Changes view and all three commits in the graph. Explain why the second commit remains even though the line is fixed. Following the guide counts as “guided.” Repeat with a different line in a new empty practice repository to demonstrate independent recovery. Always check the real project's own baseline separately.

> “You found the exact word that broke the feature: step 3 of 5 done. Two steps left. For now, just open the earlier commit and find the original line.”
