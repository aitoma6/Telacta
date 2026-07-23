from pathlib import Path
import unittest


class MetadataGraphContractTest(unittest.TestCase):
    def test_sync_declares_available_by_relationship(self):
        source = Path("app/scripts/sync_metadata.py").read_text()
        self.assertIn("[:AVAILABLE_BY]", source)
        self.assertIn("MERGE (measure)-[:AVAILABLE_BY]->(dimension)", source)


if __name__ == "__main__":
    unittest.main()
