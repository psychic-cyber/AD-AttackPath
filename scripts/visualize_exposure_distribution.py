
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "results" / "ml_multigraph_enhanced.csv"
OUTPUT = ROOT / "results" / "figures" / "exposure_distribution.png"


def main():
    df = pd.read_csv(INPUT)

    reference = df[
        ["graph_id", "node_id", "target_score"]
    ].drop_duplicates(["graph_id", "node_id"])

    summary = (
        reference.assign(
            positive=reference["target_score"] > 0
        )
        .groupby("graph_id")
        .agg(
            candidates=("node_id", "size"),
            positive_count=("positive", "sum"),
            positive_rate=("positive", "mean"),
        )
        .reset_index()
        .sort_values("graph_id")
    )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 5))

    bars = ax.bar(
        summary["graph_id"],
        summary["positive_rate"] * 100,
    )

    for bar, rate in zip(
        bars, summary["positive_rate"]
    ):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.5,
            f"{rate * 100:.2f}%",
            ha="center",
            va="bottom",
        )

    ax.set_xlabel("ADSynth graph realization")
    ax.set_ylabel("Candidates with nonzero exposure (%)")
    ax.set_title(
        "Cross-Graph Structural Exposure Distribution"
    )

    ax.set_ylim(
        0,
        max(summary["positive_rate"] * 100) * 1.2,
    )

    ax.tick_params(axis="x", rotation=20)
    ax.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(OUTPUT, dpi=300, bbox_inches="tight")
    plt.close(fig)

    print("=== EXPOSURE DISTRIBUTION ===")
    print(summary.to_string(index=False))
    print("\nSaved:", OUTPUT)


if __name__ == "__main__":
    main()
