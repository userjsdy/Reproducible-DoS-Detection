# Reproducible Evaluation of DNN and SimpleRNN for DoS Detection

Research artifacts for the manuscript by Maulana Rizqy Hidayatulloh and Juri Pebrianto, Syarif Hidayatullah State Islamic University Jakarta.

**Status: private staging repository; not yet a public archival release.** The manuscript and artifact collection must be checked before release. No DOI has been assigned.

## Experimental design

Binary normal vs. DoS-related traffic on NSL-KDD, UNSW-NB15 and CIC DoS (2017). NoSMOTE and SMOTE on all three datasets, and class weighting on UNSW-NB15 and CIC DoS, with DNN and one-step SimpleRNN across ten matched seeds (42, 123, 456, 789, 1011, 1213, 1415, 1617, 1819, 2021). Target: 160 primary training runs.

## Official dataset sources

- NSL-KDD: https://www.unb.ca/cic/datasets/nsl.html
- UNSW-NB15: https://research.unsw.edu.au/projects/unsw-nb15-dataset
- CIC DoS (2017): https://www.unb.ca/cic/datasets/dos-dataset.html (distinct from CIC-IDS2017).

Raw datasets are not redistributed. CIC DoS prepared parquet provenance must be verified before claiming full training reproduction.

## Reproduction

The original V5 notebooks use Google Colab and a mounted Drive root. Run the eight dataset/preset combinations and use the same software environment. Validation selects operational thresholds; matched test FPR is descriptive, not a deployment threshold. Saved-prediction reproduction does not require retraining. See documentation and the artifact manifest as they are added.

Original V5 cross-dataset aggregate exports may cover only a subset of configurations; per-preset archives are the authoritative inputs for consolidation. Do not interpret partial aggregate files as the full 160 runs.

## Release and licensing

Public release, distribution permissions, code license, and Zenodo DOI are pending author review. Do not cite this private staging repository as a published archive.
