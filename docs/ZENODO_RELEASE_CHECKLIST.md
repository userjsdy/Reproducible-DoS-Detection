# Zenodo release preparation

Proposed version: v1.0.0 (software and associated reproducibility artifacts).

- [x] Reproduce saved predictions and original post-hoc outputs; archive results.
- [x] Validate the 11 manuscript/supplementary tables.
- [x] Record five working-input fingerprints and author-confirmed CIC-DoS2017 acquisition URL.
- [x] Prepare .zenodo.json metadata and proposed release notes.
- [x] Complete automated reachable-history hygiene scan (45 commits, 126 text blobs, 160 NPZ blobs; no flagged paths or high-confidence credential patterns). See RELEASE_HYGIENE.md.
- [ ] Review remaining binary metadata and confirm publication rights.
- [x] Confirm displayed Kaggle dataset license: CC BY-NC-SA 4.0.
- [ ] Confirm distribution rights for derived artifacts, including labels/indices, and other source obligations.
- [x] Select MIT for original code and CC BY-NC-SA 4.0 for original data artifacts; record both in licensing documentation and Zenodo description.
- [ ] Obtain supervisor review of final revised repository before tagging.
- [x] Repository is public.
- [x] Add all 64 requested original per-preset CSVs, rename the results folder, and parameterize the notebook paths on main.
- [x] Verify saved predictions, source hashes and frozen tables on revised code (run 48753342717).
- [x] Rename repository to Reproducible-DoS-Detection before DOI creation.
- [x] Promote supervisor revisions to main; main workflow run 48754735588 completed successfully on commit f305b0a.
- [ ] At https://zenodo.org/account/settings/github/, click Sync now and enable this specific repository.
- [ ] Create a published GitHub release tagged v1.0.0 on the reviewed main commit. Do not publish a release before enabling the integration.
- [ ] Confirm the resulting Zenodo record, creators, version, license, archived files and version-specific DOI; use that DOI in the manuscript. No DOI is assigned yet.

Official instructions:
https://help.zenodo.org/docs/github/enable-repository/
https://help.zenodo.org/docs/github/describe-software/zenodo-json/
https://help.zenodo.org/docs/github/archive-software/github-upload/

Zenodo uses .zenodo.json instead of CITATION.cff when both are present. The JSON specifies MIT for code; the description specifies CC BY-NC-SA 4.0 for data. Source-specific terms remain applicable. The GitHub-linked account alone does not enable the specific repository. The integration cannot access private repositories.
