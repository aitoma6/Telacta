import sys
import types
import unittest

if "neo4j" not in sys.modules:
    neo4j_stub = types.ModuleType("neo4j")
    neo4j_stub.GraphDatabase = object
    sys.modules["neo4j"] = neo4j_stub

from app.services import telacta_tools


class QueryResultContractTest(unittest.TestCase):
    def test_exposes_raw_and_normalized_results(self):
        original = telacta_tools._cube_request
        telacta_tools._cube_request = lambda *_: {"data": [{"sales.total_revenue": "10"}]}
        try:
            result = telacta_tools.execute_cube_query({"measures": ["sales.total_revenue"]})
        finally:
            telacta_tools._cube_request = original
        self.assertEqual(result["raw_response"]["data"], result["normalized_result_rows"])


if __name__ == "__main__":
    unittest.main()
