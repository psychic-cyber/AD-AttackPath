
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error


ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "results" / "ml_multigraph_enhanced.csv"
OUTPUT = ROOT / "results" / "ml_final_test_results.json"
DETAILS = ROOT / "results" / "ml_final_per_mask.csv"

FEATURES = [
    "in_degree",
    "out_degree",
    "is_user",
    "is_group",
    "observed_score",
    "observed_reachable_targets",
    "observed_nearest_distance",
]


def calculate_metrics(actual, predicted):
    actual = np.asarray(actual, dtype=float)
    predicted = np.asarray(predicted, dtype=float)

    if (
        np.unique(actual).size > 1
        and np.unique(predicted).size > 1
    ):
        correlation = float(
            spearmanr(actual, predicted).statistic
        )
    else:
        correlation = None

    return {
        "mae": float(mean_absolute_error(actual, predicted)),
        "rmse": float(
            np.sqrt(mean_squared_error(actual, predicted))
        ),
        "spearman": correlation,
    }


def main():
    df = pd.read_csv(DATASET)

    # Primary evaluation excludes the complete-visibility case.
    df = df[df["missing_rate"] > 0].copy()

    train = df[df["split"] == "train"].copy()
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

    test["ml_prediction"] = model.predict(test[FEATURES])

    actual = test["target_score"].to_numpy()
    observed = test["observed_score"].to_numpy()
    ml_predicted = test["ml_prediction"].to_numpy()

    results = {
        "experiment": "held_out_graph_evaluation",
        "train_graphs": sorted(train.graph_id.unique().tolist()),
        "test_graph": "vul_1k_seed5",
        "missing_rates": [0.1, 0.2, 0.3, 0.4],
        "observed_structural_baseline": calculate_metrics(
            actual, observed
        ),
        "enhanced_random_forest": calculate_metrics(
            actual, ml_predicted
        ),
    }

    rows = []

    for (rate, seed), group in test.groupby(
        ["missing_rate", "mask_seed"]
    ):
        y = group["target_score"].to_numpy()

        for name, column in [
            ("Structural Baseline", "observed_score"),
            ("Enhanced Random Forest", "ml_prediction"),
        ]:
            metrics = calculate_metrics(
                y, group[column].to_numpy()
            )

            rows.append({
                "missing_rate": float(rate),
                "mask_seed": int(seed),
                "model": name,
                **metrics,
            })

    OUTPUT.write_text(
        json.dumps(results, indent=2),
        encoding="utf-8",
    )

    pd.DataFrame(rows).to_csv(DETAILS, index=False)

    print("=== FINAL HELD-OUT GRAPH EVALUATION ===")
    print("Train graphs:", results["train_graphs"])
    print("Test graph:", results["test_graph"])
    print("Training rows:", len(train))
    print("Test rows:", len(test))

    for name in [
        "observed_structural_baseline",
        "enhanced_random_forest",
    ]:
        print(f"\n{name}")
        for metric, value in results[name].items():
            print(f"{metric}: {value}")

    print("\nSaved:", OUTPUT)
    print("Per-mask results:", DETAILS)


if __name__ == "__main__":
    main()
