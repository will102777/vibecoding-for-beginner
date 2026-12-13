"""Check only the disposable Git exercise in references/git-practice.md."""

from pathlib import Path
import subprocess
import sys

# The read-only modes must not create bytecode inside the skill folder.
sys.dont_write_bytecode = True

from git_context import check_git_available, git as run_git, worktree_root
from lesson_text import parser as make_parser, text


class Mismatch(Exception):
    """A learner-facing explanation without file contents or Git diagnostics."""


def git(root: Path, *args: str) -> bytes:
    return run_git(root, *args).stdout


def lesson_file(root: Path, revision: str, expected: str) -> bytes:
    # Check the whole tree before reading the blob. No other files belong here.
    tree = git(root, "ls-tree", "-lz", revision)
    meta, _, name = tree.partition(b"\t")
    if (
        name != b"practice.txt\0"
        or not meta.startswith(b"100644 blob ")
        or int(meta.split()[-1]) > 64
    ):
        raise Mismatch(text("每一版都應該只存一個小文字檔 practice.txt。先核對練習目錄與提交內容。",
                            "Each version should have one small file named practice.txt. Check the folder and saved versions."))
    data = git(root, "cat-file", "blob", f"{revision}:practice.txt")
    try:
        content = data.decode("utf-8-sig").replace("\r\n", "\n").removesuffix("\n")
    except UnicodeDecodeError:
        raise Mismatch(text("檔案不是 UTF-8 純文字。請保留原檔，下次練習選 UTF-8 純文字。",
                            "Keep the original file. Choose UTF-8 plain text in the next exercise.")) from None
    if content != expected:
        raise Mismatch(text(f"請用 git show {revision}:practice.txt 核對這一版的練習句子。",
                            f"Read git show {revision}:practice.txt and check the exact sentence and --lang choice."))
    return data


def check(root: Path) -> None:
    root = root.resolve(strict=True)
    dotgit = root / ".git"
    file = root / "practice.txt"
    if not dotgit.is_dir() or dotgit.is_symlink():
        raise Mismatch(text("請指定獨立練習庫的根目錄。它應在其他 Git 專案之外。",
                            "Choose your separate practice repository root, outside other projects."))
    if (dotgit / "shallow").exists() or not file.is_file() or file.is_symlink():
        raise Mismatch(text("需要完整的本機紀錄與純文字檔 practice.txt。顯示副檔名，確認不是 practice.txt.txt 或 RTF。",
                            "Use full local history and plain text. Show file extensions: practice.txt, not practice.txt.txt or RTF."))
    if {p.name for p in root.iterdir()} != {".git", "practice.txt"}:
        raise Mismatch(text("目錄中另有檔案。請先保留它們，確認是否選對練習庫。",
                            "Extra files found. Keep them and check you chose the right practice folder."))
    actual = worktree_root(root)
    if actual is None or not root.samefile(actual):
        raise Mismatch(text("Git 指向其他工作目錄，請重新核對路徑。",
                            "Git points to another working folder. Check the location."))

    if any(worktree_root(parent) is not None for parent in root.parents if (parent / ".git").exists()):
        raise Mismatch(text("請指定不在其他 Git 專案內的獨立練習庫。",
                            "Choose a separate practice folder outside other Git projects."))

    head = run_git(root, "rev-parse", "--verify", "--quiet", "HEAD", check=False)
    if head.returncode:
        raise Mismatch(text("還找不到可用的第一筆提交。請先看 git status，保留現有檔案。",
                            "No usable commit yet. Check git status first and keep existing files."))
    history = git(root, "rev-list", "--parents", "-4", "HEAD").splitlines()
    if [len(line.split()) for line in history] != [2, 2, 1]:
        raise Mismatch(text("練習需要依序三筆提交。請用 git log --oneline 核對，保留現有紀錄。",
                            "Expect exactly three linear commits. Check git log --oneline and keep existing history."))
    working = text("求助可以送出", "Help request sent")
    broken = text("求助無法送出", "Help request failed")
    first = lesson_file(root, "HEAD~2", working)
    lesson_file(root, "HEAD~1", broken)
    last = lesson_file(root, "HEAD", working)
    if first != last:
        raise Mismatch(text("最新版本還沒完整還原第一版，請比較 git diff HEAD~2 HEAD。",
                            "The first and last versions differ. Compare git diff HEAD~2 HEAD."))
    if (
        file.stat().st_size > 64
        or file.read_bytes().replace(b"\r\n", b"\n") != last.replace(b"\r\n", b"\n")
    ):
        raise Mismatch(text("工作檔與最新提交不同。請先保留改動並核對內容。",
                            "The current file differs from the latest commit. Preserve your changes before checking it."))
    if git(root, "status", "--porcelain=v1", "--ignored", "--untracked-files=all"):
        raise Mismatch(text("還有未提交或未追蹤的內容。請先保留並查看 git status --short --untracked-files=all --ignored。",
                            "Uncommitted or untracked work remains. Preserve it and check git status --short --untracked-files=all --ignored."))


