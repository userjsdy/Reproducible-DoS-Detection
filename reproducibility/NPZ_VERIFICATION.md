# Saved-prediction verification

All 160 NPZ files passed the independent SHA-256 check in successful Actions run 48138158973. See docs/SOURCE_INTEGRITY.md and docs/VERIFIED_RESULTS.md, and verified_outputs/audit_output/independent_sha256_160.csv. The original manifest is an inventory snapshot; its stage5_verified_sha256 field reflects the first audit batch only, not the final status. The final independent audit CSV is authoritative.

Run python scripts/verify_predictions.py and python scripts/check_independent_hashes.py. The checks validate the actual repository bytes and archived predictions against the original metrics and independent source checksums. No training or changes to V5 inputs are required.
