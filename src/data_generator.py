"""Synthetic data generation for host remediation routing experiments.

The generated dataset imitates fleet-management telemetry at a coarse level:
hosts report operational metrics, a suspected fault type, and whether an
immediate remediation action would be safe. The data is synthetic and does not
represent any real production system.
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd

FAULT_TYPES = ["cpu_spike", "memory_pressure", "network_drop", "stale_record", "config_drift"]
REGIONS = [f"region_{i:02d}" for i in range(1, 9)]
INSTANCE_FAMILIES = ["compute", "memory", "storage", "general"]


def generate_synthetic_host_events(
    n_samples: int = 6000,
    random_state: int = 42,
    output_path: Optional[str | Path] = None,
) -> pd.DataFrame:
    """Generate synthetic host events with labels for safe remediation.

    Parameters
    ----------
    n_samples:
        Number of synthetic host events to generate.
    random_state:
        Seed for reproducibility.
    output_path:
        Optional CSV path to write the generated data.

    Returns
    -------
    pandas.DataFrame
        Synthetic dataset with telemetry features and binary target
        ``safe_to_auto_remediate``.
    """
    rng = np.random.default_rng(random_state)

    fault_type = rng.choice(FAULT_TYPES, n_samples, p=[0.24, 0.22, 0.18, 0.18, 0.18])
    region = rng.choice(REGIONS, n_samples)
    instance_family = rng.choice(INSTANCE_FAMILIES, n_samples, p=[0.30, 0.25, 0.20, 0.25])

    cpu_util = np.clip(rng.normal(45, 22, n_samples), 0, 100)
    memory_util = np.clip(rng.normal(52, 20, n_samples), 0, 100)
    error_rate = np.clip(rng.gamma(shape=1.5, scale=0.025, size=n_samples), 0, 0.35)
    request_rate = np.clip(rng.lognormal(mean=8.0, sigma=0.55, size=n_samples), 100, 25000)
    recent_restarts = rng.poisson(lam=0.4, size=n_samples)
    host_age_days = rng.integers(1, 1800, n_samples)
    maintenance_events_24h = rng.poisson(lam=0.8, size=n_samples)
    control_plane_latency_ms = np.clip(rng.normal(75, 35, n_samples), 10, 400)
    rollback_available = rng.binomial(1, 0.82, n_samples)
    cgroup_isolated = rng.binomial(1, 0.55, n_samples)
    firewall_protected = rng.binomial(1, 0.78, n_samples)

    # Fault-specific shifts make the classification task non-trivial.
    cpu_util += np.where(fault_type == "cpu_spike", rng.normal(18, 8, n_samples), 0)
    memory_util += np.where(fault_type == "memory_pressure", rng.normal(20, 9, n_samples), 0)
    error_rate += np.where(fault_type == "network_drop", rng.gamma(1.3, 0.025, n_samples), 0)
    maintenance_events_24h += np.where(fault_type == "stale_record", rng.poisson(1.2, n_samples), 0)
    control_plane_latency_ms += np.where(fault_type == "config_drift", rng.normal(18, 15, n_samples), 0)

    cpu_util = np.clip(cpu_util, 0, 100)
    memory_util = np.clip(memory_util, 0, 100)
    error_rate = np.clip(error_rate, 0, 0.50)
    control_plane_latency_ms = np.clip(control_plane_latency_ms, 10, 500)

    # Latent risk score: high risk means manual investigation is preferred.
    risk = (
        0.030 * cpu_util
        + 0.033 * memory_util
        + 7.0 * error_rate
        + 0.009 * control_plane_latency_ms
        + 0.55 * recent_restarts
        + 0.35 * maintenance_events_24h
        - 0.90 * rollback_available
        - 0.45 * cgroup_isolated
        - 0.30 * firewall_protected
        + np.where(fault_type == "network_drop", 0.45, 0)
        + np.where(fault_type == "stale_record", -0.25, 0)
        + np.where(instance_family == "memory", 0.15, 0)
        + rng.normal(0, 0.75, n_samples)
    )

    threshold = np.quantile(risk, 0.58)
    safe_to_auto_remediate = (risk < threshold).astype(int)

    df = pd.DataFrame(
        {
            "fault_type": fault_type,
            "region": region,
            "instance_family": instance_family,
            "cpu_util": cpu_util.round(2),
            "memory_util": memory_util.round(2),
            "error_rate": error_rate.round(4),
            "request_rate": request_rate.round(1),
            "recent_restarts": recent_restarts,
            "host_age_days": host_age_days,
            "maintenance_events_24h": maintenance_events_24h,
            "control_plane_latency_ms": control_plane_latency_ms.round(2),
            "rollback_available": rollback_available,
            "cgroup_isolated": cgroup_isolated,
            "firewall_protected": firewall_protected,
            "safe_to_auto_remediate": safe_to_auto_remediate,
        }
    )

    if output_path is not None:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(output_path, index=False)

    return df


if __name__ == "__main__":
    generate_synthetic_host_events(output_path="data/synthetic_host_events.csv")
