"""Visualization utilities for experiment outputs."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def plot_metric_comparison(metrics_df: pd.DataFrame, output_path: str | Path) -> None:
    """Create a bar chart comparing baseline and improved model metrics."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plot_df = metrics_df.set_index("model")[[
        "balanced_accuracy",
        "precision_auto",
        "recall_auto",
        "f1_auto",
        "false_auto_rate",
    ]]
    ax = plot_df.plot(kind="bar", figsize=(10, 5), rot=0)
    ax.set_ylim(0, 1)
    ax.set_ylabel("Metric value")
    ax.set_title("Remediation Routing: Baseline vs Adaptive Model")
    ax.legend(loc="lower right")
    plt.tight_layout()
    plt.savefig(output_path, dpi=140)
    plt.close()
