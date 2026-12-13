"""Preview or add missing project notes. Never read or replace existing notes."""

import os
from pathlib import Path
import stat
import subprocess
import sys

# The read-only modes must not create bytecode inside the skill folder.
sys.dont_write_bytecode = True

from git_context import git, worktree_root
from lesson_text import parser as make_parser, text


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
            raise ValueError(text("路徑含符號連結或重新解析點。請改用實體目錄。",
                            "A link or reparse point is in the path. Choose a real directory instead."))
        if not stat.S_ISDIR(info.st_mode):
            raise ValueError(text("請指定已存在的資料夾。",
                            "Choose an existing folder."))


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
        raise ValueError(text("無法查核 Git 紀錄。請確認已安裝 Git 且能讀取此儲存庫。",
                            "Could not check Git history. Check the Git installation and repository access.")) from None
    return {os.fsdecode(name).casefold() for name in names.split(b"\0") if name}


def ignored_note(directory: Path, root: Path | None, name: str) -> bool:
    if root is None:
        return False
    result = git(directory, "check-ignore", "--no-index", "-q", "--", name, check=False)
    if result.returncode in (0, 1):
        return result.returncode == 0
    raise ValueError(text("無法確認 Git 忽略規則，請先核對專案設定。",
                            "Could not check Git ignore rules. Review the project settings."))


def initialize(directory: Path, write: bool) -> None:
    check_directory(directory)
    templates = TEMPLATES / text(".", "en")
    check_directory(templates)
    directory_before = directory.lstat()
    try:
        root = worktree_root(directory)
    except subprocess.SubprocessError:
        raise ValueError(text("無法確認 Git 工作區，已停止寫入。",
                            "Could not confirm the Git worktree. Stopped before writing.")) from None
    tracked = tracked_notes(directory, root)
    existing: dict[str, list[Path]] = {}
    for item in directory.iterdir():
        existing.setdefault(item.name.casefold(), []).append(item)
    mode = text("補建缺檔", "Write missing notes") if write else text("預覽，不寫入", "Preview only")
    print(mode, directory)
    if root is not None:
        print(text("Git 根目錄", "Git root:"), root)
        if not directory.samefile(root):
            print(text("注意：指定的是子資料夾。只在這裡放筆記，請確認這是預定位置。",
                            "Note: selected a subfolder. Notes will go here only. Check the destination."))
    planned: list[tuple[Path, bytes, bool]] = []
    for name in NAMES:
        target = directory / name
        matches = existing.get(name.casefold(), [])
        if matches:
            if len(matches) != 1 or matches[0].name != name:
                print(text(f"保留　{name}（已有大小寫相近名稱，請確認沿用哪份）",
                           f"Keep {name}: similar name with different capitalization. Decide which to reuse."))
            else:
                kind = (text("符號連結或重新解析點", "link or reparse point") if is_link(matches[0].lstat())
                        else text("已有同名項目", "already exists"))
                print(text(f"保留　{name}（{kind}）", f"Keep {name}: {kind}."))
            continue
        if name.casefold() in tracked:
            print(text(f"保留　{name}（Git 有紀錄但檔案不在磁碟上，請核對刪除或改名）",
                       f"Keep {name}: tracked but absent on disk. Check for a deletion or rename."))
            continue
        source = templates / name
        info = source.lstat()
        if is_link(info) or not stat.S_ISREG(info.st_mode):
            raise ValueError(text(f"請檢查技能內的範本 {name}，需要一般檔案。",
                                  f"Check the skill template {name}. It must be a regular file."))
        if info.st_size > 65536:
            raise ValueError(text(f"範本 {name} 超出預期大小。", f"Template {name} is too large."))
        planned.append((target, source.read_bytes() if write else b"",
                        ignored_note(directory, root, name)))

    created: list[str] = []
    for target, data, ignored in planned:
        name = target.name
        notice = text("（Git 已忽略；僅存本機，請另行安排交接）",
                            " (ignored by Git; local only, arrange a separate handoff)") if ignored else ""
        if not write:
            print(text(f"可新增　{name}{notice}", f"Would add {name}{notice}"))
            continue
        try:
            check_directory(directory)
            if not os.path.samestat(directory_before, directory.lstat()):
                raise ValueError(text("筆記資料夾已改變，請重新預覽。",
                            "The notes folder changed. Preview again."))
            if any(p.name.casefold() == name.casefold() for p in directory.iterdir()):
                print(text(f"保留　{name}（預檢後出現同名或大小寫相近的項目）",
                           f"Keep {name}: an item with this or a similar name appeared after the preview."))
                continue
            with target.open("xb") as output:
                output.write(data)
        except FileExistsError:
            print(text(f"保留　{name}（已有同名項目）", f"Keep {name}: already exists."))
        except (OSError, ValueError):
            previous = text("、", ", ").join(created) or text("無", "none")
            print(text(f"未完成　{name}；本次已新增：{previous}。請核對該檔是否部分寫入。",
                       f"Could not finish {name}. Added: {previous}. Check for a partial file."), file=sys.stderr)
            raise
        else:
            created.append(name)
            print(text(f"已新增　{name}{notice}", f"Added {name}{notice}"))
    projected = {p.name for p, _, _ in planned} if not write else set(created)
    if "HANDOFF.md" in projected:
        missing = [
            name for name in ("PROJECT.md", "ARCHITECTURE.md")
            if name not in projected and not (directory / name).is_file()
        ]
        if missing:
            print(text("注意：新交接範本未找到連結所指的 " + "、".join(missing)
                       + "；若已改名或採用其他文件，請手動更新連結。",
                       "Missing handoff targets: " + ", ".join(missing) + ". Update the links if renamed."))


