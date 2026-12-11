# SPDX-License-Identifier: MIT
"""Audit the frozen manuscript tables against V5 logs and regenerated post-hoc data.
No training and no changes to the published presentation values. Report discrepancies.
"""
import csv
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t, wilcoxon

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "results_v5"
FROZEN = ROOT / "manuscript_assets/tables"
OUT = ROOT / "audit_output"
POST = ROOT / "posthoc_recomputed"
NAMES = {"NSL-KDD":"NSL_KDD","UNSW-NB15":"UNSW_NB15","CICDoS2017":"CICDoS2017"}
PRE = {"NoSMOTE":"B_NOSMOTE","SMOTE":"B_SMOTE","CW":"CW"}
MOD = {"DNN":"DNN","SimpleRNN":"RNN"}
R = pd.read_csv(ROOT / "consolidated/v5_all_runs_thr05_160.csv")
O = pd.read_csv(ROOT / "consolidated/v5_operating_points_160.csv")
P = pd.read_csv(POST / "01_per_seed_metrics.csv")
assert len(R) == len(O) == 160 and len(P) == 80
records = []

def add(table, row, field, expected, actual, ok):
    records.append(dict(table=table, row=row, field=field, expected=expected, actual=actual,
                        status="PASS" if ok else "MISMATCH"))

def number(table, row, field, expected, actual):
    # Compare the unrounded calculation to the last decimal place printed in the frozen table.
    e = str(expected).strip().replace(",","").replace("*","")
    n = float(e)
    digits = len(e.split(".")[1]) if "." in e else 0
    tolerance = 0.5 * 10**(-digits) + 1e-10
    add(table,row,field,e,float(actual),bool(abs(float(actual)-n)<=tolerance))

def exact(table,row,field,expected,actual):
    add(table,row,field,expected,actual,str(expected)==str(actual))

def pm(table,row,field,expected,values,scale=100):
    a,b=map(str.strip,str(expected).split("±"))
    number(table,row,field+" mean",a,values.mean()*scale)
    number(table,row,field+" sample SD",b,values.std(ddof=1)*scale)

def rows(name):
    with (FROZEN/f"{name}.csv").open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))

def group(df,ds,p,m):
    g=df[(df.dataset==ds)&(df.preset==p)&(df.model==m)].set_index("seed",verify_integrity=True).sort_index()
    assert len(g)==10
    return g

def holm(ps):
    ps=np.array(ps,dtype=float)
    ix=np.argsort(ps)
    adjusted=np.minimum(1,np.maximum.accumulate((len(ps)-np.arange(len(ps)))*ps[ix]))
    out=np.empty(len(ps));out[ix]=adjusted
    return out

def wtest(d):
    return float(wilcoxon(d,alternative="two-sided").pvalue) if np.any(d!=0) else 1.0

# Table 1: verify all counts, original feature count and the consistency across 10 split logs.
for q in rows("Table_1"):
    ds=q["Dataset"]; r=pd.read_csv(SOURCE/f"{NAMES[ds]}__B_NOSMOTE_split_log.csv")
    derived=pd.DataFrame({
        "Total":r.n_train_before_smote+r.n_val+r.n_test,
        "Normal":r.train_normal_before+r.val_normal+r.test_normal,
        "DoS-related":r.train_dos_before+r.val_dos+r.test_dos,
        "Features":r.n_num_features+r.n_cat_cols,
        "Training":r.n_train_before_smote,"Validation":r.n_val,"Test":r.n_test})
    assert len(r)==10
    for k in derived:
        assert derived[k].nunique()==1,(ds,k)
        exact("Table_1",ds,k,int(q[k].replace(",","")),int(derived[k].iloc[0]))

