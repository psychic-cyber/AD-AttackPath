
import unittest

import networkx as nx

from scripts.rank_exposure import calculate_exposure_ranking


class TestExposureRanking(unittest.TestCase):

    def setUp(self):
        self.graph = nx.MultiDiGraph()

        self.graph.add_node("user_a", labels=["User"])
        self.graph.add_node("user_b", labels=["User"])
        self.graph.add_node("group_a", labels=["Group"])
        self.graph.add_node("target", labels=["Group"])

        self.graph.add_edge("user_a", "target")
        self.graph.add_edge("user_b", "group_a")
        self.graph.add_edge("group_a", "target")

    def test_candidate_count(self):
        ranking = calculate_exposure_ranking(
            self.graph, {"target"}
        )

        self.assertEqual(len(ranking), 3)

    def test_nearest_distance(self):
        ranking = calculate_exposure_ranking(
            self.graph, {"target"}
        )

        results = {
            item["node_id"]: item
            for item in ranking
        }

        self.assertEqual(
            results["user_a"]["nearest_distance"], 1
        )

        self.assertEqual(
            results["user_b"]["nearest_distance"], 2
        )

    def test_score_ordering(self):
        ranking = calculate_exposure_ranking(
            self.graph, {"target"}
        )

        scores = {
            item["node_id"]: item["score"]
            for item in ranking
        }

        # Both nodes are one hop from the target.
        self.assertEqual(
            scores["user_a"],
            scores["group_a"]
        )

        # A one-hop node must outrank a two-hop node.
        self.assertGreater(
                scores["user_a"],
            scores["user_b"]
        )

        # Rankings must be sorted by descending score.
        ranking_scores = [
            item["score"]
            for item in ranking
        ]

        self.assertEqual(
            ranking_scores,
            sorted(ranking_scores, reverse=True)
        )

    def test_unreachable_node(self):
        self.graph.add_node(
            "isolated_user", labels=["User"]
        )

        ranking = calculate_exposure_ranking(
            self.graph, {"target"}
        )

        results = {
            item["node_id"]: item
            for item in ranking
        }

        self.assertEqual(
            results["isolated_user"]["score"], 0.0
        )


if __name__ == "__main__":
    unittest.main()
