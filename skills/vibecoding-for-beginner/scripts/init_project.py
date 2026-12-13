"""Preview or add missing project notes. Never read or replace existing notes."""

import argparse
import os
from pathlib import Path
import stat
import subprocess
import sys


TEMPLATES = Path(__file__).resolve().parents[1] / "assets" / "templates"
NAMES = ("PROJECT.md", "ARCHITECTURE.md", "HANDOFF.md")


def is_link(info: os.stat_result) -> bool:
    # On Windows a directory junction can redirect writes like a symlink.
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


def check_directory(directory: Path) -> None:
    # Check the original path components before following any links.
    for path in (*reversed(directory.parents), directory):
        info = path.lstat()
        if is_link(info):
            raise ValueError("路徑含符號連結或重新解析點。請改用實體目錄。")
        if not stat.S_ISDIR(info.st_mode):
            raise ValueError("請指定已存在的資料夾。")


def tracked_notes(directory: Path) -> set[str]:
    """Preserve absent paths recorded in either the index or the current commit."""
    if not any(os.path.lexists(p / ".git") for p in (directory, *directory.parents)):
        return set()
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
    env.update(GIT_ALLOW_PROTOCOL="", GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0")

    def git(*args: str, check: bool = True) -> subprocess.CompletedProcess:
        return subprocess.run(
            ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-C", str(directory), *args],
            env=env, capture_output=True, stdin=subprocess.DEVNULL, timeout=10, check=check,
        )

    try:
        paths = [f":(icase,literal){name}" for name in NAMES]
        head = git("rev-parse", "--verify", "--quiet", "HEAD", check=False)
        if head.returncode not in (0, 1):  # An unborn branch has no HEAD yet.
            head.check_returncode()
        include_head = ["--with-tree=HEAD"] if head.returncode == 0 else []
        names = git("ls-files", "--cached", "-z", *include_head, "--", *paths).stdout
    except (OSError, subprocess.SubprocessError):
        raise ValueError("無法查核 Git 紀錄。請確認已安裝 Git 且能讀取此儲存庫。") from None
    return {os.fsdecode(name).casefold() for name in names.split(b"\0") if name}


def initialize(directory: Path, write: bool) -> None:
    check_directory(directory)
    check_directory(TEMPLATES)
    tracked = tracked_notes(directory)
    print(f"{'補建缺檔' if write else '預覽，不寫入'}　{directory}")
    for name in NAMES:
        target = directory / name
        try:
            info = target.lstat()
        except FileNotFoundError:
            pass
        else:
            kind = "符號連結或重新解析點" if is_link(info) else "已有同名項目"
            print(f"保留　{name}（{kind}）")
            continue

        if name.casefold() in tracked:
            print(f"保留　{name}（Git 有紀錄但檔案不在磁碟上，請核對刪除或改名）")
            continue

        source = TEMPLATES / name
        info = source.lstat()
        if is_link(info) or not stat.S_ISREG(info.st_mode):
            raise ValueError(f"請檢查技能內的範本 {name}，需要一般檔案。")
        if not write:
            print(f"可新增　{name}")
            continue

        data = source.read_bytes()
        try:
            # Exclusive creation also protects a file created after the preview.
            with target.open("xb") as output:
                output.write(data)
        except FileExistsError:
            print(f"保留　{name}（已有同名項目）")
        else:
            print(f"已新增　{name}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="預覽專案紀錄範本。只補缺少的檔案，保留所有同名項目。",
        allow_abbrev=False,
    )
    parser.add_argument("directory", help="既有專案根目錄，請先確認位置")
    parser.add_argument("--write", action="store_true", help="在此目錄建立缺少的範本")
    args = parser.parse_args()
    if not args.directory.strip():
        parser.error("請明確指定目錄。")
    try:
        initialize(Path(args.directory).absolute(), args.write)
    except (OSError, ValueError) as exc:
        print(f"已停止。請檢查目錄、權限及已列出的檔案。{exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
