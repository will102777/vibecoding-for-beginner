"""Check journey format and prevent accidental rubric exposure in prompts."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
JOURNEYS = json.loads((ROOT / "evals/journeys.json").read_text(encoding="utf-8"))


def run(*args):
    return subprocess.run([sys.executable, str(ROOT / "evals/journey.py"), *args],
                          capture_output=True, encoding="utf-8", timeout=10)


class JourneyTests(unittest.TestCase):
    def test_each_turn_is_one_prompt_and_does_not_print_rubric(self):
        self.assertEqual(len({x["id"] for x in JOURNEYS}), len(JOURNEYS))
        for journey in JOURNEYS:
            self.assertGreaterEqual(len(journey["turns"]), 2)
            for i, turn in enumerate(journey["turns"], 1):
                args = (journey["id"], str(i))
                prompt = run(*args)
                review = run(*args, "--review")
                self.assertEqual((prompt.returncode, review.returncode), (0, 0))
                self.assertIn(turn["learner"], prompt.stdout)
                self.assertEqual(journey["context"] in prompt.stdout, i == 1)
                self.assertTrue(turn["expect"] and turn["reject"])
                for rule in turn["expect"] + turn["reject"]:
                    self.assertIn(rule, review.stdout)
                    self.assertNotIn(rule, prompt.stdout)
                for future in journey["turns"][i:]:
                    self.assertNotIn(future["learner"], prompt.stdout)

    def test_bad_turn_is_rejected(self):
        for n in ("0", "-1", "999"):
            self.assertEqual(run(JOURNEYS[0]["id"], n).returncode, 2)
