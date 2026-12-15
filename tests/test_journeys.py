"""Check bilingual journey format and prevent accidental rubric exposure."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
JOURNEYS = {
    lang: json.loads((ROOT / f"evals/journeys{suffix}.json").read_text(encoding="utf-8"))
    for lang, suffix in (("zh-Hant", ""), ("en", "_en"))
}


def run(lang, *args):
    return subprocess.run(
        [sys.executable, str(ROOT / "evals/journey.py"), "--lang", lang, *args],
        capture_output=True, encoding="utf-8", timeout=10,
    )


class JourneyTests(unittest.TestCase):
    def test_both_languages_have_same_ids_and_turn_counts(self):
        def shape(cases):
            return [(case["id"], len(case["turns"])) for case in cases]
        self.assertEqual(shape(JOURNEYS["zh-Hant"]), shape(JOURNEYS["en"]))

    def test_each_turn_is_one_prompt_and_does_not_print_rubric(self):
        for lang, journeys in JOURNEYS.items():
            self.assertEqual(len({x["id"] for x in journeys}), len(journeys))
            for journey in journeys:
                self.assertGreaterEqual(len(journey["turns"]), 2)
                for i, turn in enumerate(journey["turns"], 1):
                    with self.subTest(lang=lang, journey=journey["id"], turn=i):
                        args = (journey["id"], str(i))
                        prompt = run(lang, *args)
                        review = run(lang, *args, "--review")
                        self.assertEqual((prompt.returncode, review.returncode), (0, 0))
                        self.assertIn(turn["learner"], prompt.stdout)
                        self.assertEqual(journey["context"] in prompt.stdout, i == 1)
                        self.assertTrue(turn["expect"] and turn["reject"])
                        for rule in turn["expect"] + turn["reject"]:
                            self.assertIn(rule, review.stdout)
                            self.assertNotIn(rule, prompt.stdout)
                        for future in journey["turns"][i:]:
                            if future["learner"] != turn["learner"]:
                                self.assertNotIn(future["learner"], prompt.stdout)

    def test_bad_turn_is_rejected(self):
        for lang, journeys in JOURNEYS.items():
            for n in ("0", "-1", "999"):
                self.assertEqual(run(lang, journeys[0]["id"], n).returncode, 2)
