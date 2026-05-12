"""Evaluation helpers for remediation routing models."""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Dict

import numpy as np
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
    confusion_matrix,
)


@dataclass
class EvaluationResult:
    """Container for metrics used in the experiment."""

    accuracy: float
    balanced_accuracy: float
    precision_auto: float
    recall_auto: float
    f1_auto: float
    false_auto_rate: float
    roc_auc: float

    def to_dict(self) -> Dict[str, float]:
        return asdict(self)


def evaluate_predictions(y_true, y_pred, y_score=None) -> EvaluationResult:
    """Evaluate predictions with safety-oriented metrics.

    ``false_auto_rate`` measures the fraction of unsafe cases incorrectly routed
    to automatic remediation. Lower is better.
    """
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=[0, 1]).ravel()
    false_auto_rate = fp / (fp + tn) if (fp + tn) else 0.0

    if y_score is None:
        y_score = y_pred

    try:
        roc_auc = roc_auc_score(y_true, y_score)
    except ValueError:
        roc_auc = np.nan

    return EvaluationResult(
        accuracy=accuracy_score(y_true, y_pred),
        balanced_accuracy=balanced_accuracy_score(y_true, y_pred),
        precision_auto=precision_score(y_true, y_pred, zero_division=0),
        recall_auto=recall_score(y_true, y_pred, zero_division=0),
        f1_auto=f1_score(y_true, y_pred, zero_division=0),
        false_auto_rate=false_auto_rate,
        roc_auc=roc_auc,
    )


def evaluate_model(model, x_test, y_test) -> EvaluationResult:
    """Evaluate a fitted model or rule-based router."""
    y_pred = model.predict(x_test)
    y_score = None
    if hasattr(model, "predict_proba"):
        y_score = model.predict_proba(x_test)[:, 1]
    return evaluate_predictions(y_test, y_pred, y_score)
