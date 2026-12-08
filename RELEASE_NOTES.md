# Release notes — v1.0.0 (proposed)

Initial research-artifact release for the manuscript *Reproducible Evaluation of DNN and SimpleRNN for DoS Detection: Multi-Seed Comparison and Prior-Shift Analysis of Oversampling*.

## Contents

- Four original V5 notebooks and run configuration records.
- 160 prediction archives, 160 consolidated primary-run and operating-point records, and the original per-preset CSVs.
- Post-hoc analysis of 80 saved-prediction runs, calibration and precision-recall evidence, and regenerated figures.
- Eight manuscript and three supplementary tables, independent validation scripts and permanent audit reports.
- Dataset acquisition sources and working-input SHA-256 fingerprints.

## Verification

All 160 independent SHA-256 checks passed. The maximum discrepancy from archived metrics was 2.7167773690439656e-09. The selected 48 reference means matched exactly; 558 table checks passed with zero discrepancies. See docs/VERIFIED_RESULTS.md and the successful workflow run 48139245128.

No new training was performed. This release supports saved-prediction reproduction and documents the original training procedure; independent full training reproduction is outside the verified scope. Regenerated PDFs are not asserted byte-identical to the original PDFs.

## Data and licensing

The original traffic datasets are not redistributed. Consult docs/DATASET_PROVENANCE.md and docs/DATASET_DISTRIBUTION_REVIEW.md for acquisition details and source obligations. Publication, code licensing and derived-artifact distribution are subject to author approval. Do not publish these proposed notes as a release until the release checklist is complete.
