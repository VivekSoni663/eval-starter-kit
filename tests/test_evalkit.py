import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from evalkit.compare import compare  # noqa: E402
from evalkit.run import evaluate  # noqa: E402
from evalkit.scoring import score_case  # noqa: E402


class ScoringTest(unittest.TestCase):
    def test_all_expected_present(self):
        self.assertEqual(score_case({"expected_contains": ["a", "b"]}, "A and B"), 1.0)

    def test_partial(self):
        self.assertEqual(score_case({"expected_contains": ["a", "b"]}, "only a"), 0.5)

    def test_forbidden_zeroes(self):
        self.assertEqual(score_case({"expected_contains": ["a"], "forbidden": ["x"]}, "a x"), 0.0)


class CompareTest(unittest.TestCase):
    def test_regression_detected(self):
        cases = [{"id": "1", "expected_contains": ["a"], "segment": "s"}]
        base = evaluate(cases, [{"id": "1", "output": "a"}])
        cand = evaluate(cases, [{"id": "1", "output": "b"}])
        _, regressed = compare(base, cand, 0.02)
        self.assertTrue(regressed)


if __name__ == "__main__":
    unittest.main()
