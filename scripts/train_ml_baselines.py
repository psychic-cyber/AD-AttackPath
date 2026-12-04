
import json
from pathlib import Path

import numpy as np
import pandas as pd

from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
from scipy.stats import spearmanr


ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "results" / "ml_multigraph_features.csv"
OUTPUT = ROOT / "results" / "ml_validation_results.json"

FEATURES = [
    "in_degree",
    "out_degree",
    "is_user",
    "is_group",
]

TARGET = "target_score"

MODELS = {
    "Mean Baseline": DummyRegressor(
        strategy="mean"
    ),
    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        min_samples_leaf=5,
        random_state=42,
        n_jobs=-1,
    ),
}


def evaluate_model(model, x, y):
    predictions = model.predict(x)

    mae = mean_absolute_error(y, predictions)
    rmse = np.sqrt(
        mean_squared_error(y, predictions)
    )

    if (
        np.unique(y).size > 1
        and np.unique(predictions).size > 1
    ):
        spearman = float(
            spearmanr(y, predictions).statistic
        )
    else:
        spearman = None

    return {
        "mae": float(mae),
        "rmse": float(rmse),
        "r2": float(r2_score(y, predictions)),
        "spearman": spearman,
    }


def main():
    df = pd.read_csv(DATASET)

    train = df[df["split"] == "train"]
    validation = df[df["split"] == "validation"]

    assert set(train["graph_id"]).isdisjoint(
        set(validation["graph_id"])
    )

    x_train = train[FEATURES]
    y_train = train[TARGET]

    x_validation = validation[FEATURES]
    y_validation = validation[TARGET]

    results = {}

    print("=== GRAPH-LEVEL ML VALIDATION ===")
    print("Training rows:", len(train))
    print("Validation rows:", len(validation))

    for name, model in MODELS.items():
        model.fit(x_train, y_train)

        metrics = evaluate_model(
            model,
            x_validation,
            y_validation,
        )

        results[name] = metrics

        print(f"\n{name}")
        print(f"MAE: {metrics['mae']:.6f}")
        print(f"RMSE: {metrics['rmse']:.6f}")
        print(f"R2: {metrics['r2']:.6f}")
        print(f"Spearman: {metrics['spearman']}")

    OUTPUT.write_text(
        json.dumps(results, indent=2),
        encoding="utf-8",
    )

    print("\nSaved:", OUTPUT)
    print("Held-out test graph was not used.")


if __name__ == "__main__":
    main()
