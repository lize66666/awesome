import math
import unittest

from exercises.basics.mean_variance import mean, standard_deviation, variance


class BasicStatisticsTests(unittest.TestCase):
    def test_known_values(self) -> None:
        self.assertEqual(mean([1.0, 2.0, 3.0]), 2.0)
        self.assertTrue(math.isclose(variance([1.0, 2.0, 3.0]), 2.0 / 3.0))
        self.assertEqual(standard_deviation([2.0, 2.0]), 0.0)

    def test_empty_input(self) -> None:
        for function in (mean, variance, standard_deviation):
            with self.subTest(function=function.__name__):
                with self.assertRaises(ValueError):
                    function([])


if __name__ == "__main__":
    unittest.main()
