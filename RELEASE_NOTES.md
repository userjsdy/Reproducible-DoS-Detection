# Release notes — v1.0.0 (proposed)

Initial research-artifact release for the manuscript *Reproducible Evaluation of DNN and SimpleRNN for DoS Detection: Multi-Seed Comparison and Prior-Shift Analysis of Oversampling*.

## Contents

- Four original V5 notebooks and run configuration records.
- 160 prediction archives, 160 consolidated primary-run and operating-point records, and the original per-preset CSVs.
- Post-hoc analysis of 80 saved-prediction runs, calibration and precision-recall evidence, and regenerated figures.
- Eight manuscript and three supplementary tables, independent validation scripts and permanent audit reports.
- Dataset acquisition sources and working-input SHA-256 fingerprints.

## Verification

All 160 independent SHA-256 checks passed. The maximum discrepancy from archived metrics was 2.7167773690439656e-09: the largest absolute difference between metrics recomputed from saved predictions and the original per-run CSV metrics, across 160 prediction archives. It occurs for UNSW_NB15 / B_SMOTE / DNN / seed 123, as recorded in verified_outputs/audit_output/npz_verification.csv. The acceptance tolerance is 1e-6. The enhanced verification report from workflow run 48753342717 identifies the metric as Brier score: archived 0.0187537101256824 versus recomputed 0.01875370740890503. See docs/PREDICTION_VERIFICATION.md for the scope and evidence. The selected 48 reference means matched exactly; 558 table checks passed with zero discrepancies. See docs/VERIFIED_RESULTS.md and the successful workflow run 48139245128.

No new training was performed. This release supports saved-prediction reproduction and documents the original training procedure; independent full training reproduction is outside the verified scope. Regenerated PDFs are not asserted byte-identical to the original PDFs.

## Data and licensing

The original traffic datasets are not redistributed. Consult docs/DATASET_PROVENANCE.md and docs/DATASET_DISTRIBUTION_REVIEW.md for acquisition details and source obligations. Original code is licensed under MIT and original data artifacts under CC BY-NC-SA 4.0, subject to applicable source terms. See LICENSE and LICENSE-DATA. Publish only after supervisor review and enabling the repository in Zenodo.