# Table 2: static source-code checks, not retraining. Check all three original V5 notebooks.
for path in sorted((ROOT/"notebooks").glob("[123]_Eksperimen*_v5.ipynb")):
    n=json.loads(path.read_text(encoding="utf-8"))
    code="\n".join("".join(c["source"]) for c in n["cells"] if c["cell_type"]=="code")
    d=code.split("def build_dnn(",1)[1].split("def build_rnn(",1)[0]
    r=code.split("def build_rnn(",1)[1].split("def build_model(",1)[0]
    checks={
      "DNN input": "Input(shape=(num_features,))" in d,
      "RNN input": "in_shape = (1, num_features)" in r and "Input(shape=in_shape)" in r,
      "DNN first": "Dense(128, activation='relu'), Dropout(DROPOUT)" in d,
      "RNN first": "SimpleRNN(128, activation='tanh'), Dropout(DROPOUT)" in r,
      "DNN/RNN second": all("Dense(64, activation='relu')" in x for x in (d,r)),
      "DNN/RNN third": all("Dense(32, activation='relu')" in x for x in (d,r)),
      "dropout": bool(re.search(r"^DROPOUT\s*=\s*0\.3\b",code,re.M)) and all(x.split("return Sequential([")[-1].count("Dropout(DROPOUT)")==3 for x in (d,r)),
      "output": all("Dense(num_classes, activation='softmax')" in x for x in (d,r)) and bool(re.search(r"^NUM_CLASSES\s*=\s*2\b",code,re.M))}
    for k,v in checks.items(): exact("Table_2",path.name,k,True,v)

# Table 3: all 16 fixed-threshold group means and SD.
for q in rows("Table_3"):
    ds,p,m=q["Dataset"],PRE[q["Strategy"]],MOD[q["Model"]]
    g=group(R,ds,p,m); name=f"{ds}/{p}/{m}"
    for field,col in [("DoS recall","recall_dos"),("FPR","fpr"),("AP","pr_auc"),("Macro-F1","macro_f1")]:
        pm("Table_3",name,field,q[field],g[col])

# Table 4: paired architecture comparison and Holm across the eight comparisons.
q4=rows("Table_4"); vals=[]
for q in q4:
    ds,p=q["Dataset"],PRE[q["Strategy"]]
    d=group(R,ds,p,"DNN").macro_f1-group(R,ds,p,"RNN").macro_f1
    mu=d.mean(); radius=t.ppf(.975,len(d)-1)*d.std(ddof=1)/np.sqrt(len(d))
    vals.append((mu,radius,wtest(d.to_numpy())))
for q,(mu,radius,p),adj in zip(q4,vals,holm([v[2] for v in vals])):
    name=q["Dataset"]+"/"+q["Strategy"]
    number("Table_4",name,"mean difference pp",q["DNN − SimpleRNN (pp)"],mu*100)
    lo,hi=map(str.strip,q["95% CI (pp)"].strip("[]").split(","))
    number("Table_4",name,"CI lower pp",lo,(mu-radius)*100)
    number("Table_4",name,"CI upper pp",hi,(mu+radius)*100)
    number("Table_4",name,"Wilcoxon p",q["Wilcoxon p"],p)
    number("Table_4",name,"Holm p",q["Holm p"],adj)

# Table 5: archived numerical equivalence results, not a new training replay.
for q in rows("Table_5"):
    ds=q["Dataset"]; stem=NAMES[ds]
    layer=[]
    for p,field in [("B_NOSMOTE","Trained NoSMOTE max. Δabs"),("B_SMOTE","Trained SMOTE max. Δabs")]:
        l=pd.read_csv(SOURCE/f"{stem}__{p}_v5_rnn1_dense_proof.csv")
        assert len(l)==2 and set(l.activation)=={"tanh","relu"} and l.passed.all()
        layer.extend(l.max_abs_difference.tolist())
        a=pd.read_csv(SOURCE/f"{stem}__{p}__RNN__seed42__matched_dense.csv")
        assert len(a)==1 and a.passed.all()
        exact("Table_5",ds,field,float(q[field]),float(a.max_abs_difference.iloc[0]))
    exact("Table_5",ds,"Layer max. Δabs",float(q["Layer max. Δabs"]),float(max(layer)))

# Table 6: within each dataset/model family, two strategies x four outcomes.
families={}
for ds in ("UNSW-NB15","CICDoS2017"):
    for m in ("DNN","RNN"):
        diffs={}
        for p in ("B_SMOTE","CW"):
            for col in ("recall_dos","fpr","pr_auc"):
                diffs[p,col]=group(R,ds,p,m)[col]-group(R,ds,"B_NOSMOTE",m)[col]
            diffs[p,"grid_test_recall"]=group(O,ds,p,m).grid_test_recall-group(O,ds,"B_NOSMOTE",m).grid_test_recall
        adj=holm([wtest(v.to_numpy()) for v in diffs.values()])
        families[ds,m]={k:(v.mean()*100,float(a)) for (k,v),a in zip(diffs.items(),adj)}
