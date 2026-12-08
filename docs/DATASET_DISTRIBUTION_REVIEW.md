# Dataset-source and distribution review (2026-12-09)

The source working-input fingerprints in dataset_input_fingerprints.csv were read from Google Drive metadata for the five exact input paths in the V5 notebooks. These identify the working copy, not an independently authenticated official distribution. The underlying raw data are not included in the repository.

- NSL-KDD: https://www.unb.ca/cic/datasets/nsl.html explicitly permits redistribution with citation to the dataset and Tavallaee et al. (2009). The page currently says the dataset is no longer available for download. Confirm the mirror used to obtain the working files.
- UNSW-NB15: https://research.unsw.edu.au/projects/unsw-nb15-dataset permits free academic research use, with citation requirements (five listed papers); commercial use requires agreement. Do not infer unrestricted redistribution rights. Check required citations in the final manuscript.
- CIC DoS (2017): https://www.unb.ca/cic/datasets/dos-dataset.html currently states the dataset is not available. The page does not establish the origin, feature-extraction process, or redistribution terms for the prepared parquet. Confirm the actual download source and conversion history; do not relabel it as CIC-IDS2017. Distribution of derived outputs needs author review.

No code license or dataset license is assigned by this repository update. Obtain author approval for the public archive, and confirm redistribution permissions for prediction artifacts. Keep the repository private until the release review is complete.
