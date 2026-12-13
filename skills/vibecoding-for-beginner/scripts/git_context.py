"""Read Git's worktree identity without treating every .git name as a repo."""
import os
from pathlib import Path
import subprocess


def git(root: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
    env.update(GIT_ALLOW_PROTOCOL="", GIT_NO_LAZY_FETCH="1",
               GIT_NO_REPLACE_OBJECTS="1", GIT_TERMINAL_PROMPT="0")
    return subprocess.run(
        ["git", "--no-optional-locks", "-c", "core.fsmonitor=false",
         "-C", str(root), *args], env=env, stdin=subprocess.DEVNULL,
        capture_output=True, check=check, timeout=10,
    )


def has_git_marker(directory: Path) -> bool:
    marker = directory / ".git"
    # A filesystem can expose an empty .git placeholder outside any repo.
    # Do not equate unreadable or nonempty metadata with a disposable directory.
    try:
        marker.lstat()
    except FileNotFoundError:
        return False
    return marker.is_symlink() or not marker.is_dir() or any(marker.iterdir())


def worktree_root(directory: Path) -> Path | None:
    if (directory / "HEAD").is_file() and (directory / "objects").is_dir() and (directory / "refs").is_dir():
        raise ValueError("此目錄是 Git 資料目錄，請指定專案工作區。")
    if not any(has_git_marker(path) for path in (directory, *directory.parents)):
        return None
    result = git(directory, "rev-parse", "--show-toplevel")
    root = Path(os.fsdecode(result.stdout.removesuffix(b"\n").removesuffix(b"\r"))).resolve(strict=True)
    if not directory.resolve().is_relative_to(root):
        raise ValueError("Git 回報的工作區不包含指定目錄，請核對位置。")
    # Git discovery may skip a broken marker and report a higher, healthy repo.
    for candidate in (directory, *directory.parents):
        if candidate.resolve() == root:
            break
        if has_git_marker(candidate):
            raise ValueError("指定目錄與 Git 根目錄間另有無法識別的 Git 資料，已停止。")
    return root if not directory.samefile(root) else directory
