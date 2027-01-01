import datetime as dt
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import weeks  # noqa: E402


class Weeks(unittest.TestCase):
    def test_monday_and_sunday_share_a_week(self):
        self.assertEqual(weeks.label(dt.date(2027, 1, 4)), "wk:2027-01")
        self.assertEqual(weeks.label(dt.date(2027, 1, 10)), "wk:2027-01")

    def test_year_end_uses_iso_year_and_week_53(self):
        self.assertEqual(weeks.label(dt.date(2026, 12, 28)), "wk:2026-53")
        self.assertEqual(weeks.label(dt.date(2027, 1, 3)), "wk:2026-53")
        self.assertEqual(weeks.label(dt.date(2024, 12, 30)), "wk:2025-01")

    def test_range_is_consecutive(self):
        self.assertEqual(weeks.labels(dt.date(2026, 12, 31), 3), ["wk:2026-53", "wk:2027-01", "wk:2027-02"])


if __name__ == "__main__":
    unittest.main()
