
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error


ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "results" / "ml_multigraph_enhanced.csv"
OUTPUT = ROOT / "results" / "ml_enhanced_validation.json"

FEATURES = [
    "in_degree",
    "out_degree",
    "is_user",
    "is_group",
    "observed_score",
    "observed_reachable_targets",
    "observed_nearest_distance",
]


def metrics(y_true, y_pred):
    y_true = np.asarray(y_true, dtype=float)
    y_pred = np.asarray(y_pred, dtype=float)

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

    # Exclude 0% visibility from primary evaluation.
    df = df[df["missing_rate"] > 0].copy()

    train = df[df["split"] == "train"]
    validation = df[df["split"] == "validation"]

    assert set(train.graph_id).isdisjoint(
        set(validation.graph_id)
    )

    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        min_samples_leaf=5,
        random_state=42,
        n_jobs=-1,
    )

    model.fit(
        train[FEATURES],
        train["target_score"],
    )

    actual = validation["target_score"].to_numpy()
    predicted = model.predict(validation[FEATURES])
    observed = validation["observed_score"].to_numpy()

    results = {
        "model": "Enhanced Random Forest",
        "train_graphs": sorted(train.graph_id.unique()),
        "validation_graphs": sorted(
            validation.graph_id.unique()
        ),
        "missing_rates": [0.1, 0.2, 0.3, 0.4],
        "enhanced_rf": metrics(actual, predicted),
        "observed_structural_baseline": metrics(
            actual, observed
        ),
    }

    print("=== ENHANCED ML VALIDATION ===")
    print("Training rows:", len(train))
    print("Validation rows:", len(validation))

    for name in [
        "enhanced_rf",
        "observed_structural_baseline",
    ]:
        print(f"\n{name}")
        for key, value in results[name].items():
            print(f"{key}: {value}")

    OUTPUT.write_text(
        json.dumps(results, indent=2),
        encoding="utf-8",
    )

    print("\nSaved:", OUTPUT)
    print("Held-out test graph was not evaluated.")


if __name__ == "__main__":
    main()
