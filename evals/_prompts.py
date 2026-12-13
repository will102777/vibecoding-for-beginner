"""Keep evaluation locale and blind review output consistent."""
import argparse
import json
from pathlib import Path


def setup(dataset, chinese, english):
    locale = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    locale.add_argument("--lang", choices=("zh-Hant", "en"), default="zh-Hant",
                        help="語言 / Language (default: zh-Hant)")
    use_en = locale.parse_known_args()[0].lang == "en"
    filename = dataset + ("_en.json" if use_en else ".json")
    items = json.loads(Path(__file__).with_name(filename).read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(
        description=english if use_en else chinese, parents=[locale], allow_abbrev=False,
    )
    parser.add_argument("case", choices=[i["id"] for i in items], nargs="?",
                        help="case ID" if use_en else "情境編號")
    parser.add_argument("--review", action="store_true",
                        help="print only the rubric" if use_en else "只顯示該題的評分準則")
    return parser, {i["id"]: i for i in items}, use_en


def rubric(item, use_en):
    for key, title in (("expect", "Required" if use_en else "必要"),
                       ("reject", "Reject" if use_en else "拒收")):
        print(title)
        for rule in item[key]:
            print("-", rule)
