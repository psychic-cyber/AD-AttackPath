
import json
from pathlib import Path

import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[1]

INPUT = ROOT / "results" / "ml_final_test_results.json"

OUTPUT_DIR = ROOT / "results" / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

METHODS = [
    ("observed_structural_baseline", "Structural"),
    ("enhanced_random_forest", "Random Forest"),
]

METRICS = [
    ("mae", "Mean Absolute Error", "Lower is better"),
    ("rmse", "Root Mean Squared Error", "Lower is better"),
    ("spearman", "Spearman Correlation", "Higher is better"),
]


def main():
    with INPUT.open(encoding="utf-8") as f:
        results = json.load(f)

    fig, axes = plt.subplots(
        1, 3, figsize=(11, 3.5)
    )

    for ax, (metric, title, direction) in zip(
        axes, METRICS
    ):
        values = [
            results[key][metric]
            for key, _ in METHODS
        ]

        labels = [label for _, label in METHODS]

        bars = ax.bar(labels, values)

        ax.set_title(title, fontsize=10)
        ax.set_ylabel(metric.upper())
        ax.set_ylim(0, max(values) * 1.25)

        ax.grid(axis="y", alpha=0.2)
        ax.set_axisbelow(True)

        for bar, value in zip(bars, values):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height() + max(values) * 0.025,
                f"{value:.3f}",
                ha="center",
                va="bottom",
                fontsize=9,
            )

        ax.text(
            0.5,
            -0.20,
            direction,
            transform=ax.transAxes,
            ha="center",
            fontsize=8,
        )

    fig.suptitle(
        "Held-Out Graph Evaluation (Seed 5)",
        fontsize=12,
    )

    fig.tight_layout()

    png = OUTPUT_DIR / "ml_final_metrics.png"
    pdf = OUTPUT_DIR / "ml_final_metrics.pdf"

    fig.savefig(png, dpi=300, bbox_inches="tight")
    fig.savefig(pdf, bbox_inches="tight")

    plt.close(fig)

    print("=== FINAL ML METRICS FIGURE ===")
    print("PNG:", png)
    print("PDF:", pdf)


if __name__ == "__main__":
    main()
