# Reproduction guide

## Scope
The paper contains eight dataset/preset combinations, two architectures, ten matched seeds (160 primary runs). The saved-prediction analysis does not retrain any models. Original V5 training logic and experimental data remain unchanged; notebook paths are configurable. Do not execute Python with optimization (-O), which disables assertions.

## Reproduce saved-prediction analysis
Use Python 3.13.5, the recorded Stage-1 environment, and a fresh virtual environment. From the repository root:
```sh
python -m pip install -r posthoc/requirements.txt
python scripts/consolidate_v5.py
python scripts/consolidate_operating_points.py
python scripts/verify_predictions.py
python scripts/check_independent_hashes.py
python posthoc/posthoc_analysis.py --source "results_v5" --output posthoc_recomputed
python scripts/check_posthoc_reference.py
python scripts/validate_manuscript_tables.py
python manuscript_assets/build_figures.py --posthoc posthoc_recomputed --v5 "results_v5" --output figures_recomputed
```
Matplotlib installs Pillow as a dependency; the figure script uses Pillow to report dimensions and DPI. Compare all numeric outputs with the archived Stage-1 evidence and manuscript tables before releasing. Compare numeric data rather than PDF byte hashes across rendering environments. Do not claim the checks passed until the commands execute successfully. The 11 presentation-level tables are frozen references. The independent validator checks their numbers against the logs and regenerated evidence; architecture and trained-model identity checks use source-code and archived evidence, not retraining.

## Training reproduction
The V5 notebooks support configurable DRIVE_MOUNT, PROJECT_ROOT and RESULTS_DIR paths. See notebooks/README_v5.md. Use only B_NOSMOTE and B_SMOTE for NSL-KDD, and those two plus CW for UNSW-NB15 and CICDoS2017. Set the corresponding preset for each run. The original cross-dataset summary includes optional exploratory V4 presets and is not the sole authoritative aggregation of the finalized 160 runs.

The recorded training environment includes Python 3.13.18, TensorFlow 2.21.0, NumPy 2.4.6, pandas 2.2.3, scikit-learn 1.6.1, and imbalanced-learn 0.14.2. See requirements-train.txt. These are recorded versions, not a tested install lock; do not substitute the Stage-1 analysis environment for training. Dataset provenance and end-to-end environment reproduction remain pending. Training times and cross-hardware bitwise reproducibility are not guaranteed.

## Release checklist
- [x] Inventory the 160 saved predictions and consolidate the original 160 run logs.
- [x] Archive Stage-1 analysis script, Stage-2 frozen tables and figure-generation script; provide independent table-validation code.
- [x] Verify all 160 NPZ payloads and compare with independent source checksums.
- [x] Archive regenerated post-hoc CSVs and figures; seven CSVs, metadata and 12 PNGs matched the original archive byte-for-byte. PDFs were regenerated, not asserted byte-identical.
- [x] Validate all 11 frozen manuscript and supplementary tables against recomputed metrics and saved methodological evidence (558 checks, no discrepancies).
- [ ] Confirm exact raw dataset provenance and distribution permissions.
- [ ] Review notebooks, history, files and secrets before release.
- [ ] Obtain supervisor review of revised repository before release.
- [ ] Publish versioned release and obtain Zenodo DOI.
- [ ] Update manuscript availability statement with verified public URL and DOI.

No DOI or public release is claimed at this stage.
