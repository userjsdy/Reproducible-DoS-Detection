# Reproducible Evaluation of DNN and SimpleRNN for DoS Detection

Research artifacts for Maulana Rizqy Hidayatulloh and Juri Pebrianto, Syarif Hidayatullah State Islamic University Jakarta.

**Status: private staging repository, not a published archive.** Saved-prediction reproduction and table verification passed. Public release, dataset-source review, license and DOI remain pending.

## Experimental design

Binary normal versus DoS-related traffic on NSL-KDD, UNSW-NB15 and CIC DoS (2017). NoSMOTE and SMOTE on all three datasets, and class weighting on UNSW-NB15 and CIC DoS, with DNN and one-step SimpleRNN across ten matched seeds (42, 123, 456, 789, 1011, 1213, 1415, 1617, 1819, 2021). There are 160 primary training runs.

## Reproduce the analysis

See [reproduction guide](docs/REPRODUCTION.md), [verified results](docs/VERIFIED_RESULTS.md), [dataset fingerprints](docs/dataset_input_fingerprints.csv), and [dataset distribution review](docs/DATASET_DISTRIBUTION_REVIEW.md).

The [verified outputs](verified_outputs/) contain the permanent evidence from the successful reproduction and archival workflow, including:

- 160/160 independent SHA-256 checks, all passing.
- 80 post-hoc prediction analyses reproduced; seven CSVs, metadata JSON and eight PNGs match the supplied source archive byte-for-byte.
- Four manuscript PNGs match the supplied Stage-2 figures byte-for-byte.
- 558 manuscript and supplementary table checks across 11 tables, zero mismatches.

See [successful workflow run 48139245128](https://github.com/userjsdy/Reproducible-DoS-Detection-/actions/runs/48139245128). Reproducing saved predictions requires no new training. Raw-data training reproduction remains a separate task. Validation selects operational thresholds; matched test FPR is descriptive, not a deployment threshold. Do not use partial legacy aggregate exports as the full 160-run dataset.

## Official dataset sources

- NSL-KDD: https://www.unb.ca/cic/datasets/nsl.html
- UNSW-NB15: https://research.unsw.edu.au/projects/unsw-nb15-dataset
- CIC DoS (2017): https://www.unb.ca/cic/datasets/dos-dataset.html (distinct from CIC-IDS2017).

Raw datasets are not redistributed. The CIC-DoS2017 working parquet was obtained from the author-confirmed [Kaggle distribution by dhoogla](https://www.kaggle.com/datasets/dhoogla/cicdos2017). The data card displays [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), confirmed by the author's screenshot. Its fingerprint is recorded; the exact Kaggle version and rights for redistribution of derived artifacts remain to be reviewed.

## Release and licensing

Public release, distribution permissions, code license and Zenodo DOI are pending author review. See the [release checklist](docs/ZENODO_RELEASE_CHECKLIST.md) and [proposed release notes](RELEASE_NOTES.md). The proposed version is v1.0.0. Do not cite this private staging repository as a published archive.
