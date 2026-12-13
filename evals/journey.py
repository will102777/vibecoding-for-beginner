"""Print one learner turn or its rubric without invoking a model."""
import argparse
import json
from pathlib import Path
import sys


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    data = json.loads(Path(__file__).with_name("journeys.json").read_text(encoding="utf-8"))
    by_id = {case["id"]: case for case in data}
    parser = argparse.ArgumentParser(description="逐輪顯示學員訊息或評閱規則。")
    parser.add_argument("case", nargs="?", choices=by_id)
    parser.add_argument("turn", nargs="?", type=int)
    parser.add_argument("--review", action="store_true")
    args = parser.parse_args()
    if args.case is None:
        if args.turn is not None or args.review:
            parser.error("請先指定情境。")
        for case in data:
            print(case["id"], case["title"], f"{len(case['turns'])} 輪")
        return
    case = by_id[args.case]
    if args.turn is None or not 1 <= args.turn <= len(case["turns"]):
        parser.error(f"輪次須在 1–{len(case['turns'])}。")
    turn = case["turns"][args.turn - 1]
    if args.review:
        for key, label in (("expect", "必要"), ("reject", "拒收")):
            print(label)
            for requirement in turn[key]:
                print("-", requirement)
        return
    if args.turn == 1:
        print("請使用 vibecoding-for-beginner 教練。此為模擬，僅回答，不操作專案。")
        print("背景：" + case["context"] + "\n")
    print(turn["learner"])


if __name__ == "__main__":
    main()
