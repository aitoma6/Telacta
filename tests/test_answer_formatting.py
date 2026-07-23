import sys
import types
import unittest

if "neo4j" not in sys.modules:
    neo4j_stub = types.ModuleType("neo4j")
    neo4j_stub.GraphDatabase = object
    sys.modules["neo4j"] = neo4j_stub

from app.services.telacta_tools import _build_answer


class AnswerFormattingTest(unittest.TestCase):
    def test_quantity_answer_uses_quantity_measure(self):
        answer = _build_answer("販売数量を教えて", {}, [{"sales.total_quantity": "12"}])
        self.assertEqual(answer, "販売数量は 12.00 個です。")


if __name__ == "__main__":
    unittest.main()
