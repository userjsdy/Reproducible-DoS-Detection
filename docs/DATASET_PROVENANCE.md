# Dataset provenance

The study uses internal random stratified resplits after binary filtering and exact-duplicate removal, not the untouched official held-out partitions. Normal is class 0; DoS-related is class 1.

| Dataset | Original project | Working input and acquisition |
| --- | --- | --- |
| NSL-KDD | https://www.unb.ca/cic/datasets/nsl.html | KDDTrain+.txt and KDDTest+.txt, concatenated; original mirror not recorded |
| UNSW-NB15 | https://research.unsw.edu.au/projects/unsw-nb15-dataset | UNSW_NB15_training-set.csv and UNSW_NB15_testing-set.csv, concatenated; original mirror not recorded |
| CIC-DoS2017 | https://www.unb.ca/cic/datasets/dos-dataset.html | Author-confirmed Kaggle distribution: https://www.kaggle.com/datasets/dhoogla/cicdos2017 (dhoogla); downloaded as cicdos2017.parquet.zip and extracted to cicdos2017.parquet |

The working CIC-DoS2017 parquet is distinct from CIC-IDS2017. Its size is 27,771,330 bytes and SHA-256 is b1a960be2fbd9e22346cff7d8338854737fd4a7536445e98fdd33c0bd8aa6178, obtained from the working file in Google Drive. The author confirmed the Kaggle acquisition URL on 2026-12-09 and supplied a screenshot of the data card (https://www.kaggle.com/datasets/dhoogla/cicdos2017/data) showing the license CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). The screenshot confirms the displayed license, not the original download version or the upstream rights chain. The exact Kaggle dataset version, upstream conversion history, and byte-level agreement with a fresh download remain unverified. Do not represent the prepared parquet as an official unmodified CIC distribution. The binary class includes ddossim as stated in the manuscript.

## Obtaining the training inputs

Download the source files from the cited providers or their authorized mirrors, and place them at the relative paths in dataset_input_fingerprints.csv. The CIC source archive should be extracted, not substituted with CIC-IDS2017. Verify size and SHA-256 against the manifest before running the original V5 notebooks. If a downloaded version differs, document the difference instead of treating it as identical.

Saved-prediction reproduction does not require downloading these data or retraining. Raw datasets and prior processed arrays/models are not included. The data source terms and attribution requirements remain applicable; see DATASET_DISTRIBUTION_REVIEW.md.
