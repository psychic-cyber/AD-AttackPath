
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

from build_graph import build_graph, load_records, DATASET_PATH


class TestADSynthGraph(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        records = load_records(DATASET_PATH)
        cls.graph = build_graph(records)

    def test_node_count(self):
        self.assertEqual(self.graph.number_of_nodes(), 1107)

    def test_edge_count(self):
        self.assertEqual(self.graph.number_of_edges(), 7128)

    def test_graph_is_directed(self):
        self.assertTrue(self.graph.is_directed())

    def test_graph_is_multigraph(self):
        self.assertTrue(self.graph.is_multigraph())

    def test_no_missing_endpoints(self):
        for source, target in self.graph.edges():
            self.assertIn(source, self.graph)
            self.assertIn(target, self.graph)


if __name__ == "__main__":
    unittest.main()
