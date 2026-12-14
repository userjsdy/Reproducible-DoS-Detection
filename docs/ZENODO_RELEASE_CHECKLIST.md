# Zenodo release preparation

Published version: v1.0.0 (software and associated reproducibility artifacts).

- [x] Reproduce saved predictions and original post-hoc outputs; archive results.
- [x] Validate the 11 manuscript/supplementary tables.
- [x] Record five working-input fingerprints and author-confirmed CIC-DoS2017 acquisition URL.
- [x] Prepare .zenodo.json metadata and release notes.
- [x] Complete automated reachable-history hygiene scan (45 commits, 126 text blobs, 160 NPZ blobs; no flagged paths or high-confidence credential patterns). See RELEASE_HYGIENE.md.
- [ ] Review remaining binary metadata and confirm publication rights.
- [x] Confirm displayed Kaggle dataset license: CC BY-NC-SA 4.0.
- [ ] Confirm distribution rights for derived artifacts, including labels/indices, and other source obligations.
- [x] Select MIT for original code and CC BY-NC-SA 4.0 for original data artifacts; record both in licensing documentation and Zenodo description.
- [x] Obtain supervisor review and authorization to proceed with release (as reported by the author).
- [x] Repository is public.
- [x] Add all 64 requested original per-preset CSVs, rename the results folder, and parameterize the notebook paths on main.
- [x] Verify saved predictions, source hashes and frozen tables on revised code (run 48753342717).
- [x] Rename repository to Reproducible-DoS-Detection before DOI creation.
- [x] Promote supervisor revisions to main; main workflow run 48754735588 completed successfully on commit f305b0a.
- [x] At https://zenodo.org/account/settings/github/, click Sync now and enable this specific repository.
- [x] Publish [GitHub release v1.0.0](https://github.com/userjsdy/Reproducible-DoS-Detection/releases/tag/v1.0.0) after enabling the integration (reviewed commit `8bcda3c37b2fff7f8d97f4fcef41bccb8a249b00`).
- [x] Confirm published Zenodo record metadata from the author-provided record: two creators, version 1.0.0, open access, MIT software license, and one ZIP (47.7 MB); published 2026-12-14.
- [x] Record version-specific DOI: [10.5281/zenodo.25185582](https://doi.org/10.5281/zenodo.25185582). Concept DOI: 10.5281/zenodo.25185581 (not the DOI for the manuscript).
- [x] Update CITATION.cff and README.md on main with the version-specific DOI and release metadata.
- [ ] Download and independently verify the Zenodo ZIP (expected 378 tracked files, including 160 NPZ files; reported MD5 `ad06495daf43b589638d63424438cfba`).
- [ ] Insert the version-specific DOI into the manuscript Data and Software Availability Statement.
- [ ] Add the paper DOI as a related identifier in .zenodo.json and the Zenodo record when the paper DOI becomes available.

Official instructions:
https://help.zenodo.org/docs/github/enable-repository/
https://help.zenodo.org/docs/github/describe-software/zenodo-json/
https://help.zenodo.org/docs/github/archive-software/github-upload/

Zenodo uses .zenodo.json instead of CITATION.cff when both are present. The JSON specifies MIT for code; the description specifies CC BY-NC-SA 4.0 for data. Source-specific terms remain applicable. The GitHub-linked account alone does not enable the specific repository. The integration cannot access private repositories.
