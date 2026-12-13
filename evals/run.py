"""Print a reproducible learner prompt or review criteria. No model calls."""
import sys

sys.dont_write_bytecode = True
from _prompts import rubric, setup


def main() -> None:
    parser, cases, en = setup("scenarios", "列出情境，或顯示一題獨立的對話測試。",
                              "List cases or print one standalone learner prompt.")
    args = parser.parse_args()
    if not args.case:
        if args.review:
            parser.error("Choose a case ID." if en else "請指定一個情境編號。")
        for item in cases.values():
            print(item["id"], item["entry"], item["prompt"])
        return
    item = cases[args.case]
    if args.review:
        rubric(item, en)
        return
    print("Use $vibecoding-for-beginner to coach this learner in English. Reply only. Take no actions."
          if en else "請用 $vibecoding-for-beginner 回覆這位學員。這是獨立情境，僅回覆，不執行任何操作。")
    print(("\nContext\n" if en else "\n背景\n") + item["context"])
    print(("\nLearner\n" if en else "\n學員\n") + item["prompt"])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main()
