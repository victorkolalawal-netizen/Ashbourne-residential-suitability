import unittest
from scoring import WEIGHTS, classify


class ScoreTests(unittest.TestCase):
    def test_scale(self):
        for k in range(1, 6):
            self.assertEqual(classify(dict.fromkeys(WEIGHTS, k)), k)

    def test_mask(self):
        self.assertIsNone(classify(dict.fromkeys(WEIGHTS, 5), False))

    def test_missing(self):
        self.assertIsNone(classify(dict.fromkeys(WEIGHTS, None)))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            classify(dict.fromkeys(WEIGHTS, 6))

    def test_boundary(self):
        scores = dict.fromkeys(WEIGHTS, 4)
        scores.update(roads=5, homes=5, bus=3)
        self.assertEqual(classify(scores), 4)
