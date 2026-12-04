
import csv
from pathlib import Path

from scripts.build_graph import (
    build_graph,
    load_records,
)
from scripts.identify_privileged_targets import (
    discover_privileged_groups,
    verify_privileged_sid,
)
from scripts.relationship_policy import (
    build_security_projection,
)
from scripts.rank_exposure import (
    calculate_exposure_ranking,
)
from scripts.simulate_visibility import (
    simulate_missing_edges,
)
from scripts.build_ml_features import (
    extract_features,
)


ROOT = Path(__file__).resolve().parents[1]

DATASET_DIR = ROOT / "datasets" / "raw"
OUTPUT = ROOT / "results" / "ml_multigraph_features.csv"

MISSING_RATES = [0.0, 0.1, 0.2, 0.3, 0.4]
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


def get_verified_targets(graph):
    """Discover SID-verified privileged group targets."""
    candidates = discover_privileged_groups(graph)

    verified = [
        item
        for item in candidates
        if verify_privileged_sid(
            item["short_name"],
            str(item["properties"].get("objectid", ""))
        )
    ]

    names = {item["short_name"] for item in verified}

    if (
        len(verified) != 4
        or names != EXPECTED_GROUPS
    ):
        raise ValueError(
            "Privileged target verification failed"
        )

    return {item["id"] for item in verified}


def main():
    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    fieldnames = [
        "graph_id",
        "split",
        "missing_rate",
        "mask_seed",
        "node_id",
        "in_degree",
        "out_degree",
        "total_degree",
        "is_user",
        "is_group",
        "target_score",
    ]

    total_rows = 0

    with OUTPUT.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=fieldnames,
        )
        writer.writeheader()

        for seed in range(1, 6):
            path = (
                DATASET_DIR
                / f"adsynth_vul_1k_seed{seed}.json"
            )

            complete = build_graph(
                load_records(path)
            )

            projection = build_security_projection(
                complete
            )

            targets = get_verified_targets(complete)

            reference = calculate_exposure_ranking(
                projection,
                targets,
            )

            reference_map = {
                item["node_id"]: item["score"]
                for item in reference
            }

            candidate_ids = sorted(reference_map)

            graph_rows = 0

            for rate in MISSING_RATES:
                for mask_seed in MASK_SEEDS:
                    observed = simulate_missing_edges(
                        projection,
                        rate,
                        mask_seed,
                    )

                    features = extract_features(
                        observed,
                        candidate_ids,
                    )

                    for node in candidate_ids:
                        writer.writerow({
                            "graph_id": f"vul_1k_seed{seed}",
                            "split": SPLITS[seed],
                            "missing_rate": rate,
                            "mask_seed": mask_seed,
                            "node_id": node,
                            **features[node],
                            "target_score": reference_map[node],
                        })

                        graph_rows += 1

            total_rows += graph_rows

            print(
                f"Seed={seed} "
                f"Split={SPLITS[seed]} "
                f"Nodes={complete.number_of_nodes()} "
                f"Edges={complete.number_of_edges()} "
                f"Candidates={len(candidate_ids)} "
                f"Rows={graph_rows}"
            )

    print("\n=== MULTI-GRAPH ML DATASET ===")
    print("Graphs:", len(SPLITS))
    print("Total rows:", total_rows)
    print("Output:", OUTPUT)


if __name__ == "__main__":
    main()
