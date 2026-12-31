import unittest
from statistics_toolkit import summarize

class StatisticsTests(unittest.TestCase):
    def test_summary(self):
        result = summarize([1, 2, 2, 3])
        self.assertEqual(result["mean"], 2)
        self.assertEqual(result["median"], 2)
        self.assertEqual(result["mode"], [2])
        self.assertAlmostEqual(result["population_std_dev"], (0.5) ** 0.5)

    def test_empty_data(self):
        with self.assertRaises(ValueError): summarize([])

if __name__ == "__main__":
    unittest.main()
