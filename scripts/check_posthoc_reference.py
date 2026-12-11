# SPDX-License-Identifier: MIT
"""Compare newly recomputed post-hoc summaries to selected means from the original Stage 1 archive."""
from pathlib import Path
import numpy as np
import pandas as pd
import sys

root = Path(__file__).resolve().parents[1]
ref = pd.read_csv(root / "posthoc/reference/selected_summary_means.csv")
got = pd.read_csv(root / "posthoc_recomputed/03_summary_mean_sd.csv")
keys = ["dataset", "model", "preset"]
ref = ref.set_index(keys, verify_integrity=True).sort_index()
got = got.set_index(keys, verify_integrity=True).sort_index()[ref.columns]
assert ref.index.equals(got.index)
assert ref.isna().equals(got.isna())
a, b = ref.to_numpy(), got.to_numpy()
np.testing.assert_allclose(a, b, rtol=0, atol=1e-6, equal_nan=True)
print("PASS: eight groups; 48 nonmissing reference means; max absolute error", np.nanmax(np.abs(a-b)))
