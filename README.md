# Reproducible Evaluation of DNN and SimpleRNN for DoS Detection

Research artifacts for Maulana Rizqy Hidayatulloh and Juri Pebrianto, Syarif Hidayatullah State Islamic University Jakarta.

Companion artifacts for the manuscript *Reproducible Evaluation of DNN and SimpleRNN for DoS Detection: Multi-Seed Comparison and Prior-Shift Analysis of Oversampling*. Saved-prediction reproduction and table verification passed at the documented historical commits.

## Experimental design

Binary normal versus DoS-related traffic on NSL-KDD, UNSW-NB15 and CIC DoS (2017). NoSMOTE and SMOTE on all three datasets, and class weighting on UNSW-NB15 and CIC DoS, with DNN and one-step SimpleRNN across ten matched seeds (42, 123, 456, 789, 1011, 1213, 1415, 1617, 1819, 2021). There are 160 primary training runs.

## Reproduce the analysis

See [reproduction guide](docs/REPRODUCTION.md), [verified results](docs/VERIFIED_RESULTS.md), [dataset fingerprints](docs/dataset_input_fingerprints.csv), and [dataset distribution review](docs/DATASET_DISTRIBUTION_REVIEW.md). Training dependencies are recorded in [requirements-train.txt](requirements-train.txt); analysis dependencies are in [posthoc/requirements.txt](posthoc/requirements.txt).

The [verified outputs](verified_outputs/) contain the permanent evidence from the successful reproduction and archival workflow, including:

- 160/160 independent SHA-256 checks, all passing.
- 80 post-hoc prediction analyses reproduced; seven CSVs, metadata JSON and eight PNGs match the supplied source archive byte-for-byte.
- Four manuscript PNGs match the supplied Stage-2 figures byte-for-byte.
- 558 manuscript and supplementary table checks across 11 tables, zero mismatches.

See [successful workflow run 48139245128](https://github.com/userjsdy/Reproducible-DoS-Detection/actions/runs/48139245128). Reproducing saved predictions requires no new training. Raw-data training reproduction remains a separate task. Validation selects operational thresholds; matched test FPR is descriptive, not a deployment threshold. Do not use partial legacy aggregate exports as the full 160-run dataset.

## Official dataset sources

- NSL-KDD: https://www.unb.ca/cic/datasets/nsl.html
- UNSW-NB15: https://research.unsw.edu.au/projects/unsw-nb15-dataset
- CIC DoS (2017): https://www.unb.ca/cic/datasets/dos-dataset.html (distinct from CIC-IDS2017), introduced by Jazi et al. (2017).

Raw datasets are not redistributed. The CIC-DoS2017 working parquet was obtained from the [Kaggle distribution by dhoogla](https://www.kaggle.com/datasets/dhoogla/cicdos2017), whose data card lists [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Its size and SHA-256 are recorded in [dataset fingerprints](docs/dataset_input_fingerprints.csv). The exact Kaggle version is not recorded.

The revised repository includes eight original CSV categories per dataset/preset (64 additional files). See [the prediction verification explanation](docs/PREDICTION_VERIFICATION.md) and [the successful main-branch workflow](https://github.com/userjsdy/Reproducible-DoS-Detection/actions/runs/48754735588).

## License

- Original code (scripts, notebooks and workflows): MIT ([LICENSE](LICENSE)).
- Original data artifacts (NPZ, CSV and tables): CC BY-NC-SA 4.0 ([LICENSE-DATA](LICENSE-DATA)), subject to applicable third-party source terms. The data license does not change the MIT license of the code.

## Release

Version **1.0.0** was published on 2026-12-14 and archived on Zenodo. Cite the version-specific DOI: [10.5281/zenodo.25185582](https://doi.org/10.5281/zenodo.25185582). See the [GitHub release](https://github.com/userjsdy/Reproducible-DoS-Detection/releases/tag/v1.0.0), [release notes](RELEASE_NOTES.md), [citation metadata](CITATION.cff), and [release checklist](docs/ZENODO_RELEASE_CHECKLIST.md).