for q in rows("Table_6"):
    ds,m=q["Dataset"],MOD[q["Model"]]
    p="B_SMOTE" if q["Comparison"].startswith("SMOTE") else "CW"
    name=f"{ds}/{m}/{p}"
    for field,col in [("Δ Recall","recall_dos"),("Δ FPR","fpr"),("Δ AP","pr_auc")]:
        mu,adj=families[ds,m][p,col]
        number("Table_6",name,field,q[field],mu)
        exact("Table_6",name,field+" Holm significance","*" in q[field],adj<.05)

# Table 7 and S1/S2: operating points, common-FPR descriptive TPR and Brier.
for name in ("Table_7","Table_S1","Table_S2"):
    for q in rows(name):
        ds,p,m=q["Dataset"],PRE[q["Strategy"]],MOD[q["Model"]]
        g=group(O,ds,p,m); ident=f"{ds}/{p}/{m}"
        if name in ("Table_7","Table_S1"):
            for field,col in [("Grid recall (%)","grid_test_recall"),("Grid FPR (%)","grid_test_fpr")]:
                number(name,ident,field,q[field],g[col].mean()*100)
        if name=="Table_S1":
            for field,col in [("Exact recall (%)","exact_test_recall"),("Exact FPR (%)","exact_test_fpr")]:
                number(name,ident,field,q[field],g[col].mean()*100)
            exact(name,ident,"Test exceedances (grid/exact)",q["Test exceedances (grid/exact)"],f"{sum(g.grid_test_fpr>.01)}/{sum(g.exact_test_fpr>.01)}")
        else:
            field="Precision at 0.5 (%)" if name=="Table_7" else "Precision (%)"
            pm(name,ident,field,q[field],g.fixed_precision)
            pm(name,ident,"TPR at 1% FPR (%)",q["TPR at 1% FPR (%)"],g.descriptive_test_tpr_at_fpr_1pct)
            if name=="Table_S2": pm(name,ident,"Brier score",q["Brier score"],g.brier_score,1)

# Table 8 and S3: regenerated prior-adjustment metrics.
for name in ("Table_8","Table_S3"):
    for q in rows(name):
        ds,m=q["Dataset"],MOD[q["Model"]]; ident=f"{ds}/{m}"
        s=group(P,ds,"B_SMOTE",m);n=group(P,ds,"B_NOSMOTE",m)
        if name=="Table_8":
            for field,g,col,scale in [
                ("Adjusted recall (%)",s,"prior_recall",100),("Adjusted FPR (%)",s,"prior_fpr",100),
                ("Adjusted precision (%)",s,"prior_precision",100),("NoSMOTE Brier",n,"brier",1),
                ("SMOTE Brier",s,"brier",1),("Adjusted Brier",s,"prior_brier",1)]:
                pm(name,ident,field,q[field],g[col],scale)
        else:
            for field,g,col in [
                ("NoSMOTE ECE10 (%)",n,"ece10"),("SMOTE ECE10 (%)",s,"ece10"),
                ("Adjusted ECE10 (%)",s,"prior_ece10"),("Adjusted macro-F1 (%)",s,"prior_macro_f1")]:
                pm(name,ident,field,q[field],g[col])
            number(name,ident,"Brier reduction (%)",q["Brier reduction (%)"],100*(1-s.prior_brier.mean()/s.brier.mean()))

OUT.mkdir(exist_ok=True)
with (OUT/"manuscript_table_checks.csv").open("w",encoding="utf-8",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
a=pd.DataFrame(records)
print(a.groupby(["table","status"]).size().to_string())
bad=a[a.status!="PASS"]
print(f"Manuscript table audit: {len(a)} checks, {len(bad)} mismatches")
if len(bad):
    print(bad.to_string(index=False))
    raise SystemExit(1)
