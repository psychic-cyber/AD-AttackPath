
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]

INPUT = ROOT / "results" / "ranking_stability.csv"

OUTPUT_DIR = ROOT / "results" / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

PNG = OUTPUT_DIR / "reachability_loss.png"
PDF = OUTPUT_DIR / "reachability_loss.pdf"


def main():
    df = pd.read_csv(INPUT)

    print("=== AVAILABLE COLUMNS ===")
    print(df.columns.tolist())

    required = {
        "missing_rate",
        "mean_reachability_loss",
    }

    if not required.issubset(df.columns):
        raise ValueError(
            f"Missing columns: {required - set(df.columns)}"
        )

    summary = (
        df.groupby("missing_rate")["mean_reachability_loss"]
        .agg(["mean", "std"])
        .reset_index()
    )

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.errorbar(
        summary["missing_rate"] * 100,
        summary["mean"],
        yerr=summary["std"].fillna(0),
        marker="o",
        capsize=4,
    )

    ax.set_xlabel("Missing relationships (%)")
    ax.set_ylabel("Reachability loss")
    ax.set_title(
        "Privileged-Target Reachability Loss "
        "Under Incomplete Visibility"
    )

    ax.set_xticks([0, 10, 20, 30, 40])
    ax.set_ylim(bottom=0)

    ax.grid(True, alpha=0.25)

    fig.tight_layout()

    fig.savefig(PNG, dpi=300, bbox_inches="tight")
    fig.savefig(PDF, bbox_inches="tight")

    plt.close(fig)

    print("\n=== REACHABILITY FIGURE ===")
    print(summary.to_string(index=False))
    print("PNG:", PNG)
    print("PDF:", PDF)


if __name__ == "__main__":
    main()
