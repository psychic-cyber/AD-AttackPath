
import unittest

import networkx as nx

from scripts.relationship_policy import (
    ALLOWED_RELATIONSHIPS,
    build_security_projection,
)


class TestRelationshipPolicy(unittest.TestCase):

    def setUp(self):
        self.graph = nx.MultiDiGraph()

        self.graph.add_node(1, labels=["User"])
        self.graph.add_node(2, labels=["Group"])
        self.graph.add_node(3, labels=["OU"])

        self.graph.add_edge(
            1, 2, relationship="MemberOf"
        )

        self.graph.add_edge(
            2, 3, relationship="GenericAll"
        )

        self.graph.add_edge(
            3, 1, relationship="Contains"
        )

    def test_preserves_nodes(self):
        projection = build_security_projection(
            self.graph
        )

        self.assertEqual(
            projection.number_of_nodes(),
            self.graph.number_of_nodes()
        )

    def test_filters_structural_edges(self):
        projection = build_security_projection(
            self.graph
        )

        self.assertEqual(
            projection.number_of_edges(), 2
        )

    def test_keeps_allowed_relationships(self):
        projection = build_security_projection(
            self.graph
        )

        for _, _, data in projection.edges(data=True):
            self.assertIn(
                data["relationship"],
                ALLOWED_RELATIONSHIPS
            )

    def test_does_not_modify_original(self):
        build_security_projection(self.graph)

        self.assertEqual(
            self.graph.number_of_edges(), 3
        )


if __name__ == "__main__":
    unittest.main()
