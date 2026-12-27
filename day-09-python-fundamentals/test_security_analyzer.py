import unittest

from security_analyzer import EVENTS, count_failures, risk_level


class AnalyzerTests(unittest.TestCase):
    def test_sample_counts(self):
        counts = count_failures(EVENTS)
        self.assertEqual(counts, {"admin": 7, "guest": 3, "salah": 1})
        self.assertEqual(sum(counts.values()), 11)

    def test_thresholds(self):
        for count, expected in [(0, "LOW"), (2, "LOW"), (3, "MEDIUM"),
                                (4, "MEDIUM"), (5, "HIGH")]:
            with self.subTest(count=count):
                self.assertEqual(risk_level(count), expected)

    def test_success_only(self):
        self.assertEqual(count_failures([("guest", "SUCCESS")]), {"guest": 0})

    def test_empty_batch(self):
        self.assertEqual(count_failures([]), {})

    def test_invalid_events(self):
        for event in [("guest", "UNKNOWN"), (" ", "FAILED")]:
            with self.assertRaises(ValueError):
                count_failures([event])


if __name__ == "__main__":
    unittest.main()
