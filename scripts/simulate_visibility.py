
import json
import random
from pathlib import Path

from scripts.build_graph import (
    DATASET_PATH,
    build_graph,
    load_records,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = PROJECT_ROOT / "results"
RESULTS_DIR.mkdir(exist_ok=True)

MISSING_RATES = [0.0, 0.1, 0.2, 0.3, 0.4]
SEEDS = [11, 22, 33, 44, 55]


def simulate_missing_edges(graph, missing_rate, seed):
    """Create an observed graph by hiding random relationships."""
    observed = graph.copy()

    rng = random.Random(seed)
    edges = list(observed.edges(keys=True))

    remove_count = round(len(edges) * missing_rate)
    removed_edges = rng.sample(edges, remove_count)

    observed.remove_edges_from(removed_edges)

    return observed


def main():
    complete = build_graph(load_records(DATASET_PATH))
    results = []

    for rate in MISSING_RATES:
        for seed in SEEDS:
            observed = simulate_missing_edges(
                complete, rate, seed
            )

            results.append({
                "missing_rate": rate,
                "seed": seed,
                "nodes": observed.number_of_nodes(),
                "edges": observed.number_of_edges(),
                "removed_edges": (
                    complete.number_of_edges()
                    - observed.number_of_edges()
                ),
            })

            print(
                f"Missing={rate:.0%} | "
                f"Seed={seed} | "
                f"Edges={observed.number_of_edges()}"
            )

    output_path = RESULTS_DIR / "visibility_experiments.json"

    output_path.write_text(
        json.dumps(results, indent=2),
        encoding="utf-8"
    )

    print(f"\nSaved: {output_path}")


if __name__ == "__main__":
    main()
