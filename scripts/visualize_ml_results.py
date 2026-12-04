
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]

INPUT = ROOT / "results" / "ml_final_per_mask.csv"
OUTPUT = ROOT / "results" / "figures" / "ml_comparison.png"


def main():
    df = pd.read_csv(INPUT)

    OUTPUT.parent.mkdir(
        parents=True, exist_ok=True
    )

    fig, ax = plt.subplots(figsize=(8, 5))

    for model, group in df.groupby("model"):
        summary = (
            group.groupby("missing_rate")["mae"]
            .agg(["mean", "std"])
            .reset_index()
        )

        ax.errorbar(
            summary["missing_rate"] * 100,
            summary["mean"],
            yerr=summary["std"],
            marker="o",
            capsize=4,
            label=model,
        )

    ax.set_xlabel("Missing relationships (%)")
    ax.set_ylabel("Mean absolute error")
    ax.set_title(
        "Structural Baseline vs Machine Learning"
    )

    ax.set_xticks([10, 20, 30, 40])
    ax.grid(True, alpha=0.25)
    ax.legend()

    fig.tight_layout()

    fig.savefig(
        OUTPUT,
        dpi=300,
        bbox_inches="tight",
    )

    plt.close(fig)

    print("=== ML COMPARISON FIGURE ===")
    print("Saved:", OUTPUT)


if __name__ == "__main__":
    main()
