
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[1]

INPUT = ROOT / "results" / "positive_exposure_analysis.json"

OUTPUT_DIR = ROOT / "results" / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PNG = OUTPUT_DIR / "positive_exposure_tradeoffs.png"
OUTPUT_PDF = OUTPUT_DIR / "positive_exposure_tradeoffs.pdf"

MODELS = [
    "Structural Baseline",
    "Enhanced Random Forest",
]

METRICS = [
    ("precision", "Precision"),
    ("recall", "Recall"),
    ("f1", "F1-score"),
    ("false_positive_rate", "False-positive rate"),
]


def main():
    with INPUT.open(encoding="utf-8") as f:
        results = json.load(f)

    labels = [label for _, label in METRICS]

    structural = [
        results[MODELS[0]][key]
        for key, _ in METRICS
    ]

    random_forest = [
        results[MODELS[1]][key]
        for key, _ in METRICS
    ]

    x = np.arange(len(labels))
    width = 0.36

    fig, ax = plt.subplots(figsize=(9, 5))

    bars1 = ax.bar(
        x - width / 2,
        structural,
        width,
        label="Structural Baseline",
    )

    bars2 = ax.bar(
        x + width / 2,
        random_forest,
        width,
        label="Enhanced Random Forest",
    )

    ax.set_ylabel("Score")
    ax.set_ylim(0, 1.15)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)

    ax.set_title(
        "Positive-Exposure Classification Trade-offs"
    )

    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    ax.legend()

    for bars in [bars1, bars2]:
        for bar in bars:
            value = bar.get_height()

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                value + 0.02,
                f"{value:.3f}",
                ha="center",
                fontsize=9,
            )

    fig.tight_layout()

    fig.savefig(
        OUTPUT_PNG,
        dpi=300,
        bbox_inches="tight",
    )

    fig.savefig(
        OUTPUT_PDF,
        bbox_inches="tight",
    )

    plt.close(fig)

    print("=== POSITIVE EXPOSURE FIGURE ===")
    print("PNG:", OUTPUT_PNG)
    print("PDF:", OUTPUT_PDF)


if __name__ == "__main__":
    main()
