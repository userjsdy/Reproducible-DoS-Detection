# SPDX-License-Identifier: MIT
"""Join archived run and threshold logs for the 160 finalized V5 runs."""
import csv
from pathlib import Path
from consolidate_v5 import PAIRS
ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["dataset","preset","model","seed","fixed_threshold","fixed_recall","fixed_fpr","fixed_precision","fixed_macro_f1","average_precision","brier_score","grid_threshold","grid_fallback","grid_validation_fpr","grid_test_recall","grid_test_fpr","grid_test_macro_f1","exact_threshold","exact_validation_fpr","exact_test_recall","exact_test_fpr","descriptive_test_tpr_at_fpr_1pct"]
def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))
def key(r):
    return tuple(r[k] for k in ("dataset","preset","model","seed"))
def main():
    runs = read(ROOT / "consolidated/v5_all_runs_thr05_160.csv")
    selected = []
    for d,p in PAIRS:
        rows=read(ROOT / "results_v5" / f"{d}__{p}_selected_threshold.csv")
        assert len(rows)==20 and all(r["preset"]==p for r in rows)
        selected.extend(rows)
    lookup={key(r):r for r in selected}
    assert len(runs)==len(lookup)==len(selected)==160
    assert len({key(r) for r in runs})==160
    output=[]
    for r in runs:
        s=lookup[key(r)]
        for col in ("pr_auc","brier_score","threshold_fpr_exact","val_fpr_exact","test_fpr_exact","test_recall_exact","test_tpr_at_fpr_budget_descriptive"):
            assert abs(float(r[col])-float(s["test_pr_auc" if col=="pr_auc" else col]))<=1e-12
        output.append([r["dataset"],r["preset"],r["model"],r["seed"],r["threshold"],r["recall_dos"],r["fpr"],r["precision_dos"],r["macro_f1"],r["pr_auc"],r["brier_score"],s["selected_threshold"],s["thr_fallback"],s["val_fpr"],s["test_recall_dos"],s["test_fpr"],s["test_macro_f1"],r["threshold_fpr_exact"],r["val_fpr_exact"],r["test_recall_exact"],r["test_fpr_exact"],r["test_tpr_at_fpr_budget_descriptive"]])
    with (ROOT / "consolidated/v5_operating_points_160.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.writer(f,lineterminator="\n"); w.writerow(FIELDS); w.writerows(output)
    for field in ("grid_validation_fpr","exact_validation_fpr","grid_test_fpr","exact_test_fpr"):
        print(field, sum(float(r[FIELDS.index(field)])>.01 for r in output), "of", len(output), "above 1% FPR")
if __name__=="__main__":
    main()
