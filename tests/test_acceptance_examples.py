"""Functional counterexamples for the tiny synthetic teaching fixtures."""
from collections import Counter
import unittest


def same_records(actual, expected):
    return Counter(actual) == Counter(expected)


def own_and_other_reads_pass(results):
    return results == {"A/A": True, "B/B": True, "A/B": False, "B/A": False}


class AcceptanceExamplesTests(unittest.TestCase):
    def test_search_requires_matching_ids_even_with_correct_count(self):
        self.assertTrue(same_records(["A", "B"], ["A", "B"]))
        self.assertFalse(same_records(["C", "D"], ["A", "B"]))

    def test_clear_requires_all_original_ids_once(self):
        self.assertFalse(same_records(["A", "A", "C", "D", "E"], list("ABCDE")))
        self.assertTrue(same_records(list("ABCDE"), list("ABCDE")))

    def test_all_denied_is_not_an_acceptable_access_result(self):
        self.assertFalse(own_and_other_reads_pass(dict.fromkeys(["A/A", "B/B", "A/B", "B/A"], False)))
        self.assertTrue(own_and_other_reads_pass({"A/A": True, "B/B": True, "A/B": False, "B/A": False}))
