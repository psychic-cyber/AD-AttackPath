
import unittest

import networkx as nx

from scripts.evaluate_relationship_sensitivity import (
    mask_relationship_category,
)


class TestRelationshipSensitivity(unittest.TestCase):

    def setUp(self):
        self.graph = nx.MultiDiGraph()

        self.graph.add_edge(
            "user1", "group1",
            relationship="MemberOf",
        )
        self.graph.add_edge(
            "user2", "group1",
            relationship="MemberOf",
        )
        self.graph.add_edge(
            "user3", "group1",
            relationship="MemberOf",
        )
        self.graph.add_edge(
            "user4", "group1",
            relationship="MemberOf",
        )
        self.graph.add_edge(
            "group1", "target",
            relationship="GenericAll",
        )

    def test_zero_percent_removal(self):
        observed, removed = mask_relationship_category(
            self.graph, {"MemberOf"}, 0.0, 11
        )

        self.assertEqual(removed, 0)
        self.assertEqual(
            observed.number_of_edges(), 5
        )

    def test_full_category_removal(self):
        observed, removed = mask_relationship_category(
            self.graph, {"MemberOf"}, 1.0, 11
        )

        self.assertEqual(removed, 4)
        self.assertEqual(
            observed.number_of_edges(), 1
        )

    def test_other_categories_preserved(self):
        observed, _ = mask_relationship_category(
            self.graph, {"MemberOf"}, 1.0, 11
        )

        relationships = [
            data["relationship"]
            for _, _, data in observed.edges(data=True)
        ]

        self.assertEqual(
            relationships, ["GenericAll"]
        )

    def test_deterministic_masking(self):
        first, _ = mask_relationship_category(
            self.graph, {"MemberOf"}, 0.5, 42
        )

        second, _ = mask_relationship_category(
            self.graph, {"MemberOf"}, 0.5, 42
        )

        self.assertEqual(
            set(first.edges(keys=True)),
            set(second.edges(keys=True)),
        )

    def test_original_graph_unchanged(self):
        mask_relationship_category(
            self.graph, {"MemberOf"}, 1.0, 11
        )

        self.assertEqual(
            self.graph.number_of_edges(), 5
        )


if __name__ == "__main__":
    unittest.main()
