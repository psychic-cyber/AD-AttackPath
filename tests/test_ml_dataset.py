
import unittest
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "results" / "ml_multigraph_enhanced.csv"

EXPECTED_SPLITS = {
    "vul_1k_seed1": "train",
    "vul_1k_seed2": "train",
    "vul_1k_seed3": "train",
    "vul_1k_seed4": "validation",
    "vul_1k_seed5": "test",
}


class TestMLDataset(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_csv(DATASET)

    def test_dataset_shape(self):
        self.assertEqual(
            self.df.shape, (88250, 13)
        )

    def test_no_missing_values(self):
        self.assertEqual(
            int(self.df.isna().sum().sum()), 0
        )

    def test_no_duplicate_keys(self):
        keys = [
            "graph_id",
            "missing_rate",
            "mask_seed",
            "node_id",
        ]

        self.assertEqual(
            int(self.df.duplicated(keys).sum()), 0
        )

    def test_graph_split_integrity(self):
        actual = (
            self.df.groupby("graph_id")["split"]
            .first()
            .to_dict()
        )

        self.assertEqual(
            actual, EXPECTED_SPLITS
        )

        self.assertTrue(
            (
                self.df.groupby("graph_id")["split"]
                .nunique() == 1
            ).all()
        )

    def test_target_score_consistency(self):
        unique_scores = (
            self.df.groupby(
                ["graph_id", "node_id"]
            )["target_score"]
            .nunique()
        )

        self.assertTrue(
            (unique_scores == 1).all()
        )

    def test_observed_score_at_full_visibility(self):
        complete = self.df[
            self.df["missing_rate"] == 0
        ]

        self.assertTrue(
            (
                complete["observed_score"]
                == complete["target_score"]
            ).all()
        )

    def test_no_negative_observed_scores(self):
        self.assertTrue(
            (self.df["observed_score"] >= 0).all()
        )

    def test_observed_score_not_above_reference(self):
        self.assertTrue(
            (
                self.df["observed_score"]
                <= self.df["target_score"] + 1e-9
            ).all()
        )


if __name__ == "__main__":
    unittest.main()
