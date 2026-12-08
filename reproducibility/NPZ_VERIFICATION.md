# Saved prediction inventory and verification

The manifest lists the 160 required V5 saved predictions in the eight finalized dataset/preset combinations. All filenames and byte sizes were matched to the Google Drive results V5 folder. Git blob SHA-1 values identify repository bytes at the inventory snapshot. The 80 Stage-1 expected SHA-256 values were transcribed from the author's uploaded V5_PostHoc_Analysis/results/02_integrity_audit.csv in its original dataset/preset/model/seed order. Only one GitHub payload was independently SHA-256 verified in this session; blank verification cells mean not yet checked, not failure.

Run `python scripts/verify_predictions.py` in a local clone with the post-hoc dependencies installed. It checks file sizes, Git blob hashes, independent Stage-1 hashes where present, NPZ metadata, labels, finite probabilities, split identities and archived fixed-threshold/score metrics. The script writes a separate audit_output directory and never retrains or edits V5 sources. The script has not been executed end to end yet. For the other 80 files, an independent source-byte comparison with Drive is still pending.

Release remains pending audit completion, provenance and licensing review, author approval, and archival DOI.
