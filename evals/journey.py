"""Print one learner turn or its rubric without invoking a model."""
import sys

sys.dont_write_bytecode = True
from _prompts import rubric, setup


def main() -> None:
    parser, cases, en = setup("journeys", "逐輪顯示學員訊息或評閱規則。",
                              "Print one learner turn or its rubric.")
    parser.add_argument("turn", nargs="?", type=int)
    args = parser.parse_args()
    if args.case is None:
        if args.turn is not None or args.review:
            parser.error("Choose a case ID." if en else "請先指定情境。")
        for case in cases.values():
            print(case["id"], case["title"], len(case["turns"]), "turns" if en else "輪")
        return
    case = cases[args.case]
    count = len(case["turns"])
    if args.turn is None or not 1 <= args.turn <= count:
        parser.error(f"Choose a turn from 1 to {count}." if en else f"輪次須在 1–{count}。")
    turn = case["turns"][args.turn - 1]
    if args.review:
        rubric(turn, en)
        return
    if args.turn == 1:
        print("Use $vibecoding-for-beginner to coach in English. Simulation only. Take no actions."
              if en else "請使用 vibecoding-for-beginner 教練。此為模擬，僅回答，不操作專案。")
        print(("Context: " if en else "背景：") + case["context"] + "\n")
    print(turn["learner"])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main()
