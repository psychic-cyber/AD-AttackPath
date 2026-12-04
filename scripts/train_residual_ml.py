
import json
from pathlib import Path

import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
from scipy.stats import spearmanr


ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "results" / "ml_multigraph_enhanced.csv"
OUTPUT = ROOT / "results" / "ml_residual_validation.json"

FEATURES = [
    "in_degree",
    "out_degree",
    "is_user",
    "is_group",
    "observed_score",
    "observed_reachable_targets",
    "observed_nearest_distance",
]


def evaluate(y_true, y_pred):
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)

    if (
        np.unique(y_true).size > 1
        and np.unique(y_pred).size > 1
    ):
        correlation = float(
            spearmanr(y_true, y_pred).statistic
        )
    else:
        correlation = None

    return {
        "mae": float(mean_absolute_error(y_true, y_pred)),
        "rmse": float(
            np.sqrt(mean_squared_error(y_true, y_pred))
        ),
        "spearman": correlation,
    }


def main():
    df = pd.read_csv(DATASET)
    df = df[df["missing_rate"] > 0].copy()

    train = df[df["split"] == "train"].copy()
    validation = df[df["split"] == "validation"].copy()

    assert set(train.graph_id).isdisjoint(
        set(validation.graph_id)
    )

    train["residual"] = (
        train["target_score"]
        - train["observed_score"]
    )

    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=8,
        min_samples_leaf=10,
        random_state=42,
        n_jobs=-1,
    )

    model.fit(
        train[FEATURES],
        train["residual"],
    )

    predicted_residual = model.predict(
        validation[FEATURES]
    )

    observed = validation["observed_score"].to_numpy()
    actual = validation["target_score"].to_numpy()

    corrected = observed + predicted_residual

    # Reference scores lie within [0, 2].
    corrected = np.clip(corrected, 0.0, 2.0)

    results = {
        "observed_baseline": evaluate(actual, observed),
        "residual_random_forest": evaluate(
            actual, corrected
        ),
    }

    print("=== RESIDUAL ML VALIDATION ===")
    print("Train rows:", len(train))
    print("Validation rows:", len(validation))

    for name, values in results.items():
        print(f"\n{name}")
        for metric, value in values.items():
            print(f"{metric}: {value}")

    OUTPUT.write_text(
        json.dumps(results, indent=2),
        encoding="utf-8",
    )

    print("\nSaved:", OUTPUT)
    print("Held-out test graph remains untouched.")


if __name__ == "__main__":
    main()
