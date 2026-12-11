# Understanding saved-prediction verification

`python scripts/verify_predictions.py` checks the inventory of 160 NPZ files, byte size and Git blob SHA-1, independent Stage-1 SHA-256 where recorded, dataset/preset/model/seed metadata, split hashes and counts, binary labels, finite probabilities in [0,1], disjoint validation/test indices, and matching splits across models and presets for each dataset/seed. It recomputes confusion counts, recall, FPR, precision, macro-F1, average precision (pr_auc), Brier score, and descriptive test TPR at FPR 1%. Each is compared with the archived per-run CSV at absolute tolerance 1e-6. `scripts/check_independent_hashes.py` separately checks all 160 NPZ SHA-256 values against independent source references. Neither script retrains models or proves independent raw-data training reproduction.

## Origin of 2.7167773690439656e-09

The historical `verified_outputs/audit_output/npz_verification.csv` records this maximum absolute metric discrepancy for `UNSW_NB15__B_SMOTE__DNN__seed123__scores.npz` (historical directory `results V5`). The difference is the maximum over the recomputed metrics and all 160 archives, not a p-value or model performance metric. The historical report does not identify which metric attained the maximum. The revised script adds the metric name, archived and recomputed values, and tolerance to the newly generated audit CSV, without changing any metric formula, threshold or acceptance criterion. The archived historical audit is retained unchanged. 
## Confirmed revised audit

The [successful workflow run 48753342717](https://github.com/userjsdy/Reproducible-DoS-Detection-/actions/runs/48753342717), tested commit `0d9610d745080b4852a3a7c69182ccde8441993a`, produced the enhanced audit. The maximum is the **Brier score** for UNSW-NB15 / B_SMOTE / DNN / seed 123:

- Archived: `0.0187537101256824`
- Recomputed: `0.01875370740890503`
- Absolute difference: `2.7167773690439656e-09`
- Tolerance: `1e-6`; PASS.

This identifies the metric and the two values; the numerical cause has not been independently isolated. No inference about the cause is needed to establish that the tolerance was met. The downloaded workflow artifact also confirms 160/160 independent SHA-256 checks and 558/558 table checks passed.
