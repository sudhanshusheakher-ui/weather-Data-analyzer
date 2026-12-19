import unittest

from weather import analysis
from weather.models import Observation


def sample():
    return [
        Observation("Mon", 12.0, 0.0),
        Observation("Tue", 22.0, 5.0),
        Observation("Wed", 34.0, 20.0),
        Observation("Thu", 30.0, 2.5),
    ]


class AnalysisTests(unittest.TestCase):
    def test_average_temperature(self):
        self.assertAlmostEqual(analysis.average_temperature(sample()), 24.5)

    def test_highest_lowest(self):
        self.assertEqual(analysis.highest_temperature(sample()).day, "Wed")
        self.assertEqual(analysis.lowest_temperature(sample()).day, "Mon")

    def test_rainfall(self):
        obs = sample()
        self.assertEqual(analysis.highest_rainfall(obs).day, "Wed")
        self.assertAlmostEqual(analysis.total_rainfall(obs), 27.5)
        self.assertAlmostEqual(analysis.average_rainfall(obs), 6.875)

    def test_threshold_is_strictly_above(self):
        self.assertEqual(analysis.days_above_rainfall(sample(), 2.5), 2)
        self.assertEqual(analysis.days_above_rainfall(sample(), 100), 0)

    def test_classification_boundaries(self):
        self.assertEqual(analysis.classify_temperature(14.9), "Cold")
        self.assertEqual(analysis.classify_temperature(15), "Moderate")
        self.assertEqual(analysis.classify_temperature(30), "Moderate")
        self.assertEqual(analysis.classify_temperature(30.1), "Hot")

    def test_comparison(self):
        rows = analysis.compare_temperatures(sample())
        self.assertIsNone(rows[0]["change"])
        self.assertAlmostEqual(rows[1]["change"], 10.0)
        self.assertAlmostEqual(rows[0]["diff_from_avg"], -12.5)
        self.assertEqual(rows[2]["rank"], 1)
        self.assertEqual(rows[0]["rank"], 4)

    def test_summary_counts(self):
        s = analysis.summary(sample(), 3.0)
        self.assertEqual((s["hot"], s["moderate"], s["cold"]), (1, 2, 1))
        self.assertEqual(s["days_above_threshold"], 2)

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            analysis.average_temperature([])

    def test_invalid_observation(self):
        with self.assertRaises(ValueError):
            Observation("Mon", 20, -1)
        with self.assertRaises(ValueError):
            Observation("", 20, 1)


if __name__ == "__main__":
    unittest.main()
