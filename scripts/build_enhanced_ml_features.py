
import csv
from pathlib import Path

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
OUTPUT = ROOT / "results" / "ml_multigraph_enhanced.csv"

RATES = [0.0, 0.1, 0.2, 0.3, 0.4]
MASK_SEEDS = [11, 22, 33, 44, 55]

SPLITS = {
    1: "train",
    2: "train",
    3: "train",
    4: "validation",
    5: "test",
}

EXPECTED_GROUPS = {
    "DOMAIN ADMINS",
    "ENTERPRISE ADMINS",
    "SCHEMA ADMINS",
    "ADMINISTRATORS",
}


def get_targets(graph):
    verified = [
        item
        for item in discover_privileged_groups(graph)
        if verify_privileged_sid(
            item["short_name"],
            str(item["properties"].get("objectid", ""))
        )
    ]

    if (
        len(verified) != 4
        or {item["short_name"] for item in verified}
        != EXPECTED_GROUPS
    ):
        raise ValueError("Privileged target audit failed")

    return {item["id"] for item in verified}


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "graph_id",
        "split",
        "missing_rate",
        "mask_seed",
        "node_id",
        "in_degree",
        "out_degree",
        "is_user",
        "is_group",
        "observed_score",
        "observed_reachable_targets",
        "observed_nearest_distance",
        "target_score",
    ]

    total = 0

    with OUTPUT.open(
        "w", newline="", encoding="utf-8"
    ) as handle:
        writer = csv.DictWriter(
            handle, fieldnames=fieldnames
        )
        writer.writeheader()

        for seed in range(1, 6):
            path = (
                DATASET_DIR
                / f"adsynth_vul_1k_seed{seed}.json"
            )

            complete = build_graph(load_records(path))
            projection = build_security_projection(complete)
            targets = get_targets(complete)

            reference = calculate_exposure_ranking(
                projection, targets
            )
            reference_map = {
                row["node_id"]: row["score"]
                for row in reference
            }

            candidate_ids = sorted(reference_map)

            for rate in RATES:
                for mask_seed in MASK_SEEDS:
                    observed = simulate_missing_edges(
                        projection, rate, mask_seed
                    )

                    ranking = calculate_exposure_ranking(
                        observed, targets
                    )
                    observed_map = {
                        row["node_id"]: row
                        for row in ranking
                    }

                    for node in candidate_ids:
                        data = observed.nodes[node]
                        labels = data.get("labels", [])
                        item = observed_map[node]

                        distance = item["nearest_distance"]

                        writer.writerow({
                            "graph_id": f"vul_1k_seed{seed}",
                            "split": SPLITS[seed],
                            "missing_rate": rate,
                            "mask_seed": mask_seed,
                            "node_id": node,
                            "in_degree": observed.in_degree(node),
                            "out_degree": observed.out_degree(node),
                            "is_user": int("User" in labels),
                            "is_group": int("Group" in labels),
                            "observed_score": item["score"],
                            "observed_reachable_targets":
                                item["reachable_targets"],
                            "observed_nearest_distance":
                                distance if distance is not None else -1,
                            "target_score": reference_map[node],
                        })

                        total += 1

            print(
                f"Seed {seed}: processed "
                f"{len(candidate_ids)} candidates"
            )

    print("\n=== ENHANCED ML DATASET ===")
    print("Total rows:", total)
    print("Saved:", OUTPUT)


if __name__ == "__main__":
    main()
