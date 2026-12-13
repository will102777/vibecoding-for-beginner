"""Preview or add missing project notes. Never read or replace existing notes."""

import argparse
import os
from pathlib import Path
import stat
import subprocess
import sys

# The read-only modes must not create bytecode inside the skill folder.
sys.dont_write_bytecode = True

from git_context import git, worktree_root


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


def tracked_notes(directory: Path, root: Path | None) -> set[str]:
    """Preserve absent paths recorded in either the index or the current commit."""
    if root is None:
        return set()
    try:
        paths = [f":(icase,literal){name}" for name in NAMES]
        head = git(directory, "rev-parse", "--verify", "--quiet", "HEAD", check=False)
        if head.returncode not in (0, 1):  # An unborn branch has no HEAD yet.
            head.check_returncode()
        include_head = ["--with-tree=HEAD"] if head.returncode == 0 else []
        names = git(directory, "ls-files", "--cached", "-z", *include_head, "--", *paths).stdout
    except (OSError, subprocess.SubprocessError):
        raise ValueError("無法查核 Git 紀錄。請確認已安裝 Git 且能讀取此儲存庫。") from None
    return {os.fsdecode(name).casefold() for name in names.split(b"\0") if name}


def ignored_note(directory: Path, root: Path | None, name: str) -> bool:
    if root is None:
        return False
    result = git(directory, "check-ignore", "--no-index", "-q", "--", name, check=False)
    if result.returncode in (0, 1):
        return result.returncode == 0
    raise ValueError("無法確認 Git 忽略規則，請先核對專案設定。")


def initialize(directory: Path, write: bool) -> None:
    check_directory(directory)
    check_directory(TEMPLATES)
    directory_before = directory.lstat()
    try:
        root = worktree_root(directory)
    except subprocess.SubprocessError:
        raise ValueError("無法確認 Git 工作區，已停止寫入。") from None
    tracked = tracked_notes(directory, root)
    existing: dict[str, list[Path]] = {}
    for item in directory.iterdir():
        existing.setdefault(item.name.casefold(), []).append(item)
    print(f"{'補建缺檔' if write else '預覽，不寫入'}　{directory}")
    if root is not None:
        print(f"Git 根目錄　{root}")
        if not directory.samefile(root):
            print("注意：指定的是子資料夾。只在這裡放筆記，請確認這是預定位置。")
    planned: list[tuple[Path, bytes, bool]] = []
    for name in NAMES:
        target = directory / name
        matches = existing.get(name.casefold(), [])
        if matches:
            if len(matches) != 1 or matches[0].name != name:
                print(f"保留　{name}（已有大小寫相近名稱，請確認沿用哪份）")
            else:
                kind = "符號連結或重新解析點" if is_link(matches[0].lstat()) else "已有同名項目"
                print(f"保留　{name}（{kind}）")
            continue
        if name.casefold() in tracked:
            print(f"保留　{name}（Git 有紀錄但檔案不在磁碟上，請核對刪除或改名）")
            continue
        source = TEMPLATES / name
        info = source.lstat()
        if is_link(info) or not stat.S_ISREG(info.st_mode):
            raise ValueError(f"請檢查技能內的範本 {name}，需要一般檔案。")
        if info.st_size > 65536:
            raise ValueError(f"範本 {name} 超出預期大小。")
        planned.append((target, source.read_bytes() if write else b"",
                        ignored_note(directory, root, name)))

    created: list[str] = []
    for target, data, ignored in planned:
        name = target.name
        notice = "（Git 已忽略；僅存本機，請另行安排交接）" if ignored else ""
        if not write:
            print(f"可新增　{name}{notice}")
            continue
        try:
            check_directory(directory)
            if not os.path.samestat(directory_before, directory.lstat()):
                raise ValueError("筆記資料夾已改變，請重新預覽。")
            if any(p.name.casefold() == name.casefold() for p in directory.iterdir()):
                print(f"保留　{name}（預檢後出現同名或大小寫相近的項目）")
                continue
            with target.open("xb") as output:
                output.write(data)
        except FileExistsError:
            print(f"保留　{name}（已有同名項目）")
        except (OSError, ValueError):
            previous = "、".join(created) or "無"
            print(f"未完成　{name}；本次已新增：{previous}。請核對該檔是否部分寫入。", file=sys.stderr)
            raise
        else:
            created.append(name)
            print(f"已新增　{name}{notice}")
    projected = {p.name for p, _, _ in planned} if not write else set(created)
    if "HANDOFF.md" in projected:
        missing = [
            name for name in ("PROJECT.md", "ARCHITECTURE.md")
            if name not in projected and not (directory / name).is_file()
        ]
        if missing:
            print("注意：新交接範本未找到連結所指的 " + "、".join(missing)
                  + "；若已改名或採用其他文件，請手動更新連結。")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="預覽專案紀錄範本。只補缺少的檔案，保留所有同名項目。",
        allow_abbrev=False,
    )
    parser.add_argument("directory", help="既有工作區或指定的筆記子資料夾；請先預覽並核對路徑")
    parser.add_argument("--write", action="store_true", help="在此目錄建立缺少的範本")
    args = parser.parse_args()
    if not args.directory.strip():
        parser.error("請明確指定目錄。")
    directory = Path(args.directory).absolute()
    if not directory.exists():
        print("沒有新增檔案。找不到指定的資料夾。先用檔案總管核對位置，再不加 --write 跑預覽。", file=sys.stderr)
        return 1
    try:
        initialize(directory, args.write)
    except (OSError, ValueError) as exc:
        detail = str(exc) if isinstance(exc, ValueError) else "無法讀取或建立檔案。"
        # A write may have finished some notes; do not assert the whole folder is unchanged.
        next_step = ("核對上面列出的檔案，再不加 --write 跑預覽。" if args.write
                     else "沒有新增檔案。先用檔案總管核對指定的資料夾。")
        print(f"已停止。{detail}{next_step}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
