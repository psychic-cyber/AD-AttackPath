
import csv
import random
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from scipy.stats import spearmanr

from scripts.build_graph import (
    DATASET_PATH,
    build_graph,
    load_records,
)
from scripts.relationship_policy import build_security_projection
from scripts.rank_exposure import (
    PRIVILEGED_TARGETS,
    calculate_exposure_ranking,
)


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
FIGURES = RESULTS / "figures"

RATES = [0.0, 0.1, 0.2, 0.3, 0.4]
SEEDS = [11, 22, 33, 44, 55]

CATEGORIES = {
    "Membership": {
        "MemberOf",
    },
    "ACL Permissions": {
        "GenericAll",
        "GenericWrite",
        "WriteDacl",
        "WriteOwner",
    },
    "Administrative": {
        "AdminTo",
    },
    "Group Modification": {
        "AddMember",
        "AddSelf",
        "ForceChangePassword",
    },
}


def mask_relationship_category(
    graph: nx.MultiDiGraph,
    relationships: set[str],
    rate: float,
    seed: int,
) -> tuple[nx.MultiDiGraph, int]:
    """
    Remove a reproducible random sample of edges
    belonging to the selected relationship category.

    Other relationship categories remain unchanged.
    """
    if not 0.0 <= rate <= 1.0:
        raise ValueError("Rate must be between 0 and 1")

    observed = graph.copy()

    eligible = [
        (u, v, key)
        for u, v, key, data in graph.edges(
            keys=True,
            data=True,
        )
        if data.get("relationship") in relationships
    ]

    eligible.sort(key=lambda edge: tuple(map(str, edge)))

    remove_count = round(len(eligible) * rate)

    rng = random.Random(seed)
    removed = rng.sample(eligible, remove_count)

    for u, v, key in removed:
        observed.remove_edge(u, v, key=key)

    return observed, len(removed)


def calculate_metrics(reference, observed):
    """Compare rankings over the same candidate universe."""
    reference_map = {
        row["node_id"]: row
        for row in reference
    }
    observed_map = {
        row["node_id"]: row
        for row in observed
    }

    ids = sorted(reference_map)

    if set(ids) != set(observed_map):
        raise ValueError("Candidate universes differ")

    ref_scores = np.array([
        reference_map[node]["score"]
        for node in ids
    ])

    obs_scores = np.array([
        observed_map[node]["score"]
        for node in ids
    ])

    if (
        np.all(ref_scores == ref_scores[0])
        or np.all(obs_scores == obs_scores[0])
    ):
        correlation = float("nan")
    else:
        correlation = float(
            spearmanr(ref_scores, obs_scores).statistic
        )

    reachability_loss = float(np.mean([
        reference_map[node]["reachable_targets"]
        - observed_map[node]["reachable_targets"]
        for node in ids
    ]))

    return correlation, reachability_loss


def main():
    RESULTS.mkdir(parents=True, exist_ok=True)
    FIGURES.mkdir(parents=True, exist_ok=True)

    complete = build_graph(load_records(DATASET_PATH))
    projection = build_security_projection(complete)

    reference = calculate_exposure_ranking(
        projection,
        PRIVILEGED_TARGETS,
    )

    rows = []

    print("=== RELATIONSHIP-SPECIFIC VISIBILITY ===")

    for category, relationships in CATEGORIES.items():
        eligible_count = sum(
            data.get("relationship") in relationships
            for _, _, data in projection.edges(data=True)
        )

        print(
            f"\nCategory: {category} "
            f"| Eligible edges: {eligible_count}"
        )

        for rate in RATES:
            for seed in SEEDS:
                observed_graph, removed = (
                    mask_relationship_category(
                        projection,
                        relationships,
                        rate,
                        seed,
                    )
                )

                observed = calculate_exposure_ranking(
                    observed_graph,
                    PRIVILEGED_TARGETS,
                )

                correlation, reach_loss = calculate_metrics(
                    reference,
                    observed,
                )

                rows.append({
                    "category": category,
                    "missing_rate": rate,
                    "seed": seed,
                    "eligible_edges": eligible_count,
                    "removed_edges": removed,
                    "spearman": correlation,
                    "mean_reachability_loss": reach_loss,
                })

                print(
                    f"Missing={rate:.0%} "
                    f"Seed={seed} "
                    f"Removed={removed} "
                    f"Spearman={correlation:.4f} "
                    f"ReachLoss={reach_loss:.3f}"
                )

    output_csv = RESULTS / "relationship_sensitivity.csv"

    with output_csv.open(
        "w", newline="", encoding="utf-8"
    ) as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "category",
                "missing_rate",
                "seed",
                "eligible_edges",
                "removed_edges",
                "spearman",
                "mean_reachability_loss",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)

    # Aggregate the five seeds for each category/rate.
    aggregates = defaultdict(list)

    for row in rows:
        aggregates[
            (row["category"], row["missing_rate"])
        ].append(row["spearman"])

    fig, ax = plt.subplots(figsize=(9, 6))

    for category in CATEGORIES:
        means = []
        deviations = []

        for rate in RATES:
            values = np.array(
                aggregates[(category, rate)],
                dtype=float,
            )

            means.append(float(np.nanmean(values)))
            deviations.append(
                float(np.nanstd(values, ddof=1))
            )

        ax.errorbar(
            [rate * 100 for rate in RATES],
            means,
            yerr=deviations,
            marker="o",
            capsize=3,
            label=category,
        )

    ax.set_xlabel(
        "Missing relationships within category (%)"
    )
    ax.set_ylabel("Spearman rank correlation")
    ax.set_title(
        "Ranking Sensitivity by AD Relationship Category"
    )
    ax.set_xticks([rate * 100 for rate in RATES])
    ax.set_ylim(-0.05, 1.05)
    ax.grid(True, alpha=0.25)
    ax.legend()

    fig.tight_layout()

    figure_path = (
        FIGURES / "relationship_sensitivity.png"
    )

    fig.savefig(
        figure_path,
        dpi=300,
        bbox_inches="tight",
    )
    plt.close(fig)

    print("\n=== EXPERIMENT COMPLETE ===")
    print("Total runs:", len(rows))
    print("CSV:", output_csv)
    print("Figure:", figure_path)


if __name__ == "__main__":
    main()
