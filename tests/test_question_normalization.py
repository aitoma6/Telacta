import sys
import types
import unittest

if "neo4j" not in sys.modules:
    neo4j_stub = types.ModuleType("neo4j")
    neo4j_stub.GraphDatabase = object
    sys.modules["neo4j"] = neo4j_stub

from app.services.telacta_tools import _normalize_question


class QuestionNormalizationTest(unittest.TestCase):
    def test_normalizes_supported_japanese_variants(self):
        self.assertEqual(_normalize_question("国ごとの売上高"), "国別の売上")
        self.assertIn("Camping Equipment", _normalize_question("キャンプ用品の売上"))


if __name__ == "__main__":
    unittest.main()
