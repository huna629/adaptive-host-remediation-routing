"""Run the reproducible remediation routing experiment.

Usage from repository root:
    python experiments/run_experiment.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.baseline import RuleBasedRemediationRouter
from src.data_generator import generate_synthetic_host_events
from src.evaluation import evaluate_model
from src.model import build_adaptive_router
from src.preprocessing import make_train_test_split
from src.visualization import plot_metric_comparison


def main() -> None:
    output_dir = ROOT / "outputs"
    data_dir = ROOT / "data"
    output_dir.mkdir(exist_ok=True)
    data_dir.mkdir(exist_ok=True)

    data_path = data_dir / "synthetic_host_events.csv"
    df = generate_synthetic_host_events(n_samples=6000, random_state=42, output_path=data_path)

    x_train, x_test, y_train, y_test = make_train_test_split(df, random_state=42)

    baseline = RuleBasedRemediationRouter().fit(x_train, y_train)
    adaptive = build_adaptive_router(random_state=42)
    adaptive.fit(x_train, y_train)

    results = []
    for name, model in [
        ("rule_based_baseline", baseline),
        ("adaptive_random_forest", adaptive),
    ]:
        metrics = evaluate_model(model, x_test, y_test).to_dict()
        metrics["model"] = name
        results.append(metrics)

    metrics_df = pd.DataFrame(results)[
        [
            "model",
            "accuracy",
            "balanced_accuracy",
            "precision_auto",
            "recall_auto",
            "f1_auto",
            "false_auto_rate",
            "roc_auc",
        ]
    ]
    metrics_path = output_dir / "metrics.csv"
    metrics_df.to_csv(metrics_path, index=False)
    plot_metric_comparison(metrics_df, output_dir / "metric_comparison.png")

    print("Generated dataset:", data_path)
    print("Saved metrics:", metrics_path)
    print(metrics_df.round(4).to_string(index=False))


if __name__ == "__main__":
    main()
