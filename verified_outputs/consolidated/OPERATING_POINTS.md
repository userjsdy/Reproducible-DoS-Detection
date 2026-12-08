# Archived operating-point consolidation

This is a 160-row join of the eight per-preset run logs and eight selected-threshold logs, matched by dataset, preset, model and seed. It includes the fixed threshold, validation-selected grid and exact rules, and descriptive common test FPR. All metrics are fractions, not percentages. Average precision is stored in the original logs as pr_auc. No threshold is selected on the test set.

Validation checks at consolidation: {"rows":160,"gridFallback":0,"gridValidationAbove1pct":0,"exactValidationAbove1pct":0,"gridTestAbove1pct":7,"exactTestAbove1pct":96}.

Regenerate with `python scripts/consolidate_v5.py` followed by `python scripts/consolidate_operating_points.py`. These are log-derived checks, not a fresh NPZ reanalysis. The log-derived file does not contain the mean benign and DoS scores from the incomplete original score-based aggregate; those require NPZ reanalysis.
