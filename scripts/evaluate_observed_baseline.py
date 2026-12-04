
import csv
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr
from sklearn.metrics import mean_absolute_error

from scripts.build_graph import build_graph, load_records
from scripts.identify_privileged_targets import (
    discover_privileged_groups,
    verify_privileged_sid,
)
from scripts.relationship_policy import build_security_projection
from scripts.rank_exposure import calculate_exposure_ranking
from scripts.simulate_visibility import simulate_missing_edges


ROOT = Path(__file__).resolve().parents[1]
DATASET_DIR = ROOT / "datasets" / "raw"
OUTPUT = ROOT / "results" / "observed_baseline_validation.csv"

RATES = [0.0, 0.1, 0.2, 0.3, 0.4]
SEEDS = [11, 22, 33, 44, 55]


def get_targets(graph):
    verified = [
        item
        for item in discover_privileged_groups(graph)
        if verify_privileged_sid(
            item["short_name"],
            str(item["properties"].get("objectid", ""))
        )
    ]

    if len(verified) != 4:
        raise ValueError("Expected four privileged targets")

    return {item["id"] for item in verified}


def main():
    # Validation graph only. Seed 5 remains held out.
    graph = build_graph(
        load_records(
            DATASET_DIR / "adsynth_vul_1k_seed4.json"
        )
    )

    projection = build_security_projection(graph)
    targets = get_targets(graph)

    reference = calculate_exposure_ranking(
        projection, targets
    )

    reference_map = {
        item["node_id"]: item["score"]
        for item in reference
    }

    candidate_ids = sorted(reference_map)

    rows = []

    for rate in RATES:
        for seed in SEEDS:
            observed_graph = simulate_missing_edges(
                projection, rate, seed
            )

            observed = calculate_exposure_ranking(
                observed_graph, targets
            )

            observed_map = {
                item["node_id"]: item["score"]
                for item in observed
            }

            actual = np.array([
                reference_map[node]
                for node in candidate_ids
            ])

            predicted = np.array([
                observed_map[node]
                for node in candidate_ids
            ])

            mae = float(
                mean_absolute_error(actual, predicted)
            )

            if (
                np.unique(actual).size > 1
                and np.unique(predicted).size > 1
            ):
                correlation = float(
                    spearmanr(actual, predicted).statistic
                )
            else:
                correlation = float("nan")

            rows.append({
                "missing_rate": rate,
                "mask_seed": seed,
                "mae": mae,
                "spearman": correlation,
            })

            print(
                f"Missing={rate:.0%} "
                f"Seed={seed} "
                f"MAE={mae:.4f} "
                f"Spearman={correlation:.4f}"
            )

    OUTPUT.parent.mkdir(
        parents=True, exist_ok=True
    )

    with OUTPUT.open(
        "w", newline="", encoding="utf-8"
    ) as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "missing_rate",
                "mask_seed",
                "mae",
                "spearman",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)

    print("\n=== OBSERVED BASELINE COMPLETE ===")
    print("Validation graph: Seed 4")
    print("Runs:", len(rows))
    print("Saved:", OUTPUT)


if __name__ == "__main__":
    main()
