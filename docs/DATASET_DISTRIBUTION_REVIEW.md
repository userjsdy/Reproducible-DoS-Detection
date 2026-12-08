# Dataset-source and distribution review (2026-12-09)

The working-input fingerprints in dataset_input_fingerprints.csv were read from Google Drive metadata for the five exact input paths in the V5 notebooks. They identify the working copies, not independently authenticated official distributions.

- NSL-KDD: https://www.unb.ca/cic/datasets/nsl.html permits redistribution with the stated citations. The source page reports the dataset is no longer available for download. Original mirror not recorded.
- UNSW-NB15: https://research.unsw.edu.au/projects/unsw-nb15-dataset permits academic research use with citation requirements; commercial use requires agreement. Do not infer unrestricted redistribution rights.
- CIC-DoS2017: original project https://www.unb.ca/cic/datasets/dos-dataset.html; author-confirmed acquisition https://www.kaggle.com/datasets/dhoogla/cicdos2017 (dhoogla), distributed as a prepared parquet. The source page was reachable by title, but its license/version metadata could not be read during this review. No upstream license or dataset version is inferred. The prepared file's SHA-256 is recorded separately; the original CIC page does not establish the conversion history or redistribution rights for this Kaggle copy.

The prospective archive excludes raw traffic, original feature matrices, trained-model binaries, manuscript drafts and reference PDFs. The NPZ evidence contains binary labels, prediction probabilities, row indices and experiment metadata, not the original network-flow feature vectors. The author must confirm rights to distribute those derived artifacts and the code, including any applicable third-party terms. A code license cannot override the dataset terms. This file is not a grant of rights.

Publication remains pending author approval, license selection and final verification of the Kaggle license terms. Do not publish merely because the GitHub account is linked to Zenodo.
