# SPDX-License-Identifier: MIT
"""Read-only V5 NPZ verification. Run in a clone: python scripts/verify_predictions.py.
Requires NumPy, pandas and scikit-learn; use posthoc/requirements.txt.
Git blob SHA-1 matches the recorded repository snapshot, not independently the Drive source.
For the 80 Stage-1 runs, the independently recorded SHA-256 is also checked.
"""
import csv
import hashlib
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, brier_score_loss, confusion_matrix, f1_score, roc_curve

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "results_v5"
NAMES = {"NSL_KDD": "NSL-KDD", "UNSW_NB15": "UNSW-NB15", "CICDoS2017": "CICDoS2017"}

def verify():
    with (ROOT / "reproducibility/npz_manifest.csv").open(newline="", encoding="utf-8") as f:
        manifest = list(csv.DictReader(f))
    assert len(manifest) == len({r["path"] for r in manifest}) == 160
    assert {r["path"] for r in manifest} == {p.relative_to(ROOT).as_posix() for p in SOURCE.glob("*_scores.npz")}
    groups, splits, logs = {}, {}, {}
    results = []
    for r in manifest:
        path = ROOT / r["path"]
        payload = path.read_bytes()
        sha256 = hashlib.sha256(payload).hexdigest()
        assert len(payload) == int(r["size_bytes"]), path
        assert hashlib.sha1(f"blob {len(payload)}\0".encode() + payload).hexdigest() == r["git_blob_sha1"], path
        if r["stage1_expected_sha256"]:
            assert sha256 == r["stage1_expected_sha256"], path
        ds, p, m, s = r["dataset_key"], r["preset"], r["model"], int(r["seed"])
        key = (ds, p)
        if key not in logs:
            prefix = f"{ds}__{p}"
            logs[key] = (
                pd.read_csv(SOURCE / f"{prefix}_split_log.csv", dtype={"split_hash":str}).set_index("seed", verify_integrity=True),
                pd.read_csv(SOURCE / f"{prefix}_runs.csv").set_index(["model","seed"], verify_integrity=True))
        split, run = logs[key]
        l, q = split.loc[s], run.loc[(m,s)]
        with np.load(path, allow_pickle=False) as z:
            assert (str(z["dataset"]), str(z["preset"]), str(z["model"]), int(z["seed"])) == (NAMES[ds], p, m, s), path
            sh = str(z["split_hash"])
            assert sh == str(l.split_hash), path
            y, score, yv, sv, ti, vi = (z[k].copy() for k in ("y_test","p_test","y_val","p_val","test_indices","val_indices"))
        assert len(y) == len(score) == len(ti) == l.n_test, path
        assert len(yv) == len(sv) == len(vi) == l.n_val, path
        for labels, prob in ((y, score), (yv, sv)):
            assert labels.ndim == prob.ndim == 1 and set(np.unique(labels)) == {0,1}, path
            assert np.isfinite(prob).all() and ((prob >= 0) & (prob <= 1)).all(), path
        assert y.sum() == l.test_dos and yv.sum() == l.val_dos, path
        assert len(np.unique(ti)) == len(ti) and len(np.unique(vi)) == len(vi) and not np.intersect1d(ti,vi).size, path
        group = (ds,s)
        identity = (sh,ti,vi,y,yv)
        if group in splits:
            old = splits[group]
            assert old[0] == sh and all(np.array_equal(a,b) for a,b in zip(old[1:],identity[1:])), path
        else:
            splits[group] = identity
        pred = score >= .5
        tn,fp,fn,tp = confusion_matrix(y,pred,labels=[0,1]).ravel()
        fpr,tpr,_ = roc_curve(y,score,drop_intermediate=False)
        values = dict(tn=tn,fp=fp,fn=fn,tp=tp,recall_dos=tp/(tp+fn),
                      fpr=fp/(fp+tn),precision_dos=tp/(tp+fp) if tp+fp else 0.,
                      macro_f1=f1_score(y,pred,average="macro",zero_division=0),
                      pr_auc=average_precision_score(y,score),brier_score=brier_score_loss(y,score),
                      test_tpr_at_fpr_budget_descriptive=np.interp(.01,fpr,tpr))
        differences = {k: abs(float(v)-float(q[k])) for k,v in values.items()}
        metric = max(differences, key=differences.get)
        error = differences[metric]
        assert error <= 1e-6, (path,metric,error)
        results.append(dict(path=r["path"],sha256=sha256,max_abs_metric_difference=error,status="PASS",
                            max_difference_metric=metric,archived_metric_value=float(q[metric]),
                            recomputed_metric_value=float(values[metric]),tolerance=1e-6))
    assert len(splits) == 30
    return results

if __name__ == "__main__":
    result = verify()
    out = ROOT / "audit_output"
    out.mkdir(exist_ok=True)
    with (out / "npz_verification.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(result[0]))
        w.writeheader(); w.writerows(result)
    print(f"{len(result)} files verified; max metric discrepancy {max(r['max_abs_metric_difference'] for r in result):.6g}")
