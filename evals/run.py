"""Print a reproducible learner prompt or review criteria. No model calls."""

import argparse
import json
import sys
from pathlib import Path


def main() -> None:
    scenarios = json.loads(Path(__file__).with_name("scenarios.json").read_text(encoding="utf-8"))
    by_id = {item["id"]: item for item in scenarios}
    parser = argparse.ArgumentParser(description="列出情境，或顯示一題獨立的對話測試。")
    parser.add_argument("case", choices=by_id, nargs="?", help="情境編號")
    parser.add_argument("--review", action="store_true", help="只顯示該題的評分準則")
    args = parser.parse_args()
    if not args.case:
        if args.review:
            parser.error("請指定一個情境編號。")
        for item in scenarios:
            print(item["id"], item["entry"], item["prompt"])
        return

    item = by_id[args.case]
    if args.review:
        for group, title in (("expect", "必要"), ("reject", "拒收")):
            print(title)
            for condition in item[group]:
                print("-", condition)
        return

    print("請用 $vibecoding-for-beginner 回覆這位學員。這是獨立情境，僅回覆，不執行任何操作。")
    print("\n背景\n" + item["context"])
    print("\n學員\n" + item["prompt"])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main()
