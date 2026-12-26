"""Build a reproducible, offline Skill ZIP using only reviewed files."""
import argparse
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import stat
import sys
from zipfile import ZipFile, ZipInfo

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "skills" / "vibecoding-for-beginner"
MANIFEST = HERE / "skill-files.txt"
REQUIRED = {"SKILL.md", "LICENSE", "agents/openai.yaml", "scripts/progress.py"}


def checked_bytes(source, name):
    parts = name.split("/")
    file = source
    if source.is_symlink() or getattr(source, "is_junction", lambda: False)():
        raise ValueError("linked source")
    for part in parts:
        if (not part or part.startswith(".") or chr(92) in part or ":" in part
                or part != part.strip() or part.endswith(".")):
            raise ValueError("unsafe path")
        file = file / part
        if file.is_symlink() or getattr(file, "is_junction", lambda: False)():
            raise ValueError("linked path")
    if not file.is_file() or not file.resolve().is_relative_to(source.resolve()):
        raise ValueError("missing or external file")
    # The reviewed inventory consists only of UTF-8 text.
    text = file.read_text(encoding="utf-8")
    if chr(0) in text:
        raise ValueError("binary file")
    return text.encode("utf-8")


def build(source=SOURCE, manifest=MANIFEST):
    names = manifest.read_text(encoding="utf-8").splitlines()
    if not REQUIRED.issubset(names) or len({n.casefold() for n in names}) != len(names):
        raise ValueError("missing or duplicate names")
    buf = BytesIO()
    with ZipFile(buf, "w") as archive:
        for name in sorted(names):
            data = checked_bytes(source, name)
            # Stored entries avoid platform-specific compression and timestamp differences.
            item = ZipInfo(source.name + "/" + name)
            item.create_system = 3
            item.external_attr = (stat.S_IFREG | 0o644) << 16
            archive.writestr(item, data)
    return buf.getvalue()


def save(target, data):
    with target.open("xb") as out:
        out.write(data)


def main():
    parser = argparse.ArgumentParser(description="建立或核對安裝包 / Build or verify a Skill ZIP")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--out", type=Path)
    group.add_argument("--verify", type=Path)
    parser.add_argument("--lang", choices=("zh-Hant","en"), default="zh-Hant")
    args = parser.parse_args()
    en = args.lang=="en"
    try:
        data = build()
        if args.out is not None:
            save(args.out, data)
            msg = "Created" if en else "已建立"
        elif args.verify.read_bytes() != data:
            sys.exit("Archive differs from current sources." if en else "安裝包與目前原始碼不符。")
        else:
            msg = "Verified" if en else "已核對"
        print(msg, "SHA-256", sha256(data).hexdigest())
    except FileExistsError:
        sys.exit("Choose an unused output path." if en else "請選擇尚未使用的新檔名。")
    except (OSError, ValueError, RuntimeError):
        sys.exit("Check source files, inventory and ZIP path." if en else "請核對原始檔、清單和安裝包路徑。")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    sys.stderr.reconfigure(encoding="utf8")
    main()
