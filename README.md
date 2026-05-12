# Adaptive Host Remediation Routing

A focused research prototype for evaluating whether lightweight telemetry-driven models can improve host remediation routing decisions in large distributed systems.

## Project overview

This repository studies a narrow systems reliability problem: given synthetic host telemetry and operational safeguards, should a host event be routed to automatic remediation or manual investigation?

The project includes:

- a synthetic data generator for host-management events,
- a transparent rule-based baseline,
- an improved adaptive model using a lightweight random forest,
- evaluation metrics emphasizing both model quality and operational safety,
- a reproducible experiment script,
- documentation of methodology, limitations, and research positioning.

This is a research prototype, not a production remediation system.

## Research problem

Large distributed platforms often receive many host-level signals: CPU pressure, memory pressure, network errors, stale metadata, rollout state, rollback availability, and safety controls. A common engineering question is whether an event is safe enough for automated remediation or should be escalated for manual review.

This prototype asks:

> Can a lightweight adaptive model reduce unsafe automatic remediation decisions while maintaining useful automation coverage, compared with a simple hand-written threshold policy?

## Why the topic matters

Automated remediation can reduce operational load, but incorrect automation can amplify incidents. The small research question here is not how to build a full fleet-management product. Instead, it isolates one decision point: routing host events based on telemetry and available safeguards.

The prototype is intentionally laptop-scale and reproducible, using synthetic data rather than private operational data.

## Repository structure

```text
adaptive-host-remediation-routing/
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── data_generator.py
│   ├── preprocessing.py
│   ├── baseline.py
│   ├── model.py
│   ├── evaluation.py
│   └── visualization.py
├── experiments/
│   └── run_experiment.py
├── docs/
│   ├── methodology.md
│   ├── limitations.md
│   └── research_positioning.md
└── tests/
    └── test_basic.py
```

Generated files after running the experiment:

```text
data/synthetic_host_events.csv
outputs/metrics.csv
outputs/metric_comparison.png
```

## Installation

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Quick start

Run the full experiment from the repository root:

```bash
python experiments/run_experiment.py
```

Run tests:

```bash
pytest
```

## Methodology summary

1. Generate synthetic host events with telemetry features such as CPU utilization, memory utilization, error rate, recent restarts, control-plane latency, rollback availability, cgroup isolation, firewall protection, fault type, region, and instance family.
2. Label events as safe or unsafe for automatic remediation using a hidden latent-risk function with noise.
3. Evaluate a rule-based threshold baseline.
4. Train and evaluate a random forest model over the same train/test split.
5. Compare accuracy, balanced accuracy, precision, recall, F1 score, ROC-AUC, and false auto-remediation rate.

The safety-oriented metric is `false_auto_rate`: the fraction of unsafe cases incorrectly routed to automatic remediation. Lower values are better.

## Example output

A typical run prints a table similar to:

```text
Generated dataset: data/synthetic_host_events.csv
Saved metrics: outputs/metrics.csv
                 model  accuracy  balanced_accuracy  precision_auto  recall_auto  f1_auto  false_auto_rate  roc_auc
   rule_based_baseline    0.6400             0.6260          0.6400       0.8500   0.7300           0.5980   0.6260
 adaptive_random_forest    0.8200             0.8100          0.8200       0.8500   0.8350           0.2350   0.9000
```

Exact numbers may vary slightly by package version, but the script fixes the random seed.

## Limitations

- The dataset is synthetic and cannot validate production behavior.
- The labels are derived from a simulated latent-risk process, not real incident outcomes.
- The random forest is used for lightweight experimentation, not as a deployment recommendation.
- The prototype does not include online learning, causal analysis, rollout controls, or human-in-the-loop review workflows.
- The experiment assumes reasonably clean telemetry and does not model missing data, adversarial signals, or long-tail regional incidents.

See `docs/limitations.md` for more detail.

## Future work

- Add missing-data and delayed-telemetry scenarios.
- Evaluate calibration for routing thresholds.
- Compare against interpretable generalized additive models or monotonic tree constraints.
- Add cost-sensitive metrics for different remediation failure modes.
- Simulate rollout waves and rollback-aware decision policies.

## Disclaimer

This repository is a research prototype for demonstrating reproducible technical implementation. It is not intended for production operations, security enforcement, or automated remediation in any real infrastructure environment.
