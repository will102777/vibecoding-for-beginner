# Git recovery for beginners: rescue one broken line

[繁體中文](../git-practice.md) · [English coaching guide](quick-start.md)

Prefer clicking to typing? Follow the [five VS Code steps](git-vscode.md) for equivalent practice.

Use only your own disposable practice folder. Git will keep the mistaken change in history and add a new one that reverses it. Git does not save notes you never put in a commit or undo changes to external data.

**Phone or no Git?** Imagine you find homework in a folder meant for practice. Should you delete it to make space?

<details>
<summary>Check your answer</summary>

No. Keep the homework. Create a separate empty folder instead. The rest of this guide needs a computer. A paper exercise is not evidence that you can use Git yet.

</details>

**Coaching someone?** Give one action at a time. Wait for them to report the result. Acknowledge what they got right, offer a single hint when stuck, and accept equivalent evidence from other tools.

## 1. Find a safe folder

In Documents, outside any project and outside the downloaded package, create a **new empty** folder named `git-practice`. If it already exists, use another name. Do not install the skill there. Open a terminal, a window for typing instructions to your computer.

- **Windows:** In File Explorer turn on View → Show → Hidden items and File name extensions. Open the new folder. Press Alt + D, type `powershell` in the address bar and press Enter. Type `Get-Location`, then `Get-ChildItem -Force`.
- **Mac:** In Finder choose View → Show Path Bar, Control-click the new folder on that bar and choose Open in Terminal. Type `pwd`, then `ls -A`.
- **Linux:** Right-click inside the folder → Open in Terminal. Type `pwd`, then `ls -A`. On Mac or Linux without that menu, open Terminal, type `cd` and a space, drag the folder in and press Enter before checking the path.

Check the full location. The second command should list nothing. If you find hidden files, keep them and choose another empty folder. Run one line at a time; stop whenever a result differs.

```sh
git --version
```

Expect `git version` and a number. If Git is missing, stop here. Use the paper exercise until you can install Git with permission.

```sh
git rev-parse --show-toplevel
```

**Only here**, expect `not a git repository`. Another path or error? Stop. If this is your new empty folder outside any repository, run:

```sh
git init
git status
```

Expect no commits and no project files. Show where you are and how many commits are in the folder. If there are existing files or commits, preserve them and start elsewhere.

## 2. Save a working version

In that new repository only, choose a fictional identity so you do not record your real email.

```sh
git config --local user.name "Practice"
git config --local user.email "practice@example.invalid"
```

In a plain text editor, create `practice.txt` in the folder. Type exactly one line: **Help request sent**. Save as UTF-8, without quotes or punctuation. In Windows Notepad use Save As → All files. In Mac TextEdit use Format → Make Plain Text first. Do not proceed with a doubled .txt or .rtf extension.

```sh
git status --short --untracked-files=all --ignored
```

Expect only `?? practice.txt`, meaning Git does not track it yet. Select the file and read exactly what the next version would contain:

```sh
git add -- practice.txt
git --no-pager diff --cached
```

The saved file is in your working folder. The selected snapshot is called the **staged** change. If you see `(END)` in a Git viewer, press `q` to leave it. Only one file and the right sentence? Record the version:

```sh
git commit -m "Save working request"
```

## 3. Make and inspect one mistake

Replace the line in the same file with **Help request failed**. Save it.

```sh
git --no-pager diff -- practice.txt
```

Read the old line after minus and the new line after plus. No difference? Check the save, folder, filename and whether it is already staged. Do not repeat the whole sequence.

```sh
git add -- practice.txt
git --no-pager diff --cached
```

Only your intended change? Record the second version:

```sh
git commit -m "Break request in practice"
```

## 4. Identify the commit to undo

```sh
git rev-parse --show-toplevel
git --no-pager log -2 --oneline
git --no-pager show HEAD~1:practice.txt
git status --short --untracked-files=all --ignored
```

The first path must be your practice folder. The newest commit (HEAD) should be your deliberate mistake. The previous one (HEAD~1) should read “Help request sent”. The last command should print nothing. Say what you expect to see after undoing the change.

**Only in this disposable folder, with all those checks true, no unsaved work and no one else’s changes**, add a new commit reversing the last one. Stop if anything conflicts.

```sh
git revert --no-edit HEAD
```

## 5. Prove the line came back

Reopen `practice.txt` from disk. Do not overwrite it with a stale editor window. Read “Help request sent”, then verify:

```sh
git --no-pager log -3 --oneline
git status --short --untracked-files=all --ignored
git --no-pager diff HEAD~2 HEAD -- practice.txt
```

Expect three commits, then two silent commands. Why is the mistake still in history? Why does the sentence now match version one?

**Optional check.** In a separate terminal from the downloaded repository root, with Git and Python 3.10+, use your actual trusted practice path:

```sh
python skills/vibecoding-for-beginner/scripts/check_practice.py --lang en "../git-practice"
```

If only the skill folder was copied, run `python scripts/check_practice.py --lang en "PATH-TO-PRACTICE"` from that skill directory with your actual full path instead. Use `python3` or `py` if needed. Before step 1's `git init`, use the same command with `--before-start` to check the folder. The [checker](../../scripts/check_practice.py) only compares the exact sample, the three saved versions and a clean working folder containing just `.git` and `practice.txt`. Keep extra notes; use manual checks rather than deleting them. The checker does not know who did the work, which command produced it, or whether the learner understands it.

Watching someone else is a demonstration. Following this page is guided practice. In a different new folder, independently restore another sentence, check the reopened file and explain the change before claiming independent recovery.

## Before real edits

- New project: identify the root and keep secrets, real data and generated files out of the first snapshot. Record only agreed files. This is a starting point, not a passing feature.
- Existing Git project: confirm branch, current commit, staged and unstaged changes, untracked files, their owners and the last verified working version. Preserve work separately.
- No Git yet: make and read back a separate copy before adding version control. Label the initial snapshot unverified.
- Broken main journey: follow the [recovery guide](recovery.md) first. Reproduce only in isolation. Defer features.

Record the five skills, observed or reported evidence, actual project baseline and protection of current work in the [handoff](../../assets/templates/en/HANDOFF.md). Redact private locations, names and credentials.
