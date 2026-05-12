# Methodology

## Narrow problem definition

The prototype studies a binary routing decision for host events in distributed systems:

- `1`: safe to route to automatic remediation
- `0`: route to manual investigation

The goal is to compare a simple operational baseline with a lightweight learned model under the same synthetic data conditions.

## Synthetic data design

The data generator creates host events with features that are plausible for a host-management or control-plane reliability context:

- resource pressure: CPU and memory utilization,
- failure signals: error rate, recent restarts, control-plane latency,
- operational context: fault type, region, instance family, host age,
- safety controls: rollback availability, CPU isolation, firewall protection,
- maintenance context: recent maintenance events.

The target label is generated from a hidden risk function with noise. This is useful for reproducible experimentation because the true data-generating process is controlled, but it is not evidence of real-world performance.

## Baseline method

The baseline is a transparent rule-based router. It routes events to manual review if any high-risk threshold is triggered, such as very high CPU, very high memory, elevated error rate, repeated restarts, high latency, many recent maintenance events, or lack of rollback availability.

This baseline reflects a common operational style: simple thresholds are easy to audit but may miss interactions among signals.

## Improved method

The improved method is a random forest classifier using standardized numeric features and one-hot encoded categorical features. It is selected because it can learn nonlinear feature interactions while remaining lightweight and easy to run on a laptop.

The model is not presented as the best possible approach. It is a practical research baseline for comparing adaptive routing against fixed thresholds.

## Evaluation

The experiment uses a stratified train/test split with a fixed random seed. Metrics include:

- accuracy,
- balanced accuracy,
- precision for automatic remediation,
- recall for automatic remediation,
- F1 score,
- ROC-AUC,
- false auto-remediation rate.

The most safety-relevant metric is false auto-remediation rate: among events that should be manually reviewed, how many were incorrectly routed to automation?

## Reproducibility

Run from the repository root:

```bash
python experiments/run_experiment.py
```

The script writes:

- `data/synthetic_host_events.csv`,
- `outputs/metrics.csv`,
- `outputs/metric_comparison.png`.
