"""Preprocessing utilities for host remediation experiments."""

from __future__ import annotations

from typing import Tuple

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer

TARGET_COLUMN = "safe_to_auto_remediate"
CATEGORICAL_COLUMNS = ["fault_type", "region", "instance_family"]
NUMERIC_COLUMNS = [
    "cpu_util",
    "memory_util",
    "error_rate",
    "request_rate",
    "recent_restarts",
    "host_age_days",
    "maintenance_events_24h",
    "control_plane_latency_ms",
    "rollback_available",
    "cgroup_isolated",
    "firewall_protected",
]


def split_features_target(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:
    """Split a dataframe into feature matrix and target vector."""
    return df.drop(columns=[TARGET_COLUMN]), df[TARGET_COLUMN]


def build_preprocessor() -> ColumnTransformer:
    """Create a scikit-learn preprocessing pipeline.

    Numeric features are standardized. Categorical fields are one-hot encoded.
    """
    numeric_pipeline = Pipeline(steps=[("scaler", StandardScaler())])
    categorical_pipeline = Pipeline(
        steps=[("onehot", OneHotEncoder(handle_unknown="ignore"))]
    )

    return ColumnTransformer(
        transformers=[
            ("num", numeric_pipeline, NUMERIC_COLUMNS),
            ("cat", categorical_pipeline, CATEGORICAL_COLUMNS),
        ]
    )


def make_train_test_split(
    df: pd.DataFrame,
    test_size: float = 0.25,
    random_state: int = 42,
):
    """Return stratified train/test splits for reproducible evaluation."""
    x, y = split_features_target(df)
    return train_test_split(
        x,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )
