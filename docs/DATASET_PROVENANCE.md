# Dataset provenance (pending verification)

The study uses internal random stratified resplits after binary filtering and exact-duplicate removal, not the untouched official held-out partitions. Normal is class 0; DoS-related is class 1.

| Dataset | Official source | Working input |
| --- | --- | --- |
| NSL-KDD | https://www.unb.ca/cic/datasets/nsl.html | KDDTrain+ and KDDTest+ concatenated |
| UNSW-NB15 | https://research.unsw.edu.au/projects/unsw-nb15-dataset | Original training and testing CSVs concatenated |
| CIC DoS (2017) | https://www.unb.ca/cic/datasets/dos-dataset.html | Prepared cicdos2017.parquet |

The prepared CIC DoS parquet is distinct from CIC-IDS2017. The source archive in Drive is named cicdos2017.parquet.zip; the precise original download, conversion steps, version, hashes and redistribution terms still need verification. The binary class includes ddossim as stated in the manuscript. Do not represent the prepared file as an official unmodified distribution.

Raw datasets and prior processed arrays/models are deliberately excluded from the staging repository. Before public release, verify each source's terms and permission to distribute derived prediction artifacts. Provide a reproducible acquisition/preparation procedure and dataset fingerprints, not a claim of unrestricted redistribution.