def before_start(directory: Path) -> None:
    directory = directory.absolute()
    if not directory.is_dir():
        raise Mismatch(text("找不到練習資料夾。先用檔案總管開啟你剛建的資料夾，核對名稱。",
                            "Practice folder not found. Check the name in your file manager."))
    directory = directory.resolve(strict=True)
    if any(directory.iterdir()):
        raise Mismatch(text("這裡不是空的，什麼都不要刪。請在作品之外另建一個全新的空資料夾。",
                            "This folder is not empty. Keep everything. Make another empty folder outside your projects."))
    if worktree_root(directory) is not None:
        raise Mismatch(text("這個空資料夾還在真專案裡。請到作品之外另建一個新的空資料夾。",
                            "This empty folder is inside another project. Create a new folder outside it."))
    check_git_available()


def main() -> int:
    parser = make_parser("唯讀比對三次提交的 Git 練習結果。",
                         "Check the three practice commits without changing your work.")
    parser.add_argument("directory", help=text("自己建立的獨立練習庫根目錄",
                            "a separate practice folder you created"))
    parser.add_argument("--before-start", action="store_true",
                        help=text("唯讀確認第一步：目錄是空的、在專案外而且有 Git",
                            "check for an empty folder outside projects with Git available"))
    args = parser.parse_args()
    if not args.directory.strip():
        parser.error(text("請明確指定獨立練習庫根目錄。",
                            "Specify a separate practice folder."))
    try:
        directory = Path(args.directory)
        if args.before_start:
            before_start(directory)
            print(text("沒有改檔。這個資料夾是空的，沒有偵測到 Git 工作區，Git 可用。請自行核對終端機顯示的是專案外的這個資料夾，再到五步教案第 1 步。",
                            "No files changed. Empty folder; no Git worktree detected; Git is available. Check the path yourself; it must be outside your real project."))
            return 0
        check(directory)
    except Mismatch as exc:
        print(text("沒有改檔。", "No files changed. ") + str(exc), file=sys.stderr)
        return 1
    except FileNotFoundError as exc:
        if exc.filename == "git":
            print(text("沒有改檔。找不到 Git。先做模擬；日後想實作再從 git --version 檢查。",
                            "No files changed. Git not found. Try the simulation and check git --version later."), file=sys.stderr)
        else:
            print(text("沒有改檔。找不到練習資料夾。先用檔案總管核對名稱與位置。",
                            "No files changed. Practice folder not found. Check the name and location."), file=sys.stderr)
        return 1
    except (OSError, subprocess.SubprocessError, ValueError, RuntimeError):
        print(text("沒有改檔。無法核對。先在練習資料夾確認 git --version 有顯示版本。",
                            "No files changed. Could not verify. Check git --version in the practice folder first."), file=sys.stderr)
        return 1
    print(text("練習紀錄符合。請自己解釋第二筆改了什麼，以及第三筆為何能恢復內容。",
                            "Practice history matches. Explain what changed in version 2 and why version 3 restored it."))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
