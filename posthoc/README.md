# Post-hoc analysis

Original Stage-1 analysis script, exact dependencies, and archived run metadata supplied by the author. Run from the repository root:

```sh
python -m pip install -r posthoc/requirements.txt
python posthoc/posthoc_analysis.py --source 'results_v5' --output posthoc_recomputed
```

The script analyzes 80 NoSMOTE/SMOTE saved predictions on UNSW-NB15 and CICDoS2017, with no retraining. It regenerates the prior-correction metrics, audit CSVs, calibration bins, PR data and plots. `reference/08_run_metadata.json` is from the previous analysis, not a fresh result from this repository. Compare rerun outputs with original Stage-1 assets before release. The other 80 runs are outside this post-hoc scope. Do not interpret prior correction as proof of causal label shift.
