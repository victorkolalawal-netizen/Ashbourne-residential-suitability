import unittest
from areas import area


class AreaTests(unittest.TestCase):
    def test_hectare(self):
        self.assertEqual(area({1: 100}), 1)

    def test_threshold(self):
        self.assertEqual(area({1: 50, 4: 270354, 5: 18388}, 4), 2887.42)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            area({6: 3})
