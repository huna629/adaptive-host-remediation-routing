"""Baseline remediation router.

The baseline encodes a hand-written operational policy. It is intentionally
simple: it avoids auto-remediation when telemetry suggests high risk, otherwise
it routes the event to automated remediation.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


class RuleBasedRemediationRouter:
    """A transparent threshold-based baseline classifier."""

    def fit(self, x: pd.DataFrame, y=None):
        """No-op fit method for scikit-learn-like compatibility."""
        return self

    def predict(self, x: pd.DataFrame) -> np.ndarray:
        """Predict 1 for safe auto-remediation and 0 for manual review."""
        risky = (
            (x["cpu_util"] > 88)
            | (x["memory_util"] > 88)
            | (x["error_rate"] > 0.12)
            | (x["recent_restarts"] >= 3)
            | (x["maintenance_events_24h"] >= 4)
            | (x["control_plane_latency_ms"] > 180)
            | (x["rollback_available"] == 0)
        )
        return (~risky).astype(int).to_numpy()

    def predict_proba(self, x: pd.DataFrame) -> np.ndarray:
        """Return coarse probabilities for compatibility with evaluation code."""
        pred = self.predict(x)
        confidence = np.where(pred == 1, 0.68, 0.32)
        return np.column_stack([1 - confidence, confidence])
