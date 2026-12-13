"""Check only the disposable Git exercise in references/git-practice.md."""

import argparse
import os
from pathlib import Path
import subprocess
import sys


class Mismatch(Exception):
    """A learner-facing explanation without file contents or Git diagnostics."""


def git(root: Path, *args: str) -> bytes:
    # Ignore inherited repository pointers, tracing and command-line config.
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
    env.update(GIT_ALLOW_PROTOCOL="", GIT_NO_LAZY_FETCH="1", GIT_NO_REPLACE_OBJECTS="1")
    return subprocess.run(
        ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-C", str(root), *args],
        env=env,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        check=True,
        timeout=10,
    ).stdout


def lesson_file(root: Path, revision: str, expected: str) -> bytes:
    # Check the whole tree before reading the blob. No other files belong here.
    tree = git(root, "ls-tree", "-lz", revision)
    meta, _, name = tree.partition(b"\t")
    if (
        name != b"practice.txt\0"
        or not meta.startswith(b"100644 blob ")
        or int(meta.split()[-1]) > 64
    ):
        raise Mismatch("每一版都應該只存一個小文字檔 practice.txt。先核對練習目錄與提交內容。")
    data = git(root, "cat-file", "blob", f"{revision}:practice.txt")
    text = data.decode("utf-8-sig").replace("\r\n", "\n").removesuffix("\n")
    if text != expected:
        raise Mismatch(f"請用 git show {revision}:practice.txt 核對這一版的練習句子。")
    return data


def check(root: Path) -> None:
    root = root.resolve(strict=True)
    dotgit = root / ".git"
    file = root / "practice.txt"
    nested = any((p / ".git").exists() for p in root.parents)
    if not dotgit.is_dir() or dotgit.is_symlink() or nested:
        raise Mismatch("請指定獨立練習庫的根目錄。它應在其他 Git 專案之外。")
    if (dotgit / "shallow").exists() or not file.is_file() or file.is_symlink():
        raise Mismatch("需要完整的本機練習紀錄與一般檔案 practice.txt。")
    if {p.name for p in root.iterdir()} != {".git", "practice.txt"}:
        raise Mismatch("目錄中另有檔案。請先保留它們，確認是否選對練習庫。")
    actual = os.fsdecode(git(root, "rev-parse", "--show-toplevel").rstrip(b"\r\n"))
    if not root.samefile(actual):
        raise Mismatch("Git 指向其他工作目錄，請重新核對路徑。")

    history = git(root, "rev-list", "--parents", "-4", "HEAD").splitlines()
    if [len(line.split()) for line in history] != [2, 2, 1]:
        raise Mismatch("練習需要依序三筆提交。請用 git log --oneline 核對，保留現有紀錄。")
    first = lesson_file(root, "HEAD~2", "求助可以送出")
    lesson_file(root, "HEAD~1", "求助無法送出")
    last = lesson_file(root, "HEAD", "求助可以送出")
    if first != last:
        raise Mismatch("最新版本還沒完整還原第一版，請比較 git diff HEAD~2 HEAD。")
    if (
        file.stat().st_size > 64
        or file.read_bytes().replace(b"\r\n", b"\n") != last.replace(b"\r\n", b"\n")
    ):
        raise Mismatch("工作檔與最新提交不同。請先保留改動並核對內容。")
    if git(root, "status", "--porcelain=v1", "--ignored", "--untracked-files=all"):
        raise Mismatch("還有未提交或未追蹤的內容。請先保留並查看 git status --short。")


def main() -> int:
    parser = argparse.ArgumentParser(description="唯讀比對三次提交的 Git 練習結果。")
    parser.add_argument("directory", help="自己建立的獨立練習庫根目錄")
    args = parser.parse_args()
    if not args.directory.strip():
        parser.error("請明確指定獨立練習庫根目錄。")
    try:
        check(Path(args.directory))
    except Mismatch as exc:
        print(exc, file=sys.stderr)
        return 1
    except (OSError, subprocess.SubprocessError, ValueError, RuntimeError):
        print("無法核對。請檢查目錄、Git、提交紀錄與 UTF-8 編碼。", file=sys.stderr)
        return 1
    print("練習紀錄符合。請自己解釋第二筆改了什麼，以及第三筆為何能恢復內容。")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
