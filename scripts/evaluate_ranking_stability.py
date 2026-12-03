
import csv
import math
from pathlib import Path

import matplotlib.pyplot as plt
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
from scripts.simulate_visibility import simulate_missing_edges


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
FIGURES = RESULTS / "figures"

RATES = [0.0, 0.1, 0.2, 0.3, 0.4]
SEEDS = [11, 22, 33, 44, 55]
TOP_K = 20


def ranking_map(ranking):
    return {item["node_id"]: item for item in ranking}


def top_k_ids(ranking, k):
    return {
        item["node_id"]
        for item in ranking[:k]
    }


def evaluate_once(reference, observed):
    ref_map = ranking_map(reference)
    obs_map = ranking_map(observed)

    candidate_ids = sorted(ref_map)

    if set(candidate_ids) != set(obs_map):
        raise ValueError("Candidate universes differ")

    ref_scores = np.array([
        ref_map[node]["score"]
        for node in candidate_ids
    ])

    obs_scores = np.array([
        obs_map[node]["score"]
        for node in candidate_ids
    ])

    if (
        len(set(ref_scores)) <= 1
        or len(set(obs_scores)) <= 1
    ):
        correlation = math.nan
    else:
        correlation = float(
            spearmanr(ref_scores, obs_scores).statistic
        )

    ref_top = top_k_ids(reference, TOP_K)
    obs_top = top_k_ids(observed, TOP_K)

    overlap = len(ref_top & obs_top) / TOP_K

    reachability_loss = np.mean([
        ref_map[node]["reachable_targets"]
        - obs_map[node]["reachable_targets"]
        for node in candidate_ids
    ])

    return {
        "spearman": correlation,
        "top20_overlap": float(overlap),
        "mean_reachability_loss": float(reachability_loss),
    }


def main():
    RESULTS.mkdir(exist_ok=True)
    FIGURES.mkdir(exist_ok=True)

    complete = build_graph(load_records(DATASET_PATH))
    reference_graph = build_security_projection(complete)

    reference = calculate_exposure_ranking(
        reference_graph,
        PRIVILEGED_TARGETS
    )

    rows = []

    for rate in RATES:
        for seed in SEEDS:
            observed_graph = simulate_missing_edges(
                reference_graph,
                rate,
                seed
            )

            observed = calculate_exposure_ranking(
                observed_graph,
                PRIVILEGED_TARGETS
            )

            metrics = evaluate_once(reference, observed)

            row = {
                "missing_rate": rate,
                "seed": seed,
                **metrics,
            }

            rows.append(row)

            print(
                f"Missing={rate:.0%} "
                f"Seed={seed} "
                f"Spearman={metrics['spearman']:.4f} "
                f"Top20={metrics['top20_overlap']:.2f} "
                f"ReachLoss={metrics['mean_reachability_loss']:.3f}"
            )

    csv_path = RESULTS / "ranking_stability.csv"

    with csv_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "missing_rate",
                "seed",
                "spearman",
                "top20_overlap",
                "mean_reachability_loss",
            ],
        )

        writer.writeheader()
        writer.writerows(rows)

    rates = []
    mean_correlations = []
    std_correlations = []

    for rate in RATES:
        values = [
            row["spearman"]
            for row in rows
            if row["missing_rate"] == rate
            and math.isfinite(row["spearman"])
        ]

        rates.append(rate * 100)

        mean_correlations.append(
            float(np.mean(values)) if values else math.nan
        )

        std_correlations.append(
            float(np.std(values, ddof=1))
            if len(values) > 1 else 0.0
        )

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.errorbar(
        rates,
        mean_correlations,
        yerr=std_correlations,
        marker="o",
        capsize=4,
    )

    ax.set_xlabel("Missing relationships (%)")
    ax.set_ylabel("Spearman rank correlation")
    ax.set_title(
        "Ranking Stability Under Incomplete AD Graph Visibility"
    )
    ax.set_xticks(rates)
    ax.set_ylim(-0.05, 1.05)
    ax.grid(True, alpha=0.25)

    fig.tight_layout()

    figure_path = FIGURES / "ranking_stability.png"

    fig.savefig(
        figure_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    print("\n=== EXPERIMENT COMPLETE ===")
    print("Runs:", len(rows))
    print("CSV:", csv_path)
    print("Figure:", figure_path)


if __name__ == "__main__":
    main()
