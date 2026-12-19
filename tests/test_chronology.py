import unittest
from datetime import datetime, timedelta, timezone

from core.chronology import (
    J2000_EPOCH_TT,
    elapsed_days_from_j2000,
)


class TestChronology(unittest.TestCase):

    def test_reference_epoch_is_zero(self):
        result = elapsed_days_from_j2000(J2000_EPOCH_TT)
        self.assertEqual(result, 0.0)

    def test_one_julian_day(self):
        timestamp = J2000_EPOCH_TT + timedelta(days=1)
        result = elapsed_days_from_j2000(timestamp)
        self.assertEqual(result, 1.0)

    def test_two_julian_days(self):
        timestamp = J2000_EPOCH_TT + timedelta(days=2)
        result = elapsed_days_from_j2000(timestamp)
        self.assertEqual(result, 2.0)

    def test_half_julian_day(self):
        timestamp = J2000_EPOCH_TT + timedelta(hours=12)
        result = elapsed_days_from_j2000(timestamp)
        self.assertEqual(result, 0.5)

    def test_invalid_text_input(self):
        with self.assertRaises(TypeError):
            elapsed_days_from_j2000("2000-01-01")

    def test_timezone_aware_input(self):
        timestamp = datetime(
            2000, 1, 1, 12, 0, tzinfo=timezone.utc
        )
        with self.assertRaises(ValueError):
            elapsed_days_from_j2000(timestamp)

    def test_date_before_j2000(self):
        timestamp = J2000_EPOCH_TT - timedelta(days=1)
        result = elapsed_days_from_j2000(timestamp)
        self.assertEqual(result, -1.0)

    def test_fractional_second_precision(self):
        timestamp = J2000_EPOCH_TT + timedelta(microseconds=500_000)
        result = elapsed_days_from_j2000(timestamp)
        self.assertAlmostEqual(result, 0.5 / 86400, places=12)


if __name__ == "__main__":
    unittest.main()