def main() -> int:
    parser = make_parser(
        "預覽專案紀錄範本。只補缺少的檔案，保留所有同名項目。",
        "Preview missing project notes. Existing notes are never replaced.",
    )
    parser.add_argument("directory", help=text("既有工作區或指定的筆記子資料夾；請先預覽並核對路徑",
                            "existing project or notes subfolder; preview the location first"))
    parser.add_argument("--write", action="store_true", help=text("在此目錄建立缺少的範本",
                            "create missing notes in this directory"))
    args = parser.parse_args()
    if not args.directory.strip():
        parser.error(text("請明確指定目錄。",
                            "Specify a directory."))
    directory = Path(args.directory).absolute()
    try:
        exists = directory.exists()
    except PermissionError:
        print(text("沒有新增檔案。無法存取指定資料夾。請確認你能開啟這個資料夾和上層資料夾，再不加 --write 預覽。",
                   "No files added. Check that you can open the folder and its parent folders, then preview without --write."),
              file=sys.stderr)
        return 1
    if not exists:
        print(text("沒有新增檔案。找不到指定的資料夾。先用檔案總管核對位置，再不加 --write 跑預覽。",
                            "No files added. Folder not found. Check the location and preview without --write."), file=sys.stderr)
        return 1
    try:
        initialize(directory, args.write)
    except FileNotFoundError as exc:
        if exc.filename == "git":
            detail = text("找不到 Git。先執行 git --version，確認版本後再預覽。",
                          "Git was not found. Run git --version before trying the preview again.")
        elif exc.filename and Path(exc.filename).is_relative_to(TEMPLATES):
            detail = text("請重新複製完整技能，包含 assets/templates 和 en 子資料夾，再預覽。",
                          "Copy the complete skill including assets/templates and its en folder, then preview again.")
        else:
            detail = text("請核對資料夾和現有檔案，再預覽。",
                          "Check the folder and existing files before trying the preview again.")
        print(text(f"已停止。{detail}", f"Stopped. {detail}"), file=sys.stderr)
        return 1
    except (OSError, ValueError) as exc:
        detail = str(exc) if isinstance(exc, ValueError) else text("無法讀取或建立檔案。",
                            "Could not read or create files. ")
        # A write may have finished some notes; do not assert the whole folder is unchanged.
        next_step = (text("核對上面列出的檔案，再不加 --write 跑預覽。",
                            "Check the files listed above and preview again without --write.") if args.write
                     else text("沒有新增檔案。先用檔案總管核對指定的資料夾。",
                            "No files added. Check the selected folder."))
        print(text(f"已停止。{detail}{next_step}", f"Stopped. {detail} {next_step}"), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
