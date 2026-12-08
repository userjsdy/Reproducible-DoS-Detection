# Manuscript table validation

Run scripts/validate_manuscript_tables.py after the consolidation and post-hoc reproduction steps. The script independently checks table counts, static notebook architecture, 16 group summaries, paired t intervals, two-sided Wilcoxon and Holm adjustments, archived equivalence evidence, operating points, prior adjustment, Brier and ECE statistics. It compares unrounded computed values against the precision displayed in the frozen Stage-2 table CSVs. For Table 2, the check is static code evidence; for Table 5, it checks the saved layer and trained-model evidence rather than repeating TensorFlow training.

The script does not edit the frozen tables. It writes audit_output/manuscript_table_checks.csv and fails if any mismatch is found. Any disagreement is for author review before modifying the manuscript. This is not a complete raw-data training replay.
