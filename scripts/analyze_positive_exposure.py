
import json
from pathlib import Path

import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
)


ROOT = Path(__file__).resolve().parents[1]

DATASET = ROOT / "results" / "ml_multigraph_enhanced.csv"

OUTPUT = ROOT / "results" / "positive_exposure_analysis.json"
DETAILS = ROOT / "results" / "positive_exposure_per_mask.csv"

FEATURES = [
    "in_degree",
    "out_degree",
    "is_user",
    "is_group",
    "observed_score",
    "observed_reachable_targets",
    "observed_nearest_distance",
]

MODELS = {
    "Structural Baseline": "observed_score",
    "Enhanced Random Forest": "ml_prediction",
}


def calculate_metrics(actual, predicted):
    actual = np.asarray(actual, dtype=float)
    predicted = np.asarray(predicted, dtype=float)

    positive = actual > 0
    negative = ~positive

    actual_binary = positive.astype(int)
    predicted_binary = (predicted > 0).astype(int)

    tn, fp, fn, tp = confusion_matrix(
        actual_binary,
        predicted_binary,
        labels=[0, 1],
    ).ravel()

    return {
        "positive_mae": float(
            mean_absolute_error(
                actual[positive],
                predicted[positive],
            )
        ),
        "zero_mae": float(
            mean_absolute_error(
                actual[negative],
                predicted[negative],
            )
        ),
        "precision": float(
            precision_score(
                actual_binary,
                predicted_binary,
                zero_division=0,
            )
        ),
        "recall": float(
            recall_score(
                actual_binary,
                predicted_binary,
                zero_division=0,
            )
        ),
        "f1": float(
            f1_score(
                actual_binary,
                predicted_binary,
                zero_division=0,
            )
        ),
        "false_positive_rate": (
            float(fp / (fp + tn))
            if (fp + tn) else None
        ),
        "tp": int(tp),
        "fp": int(fp),
        "tn": int(tn),
        "fn": int(fn),
    }


def main():
    df = pd.read_csv(DATASET)
    df = df[df["missing_rate"] > 0].copy()

    train = df[df["split"] == "train"]
    test = df[df["split"] == "test"].copy()

    assert set(train.graph_id).isdisjoint(
        set(test.graph_id)
    )
    assert set(test.graph_id) == {"vul_1k_seed5"}

    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        min_samples_leaf=5,
        random_state=42,
        n_jobs=-1,
    )

    model.fit(train[FEATURES], train["target_score"])

    test["ml_prediction"] = model.predict(
        test[FEATURES]
    )

    results = {}
    rows = []

    print("=== POSITIVE EXPOSURE ANALYSIS ===")

    for model_name, column in MODELS.items():
        results[model_name] = calculate_metrics(
            test["target_score"],
            test[column],
        )

        print(f"\n{model_name}")

        for key, value in results[model_name].items():
            print(f"{key}: {value}")

        for (rate, seed), group in test.groupby(
            ["missing_rate", "mask_seed"]
        ):
            metrics = calculate_metrics(
                group["target_score"],
                group[column],
            )

            rows.append({
                "model": model_name,
                "missing_rate": float(rate),
                "mask_seed": int(seed),
                **metrics,
            })

    OUTPUT.write_text(
        json.dumps(results, indent=2),
        encoding="utf-8",
    )

    pd.DataFrame(rows).to_csv(
        DETAILS, index=False
    )

    print("\n=== ANALYSIS COMPLETE ===")
    print("Saved:", OUTPUT)
    print("Per-mask results:", DETAILS)


if __name__ == "__main__":
    main()
