# SPDX-License-Identifier: MIT
"""Consolidate the eight finalized V5 per-preset run logs (no training)."""
import csv
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[1]
PAIRS = [["NSL_KDD","B_NOSMOTE"],["NSL_KDD","B_SMOTE"],["UNSW_NB15","B_NOSMOTE"],["UNSW_NB15","B_SMOTE"],["UNSW_NB15","CW"],["CICDoS2017","B_NOSMOTE"],["CICDoS2017","B_SMOTE"],["CICDoS2017","CW"]]
SEEDS = [42,123,456,789,1011,1213,1415,1617,1819,2021]
METRICS = ["recall_dos","fpr","pr_auc","macro_f1","precision_dos","brier_score","test_tpr_at_fpr_budget_descriptive","test_fpr_exact","test_recall_exact"]

def main():
    source = ROOT / "results_v5"
    dest = ROOT / "consolidated"
    dest.mkdir(exist_ok=True)
    rows, groups, header = [], [], None
    for dataset, preset in PAIRS:
        path = source / f"{dataset}__{preset}_runs.csv"
        with path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            if header is None:
                header = reader.fieldnames
            assert reader.fieldnames == header, path
            batch = list(reader)
        assert len(batch) == 20, path
        assert all(r["preset"] == preset and float(r["threshold"]) == .5 and r["pipeline"] == "v5" for r in batch), path
        for model in ("DNN", "RNN"):
            group = [r for r in batch if r["model"] == model]
            assert sorted(int(r["seed"]) for r in group) == sorted(SEEDS), path
            groups.append(group)
        rows.extend(batch)
    assert len(rows) == len({(r["dataset"],r["preset"],r["model"],r["seed"]) for r in rows}) == 160
    with (dest / "v5_all_runs_thr05_160.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=header, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    with (dest / "v5_summary_16_groups.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["dataset","preset","model","n"] + [m+s for m in METRICS for s in ("_mean","_sample_sd")])
        for g in groups:
            result = [g[0]["dataset"],g[0]["preset"],g[0]["model"],len(g)]
            for m in METRICS:
                values = [float(r[m]) for r in g]
                result.extend([format(mean(values), ".15g"),format(stdev(values), ".15g")])
            writer.writerow(result)
    print("Validated 160 unique primary runs, 16 groups of 10 seeds.")

if __name__ == "__main__":
    main()
