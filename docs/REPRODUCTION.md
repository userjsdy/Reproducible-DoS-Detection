# Reproduction guide (private staging)

## Scope
The paper contains eight dataset/preset combinations, two architectures, ten matched seeds (160 primary runs). The saved-prediction analysis does not retrain any models. Original V5 notebooks and data remain unchanged. Do not execute Python with optimization (-O), which disables assertions.

## Reproduce saved-prediction analysis
Use Python 3.13.5, the recorded Stage-1 environment, and a fresh virtual environment. From the repository root:
```sh
python -m pip install -r posthoc/requirements.txt
python scripts/consolidate_v5.py
python scripts/verify_predictions.py
python posthoc/posthoc_analysis.py --source "results V5" --output posthoc_recomputed
python manuscript_assets/build_figures.py --posthoc posthoc_recomputed --v5 "results V5" --output figures_recomputed
```
Matplotlib installs Pillow as a dependency; the figure script uses Pillow to report dimensions and DPI. Compare all numeric outputs with the archived Stage-1 evidence and manuscript tables before releasing. Compare numeric data rather than PDF byte hashes across rendering environments. Do not claim the checks passed until the commands execute successfully. The 11 presentation-level table CSVs are frozen references, not a complete raw-to-table pipeline.

## Training reproduction
The original V5 notebooks use Google Colab and the mounted Drive path. See notebooks/README_v5.md. Use only B_NOSMOTE and B_SMOTE for NSL-KDD, and those two plus CW for UNSW-NB15 and CICDoS2017. Set the corresponding preset for each run. The original cross-dataset summary includes optional exploratory V4 presets and is not the sole authoritative aggregation of the finalized 160 runs.

The recorded training environment includes Python 3.13.18, TensorFlow 2.21.0, NumPy 2.4.6, pandas 2.2.3, scikit-learn 1.6.1, and imbalanced-learn 0.14.2. These are recorded versions, not a tested install lock; do not substitute the Stage-1 analysis environment for training. Dataset provenance and end-to-end environment reproduction remain pending. Training times and cross-hardware bitwise reproducibility are not guaranteed.

## Release checklist
- [x] Inventory the 160 saved predictions and consolidate the original 160 run logs.
- [x] Archive original Stage-1 Python code and Stage-2 table and figure-generation sources.
- [ ] Verify all NPZ payloads and compare independently with source files.
- [ ] Archive frozen post-hoc CSVs and original manuscript figures; confirm rerun outputs.
- [ ] Rebuild all manuscript tables and compare against frozen references.
- [ ] Confirm exact raw dataset provenance and distribution permissions.
- [ ] Review notebooks, history, files and secrets before changing visibility.
- [ ] Obtain author approval of license and public release scope.
- [ ] Publish versioned release and obtain Zenodo DOI.
- [ ] Update manuscript availability statement with verified public URL and DOI.

No DOI or public release is claimed at this stage.
