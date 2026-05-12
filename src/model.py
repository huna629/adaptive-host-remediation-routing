"""Improved statistical model for adaptive remediation routing."""

from __future__ import annotations

from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline

from src.preprocessing import build_preprocessor


def build_adaptive_router(random_state: int = 42) -> Pipeline:
    """Build the improved adaptive routing model.

    The model learns nonlinear interactions among telemetry, fault type, and
    safety controls while remaining lightweight enough for laptop execution.
    """
    classifier = RandomForestClassifier(
        n_estimators=120,
        max_depth=8,
        min_samples_leaf=8,
        class_weight="balanced",
        random_state=random_state,
        n_jobs=-1,
    )
    return Pipeline(
        steps=[
            ("preprocessor", build_preprocessor()),
            ("classifier", classifier),
        ]
    )
