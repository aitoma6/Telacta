import sys
import types
import unittest

if "neo4j" not in sys.modules:
    neo4j_stub = types.ModuleType("neo4j")
    neo4j_stub.GraphDatabase = object
    sys.modules["neo4j"] = neo4j_stub

from app.services.telacta_tools import get_cube_query_plan


class QueryPlanningTest(unittest.TestCase):
    def test_product_line_revenue_filter(self):
        context = {"measures": ["sales.total_revenue"], "dimensions": [], "filters": [{"member": "products.product_line", "operator": "equals", "values": ["Camping Equipment"]}]}
        plan = get_cube_query_plan("2025年のCamping Equipmentの売上は？", context)
        self.assertEqual(plan["cube_query"]["measures"], ["sales.total_revenue"])
        self.assertEqual(plan["cube_query"]["timeDimensions"][0]["dateRange"], ["2025-01-01", "2025-12-31"])

    def test_country_dimension(self):
        context = {"measures": ["sales.total_revenue"], "dimensions": ["regions.country"], "filters": []}
        plan = get_cube_query_plan("国別の売上を教えて", context)
        self.assertIn("regions.country", plan["cube_query"]["dimensions"])


if __name__ == "__main__":
    unittest.main()
