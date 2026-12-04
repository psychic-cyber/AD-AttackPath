
import csv
from pathlib import Path

import networkx as nx

from scripts.build_graph import (
    DATASET_PATH,
    build_graph,
    load_records,
)
from scripts.relationship_policy import (
    build_security_projection,
)
from scripts.rank_exposure import (
    PRIVILEGED_TARGETS,
    calculate_exposure_ranking,
)
from scripts.simulate_visibility import (
    simulate_missing_edges,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "results" / "ml_features.csv"

MISSING_RATES = [0.0, 0.1, 0.2, 0.3, 0.4]
SEEDS = [11, 22, 33, 44, 55]


def extract_features(graph, candidate_ids):
    """
    Extract observable structural features.

    All features must come from the observed graph,
    never from the complete reference graph.
    """
    features = {}

    for node in candidate_ids:
        labels = graph.nodes[node].get("labels", [])

        features[node] = {
            "in_degree": graph.in_degree(node),
            "out_degree": graph.out_degree(node),
            "total_degree": graph.degree(node),
            "is_user": int("User" in labels),
            "is_group": int("Group" in labels),
        }

    return features


def main():
    complete = build_graph(load_records(DATASET_PATH))
    projection = build_security_projection(complete)

    reference = calculate_exposure_ranking(
        projection,
        PRIVILEGED_TARGETS,
    )

    reference_map = {
        item["node_id"]: item["score"]
        for item in reference
    }

    candidate_ids = sorted(reference_map)

    rows = []

    for rate in MISSING_RATES:
        for seed in SEEDS:
            observed = simulate_missing_edges(
                projection, rate, seed
            )

            features = extract_features(
                observed, candidate_ids
            )

            for node in candidate_ids:
                row = {
                    "graph_id": "vul_1k_seed1",
                    "missing_rate": rate,
                    "mask_seed": seed,
                    "node_id": node,
                    **features[node],
                    "target_score": reference_map[node],
                }

                rows.append(row)

            print(
                f"Missing={rate:.0%} "
                f"Seed={seed} "
                f"Samples={len(candidate_ids)}"
            )

    OUTPUT.parent.mkdir(
        parents=True, exist_ok=True
    )

    with OUTPUT.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "graph_id",
                "missing_rate",
                "mask_seed",
                "node_id",
                "in_degree",
                "out_degree",
                "total_degree",
                "is_user",
                "is_group",
                "target_score",
            ],
        )

        writer.writeheader()
        writer.writerows(rows)

    print("\n=== ML FEATURE DATASET ===")
    print("Total rows:", len(rows))
    print("Unique candidates:", len(candidate_ids))
    print("Graph ID: vul_1k_seed1")
    print("Saved:", OUTPUT)


if __name__ == "__main__":
    main()
