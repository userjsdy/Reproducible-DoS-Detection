# Consolidated V5 run logs

Generated from the eight authoritative `results V5/*_runs.csv` files (historical folder name) at source commit `526e696027f8fd62048ed8c0f6c7c8898c837482`.

- `v5_all_runs_thr05_160.csv`: all 160 unique dataset/preset/model/seed records at threshold 0.5; preserves source fields.
- `v5_summary_16_groups.csv`: 16 groups, 10 matched seeds each; arithmetic mean and sample SD (n-1). Metrics are unit-scale, not percentages. `pr_auc` denotes average precision, not trapezoidal PR-AUC.
- Rebuild: `python scripts/consolidate_v5.py` (Python standard library only).

The source exports are unchanged. This consolidation does not claim to regenerate predictions, validate the binary NPZ files, or reproduce post-hoc calibration. The exact validation threshold and descriptive test TPR at FPR 1% are distinct. Test TPR at common FPR is not a deployment threshold.

Original partial aggregate exports are not treated as the complete 160-run population. No additional training runs are counted.
