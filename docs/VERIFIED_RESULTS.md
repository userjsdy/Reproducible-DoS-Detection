# Verified V5 reproduction results

Successful GitHub Actions run: https://github.com/userjsdy/Reproducible-DoS-Detection/actions/runs/48138158973
Tested commit: a9de92e454cd01dacacdf973943d1407a73eb479
Permanent results commit: c6578032ae5a7f335611f4f7c2d33248e490d8e9

- 160 unique primary runs, 16 groups of 10 seeds, 160 operating-point records.
- 160/160 NPZ payloads passed schema, split, metric and Git blob checks. Independent SHA-256 checks passed for all 160 (80 original Stage-1 source audit, 80 live Drive metadata).
- Maximum archived metric discrepancy: 2.7167773690439656e-09.
- All 80 post-hoc runs, 20 matched groups, 48 selected reference means reproduced with zero absolute error.
- All seven original Stage-1 result CSVs and metadata JSON, all eight Stage-1 PNGs, and all four Stage-2 manuscript PNGs matched their original supplied archive Git blob hashes exactly. All 12 regenerated PDFs were archived; their hashes differ from the original PDFs (not asserted byte-identical).
- The first workflow attempt failed before computation because Python 3.13.5 was not available on Ubuntu 26.04. The workflow was pinned to Ubuntu 24.04, preserving the recorded Python and library versions. Runs 2 and 3 succeeded.

Permanent files: verified_outputs/ (39 files at the results commit). These include the audit CSVs, regenerated post-hoc data and figures, consolidated logs, and manuscript figures. No training was performed. This is a saved-prediction reproduction, not a full rerun from raw data. The raw-input provenance, permissions, history/privacy review, supervisor review and DOI remain separate release gates.

## Additional complete table verification

Successful workflow run 48139245128 tested commit e04fc6718d818ab0c352a543f3cfb6c5fe275483. The archive commit is 94fa16c821e2431d8d047fa766d4fde7813c662b. All 558 checks passed across eight manuscript and three supplementary tables. The permanent report is verified_outputs/audit_output/manuscript_table_checks.csv. Four original V5 notebooks have zero saved cell outputs and no hits for the checked common secret patterns; this is a limited static scan, not certification of the entire repository history. Dataset input fingerprints and original environment records have been archived. CIC DoS parquet provenance and release rights remain unresolved.

## Supervisor revision verification

[Workflow run 48753342717](https://github.com/userjsdy/Reproducible-DoS-Detection/actions/runs/48753342717) succeeded on commit `0d9610d745080b4852a3a7c69182ccde8441993a`. The downloaded audit confirms 160/160 saved-prediction checks, 160/160 independent SHA-256 matches and 558/558 manuscript/supplementary table checks. The reference-mean comparison, post-hoc analysis and figure-generation steps also succeeded. All 207 original V5 files retain their Git blob SHA after directory rename, including 160 NPZs; the 64 original additional per-preset CSVs match the source byte sizes and aggregate Git blob fingerprint. No training was performed. The enhanced metric discrepancy is documented in PREDICTION_VERIFICATION.md. The historical verified_outputs remain unchanged.

The revised main branch subsequently passed [workflow run 48754735588](https://github.com/userjsdy/Reproducible-DoS-Detection/actions/runs/48754735588) on commit `f305b0ab21c5170be2ac74c37c6dc3e9f636f8d0`. The repository was renamed to Reproducible-DoS-Detection without changing the experimental artifacts.
