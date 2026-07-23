from datetime import date
import sys
import types
import unittest

# The date planner is pure logic. Keep this unit test runnable without the
# optional service dependencies used by the production module.
if "neo4j" not in sys.modules:
    neo4j_stub = types.ModuleType("neo4j")
    neo4j_stub.GraphDatabase = object
    sys.modules["neo4j"] = neo4j_stub

from app.services.telacta_tools import _relative_time_plan


class DatePlanningTest(unittest.TestCase):
    def test_last_six_months_uses_latest_available_data(self):
        time_dimensions, warning = _relative_time_plan("直近6ヶ月の売上推移は？", date(2026, 7, 23))
        self.assertIsNone(warning)
        self.assertEqual(time_dimensions[0]["dateRange"], ["2025-07-01", "2025-12-31"])

    def test_current_month_outside_dataset_explains_availability(self):
        time_dimensions, warning = _relative_time_plan("今月の注文数は？", date(2026, 7, 23))
        self.assertEqual(time_dimensions, [])
        self.assertIn("利用可能な期間", warning)


if __name__ == "__main__":
    unittest.main()
