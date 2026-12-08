# Release hygiene review

Tested commit: bf0aa3a9fb78bf8e46e94edc8dfe8bc7dc5ba716

Successful GitHub Actions run: https://github.com/userjsdy/Reproducible-DoS-Detection-/actions/runs/48144000614

| Check | Result |
| --- | ---: |
| Reachable commits | 45 |
| Unique historical paths | 308 |
| Text blob versions scanned | 126 |
| NPZ blobs checked for member names and CRC | 160 |
| Other binary blob versions not content-scanned | 36 |
| Prohibited dataset or credential paths | 0 |
| High-confidence secret or NPZ schema findings | 0 |
| Distinct non-GitHub-noreply commit email addresses | 0 |

The automated check passed. The NPZ files contain only the expected prediction, label, row-index and experiment-metadata members. This is a limited pattern, path and schema review, not a guarantee that every possible credential or personal detail is absent. The scan does not inspect the content or metadata of the remaining PNG/PDF binary versions. Manual rights review, source license confirmation, author approval and public release remain required. The original repository and research artifacts have not been published by this preparation.
