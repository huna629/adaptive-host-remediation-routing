# Limitations

This repository is intentionally narrow and synthetic. Its limitations are important:

1. **Synthetic labels**: The target is generated from a latent-risk formula, not from real incident outcomes.
2. **Simplified telemetry**: Real distributed systems have delayed, missing, correlated, and sometimes contradictory telemetry.
3. **No production validation**: Results only demonstrate behavior under the simulated setup.
4. **No rollout system**: The prototype does not implement staged deployments, canary analysis, rollback orchestration, or approval workflows.
5. **Limited model comparison**: Only one baseline and one improved method are included to keep the project focused.
6. **No fairness or regional policy analysis**: Region is included as an operational feature, but the prototype does not study policy constraints or fairness concerns.
7. **No causal claims**: The model learns associations in synthetic data. It should not be interpreted causally.

## Appropriate interpretation

A successful run shows that the person can define a small research question, create a reproducible dataset, implement baseline and improved methods, evaluate them with relevant metrics, and document the tradeoffs. It does not show that the approach should be deployed in real infrastructure.
