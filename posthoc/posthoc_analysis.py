# SPDX-License-Identifier: MIT
"""Read-only post-hoc analysis of archived V5 NoSMOTE/SMOTE predictions.
Usage: python posthoc_analysis.py --source '/path/to/results_v5' --output './posthoc_output'
No model training; no threshold fitting on test data. Matched test FPR is descriptive.
"""
from pathlib import Path
import argparse, hashlib, itertools, json, platform
import numpy as np
import pandas as pd
import sklearn
from sklearn.metrics import (average_precision_score, roc_curve, precision_recall_curve,
                             f1_score, confusion_matrix, brier_score_loss)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SEEDS = [42,123,456,789,1011,1213,1415,1617,1819,2021]
DATASETS = {'UNSW_NB15': 'UNSW-NB15', 'CICDoS2017': 'CICDoS2017'}
PRESETS = ['B_NOSMOTE','B_SMOTE']
MODELS = ['DNN','RNN']
RECALL_GRID = np.linspace(0,1,1001)
BINS = np.linspace(0,1,11)
GRID = [.1,.2,.3,.4,.5,.6,.7,.8,.9,.95,.99]

def metrics(y,p,threshold):
    pred = p >= threshold
    tn,fp,fn,tp = confusion_matrix(y,pred,labels=[0,1]).ravel()
    return dict(recall=tp/(tp+fn),fpr=fp/(fp+tn),precision=tp/(tp+fp) if tp+fp else 0.,
                macro_f1=f1_score(y,pred,average='macro',zero_division=0),tn=tn,fp=fp,fn=fn,tp=tp)

def correction(p,source_prior,target_prior):
    p=np.asarray(p,dtype=np.float64)
    odds_factor=(target_prior/(1-target_prior))/(source_prior/(1-source_prior))
    return odds_factor*p/(1-p+odds_factor*p)

def calibration_bins(y,p):
    idx=np.minimum(np.searchsorted(BINS,p,side='right')-1,9)
    rows=[]
    for i in range(10):
        m=idx==i
        rows.append(dict(bin=i,n=int(m.sum()),mean_pred=float(p[m].mean()) if m.any() else np.nan,
                         fraction_positive=float(y[m].mean()) if m.any() else np.nan))
    return rows

def pr_on_grid(y,p):
    prec,rec,_=precision_recall_curve(y,p)
    # At tied recall use the largest achieved precision; next attainable recall for plotting only.
    rr,rev=np.unique(rec,return_inverse=True); pp=np.zeros(len(rr)); np.maximum.at(pp,rev,prec)
    return pp[np.minimum(np.searchsorted(rr,RECALL_GRID,side='left'),len(rr)-1)]

def grid_select(y,p):
    results=[(t,metrics(y,p,t)) for t in GRID]
    ok=[(t,m) for t,m in results if m['fpr']<=.01]
    if ok: return min(ok,key=lambda a:(1-a[1]['recall'],a[1]['fpr'],abs(a[0]-.5)))[0]
    return max(results,key=lambda a:(a[1]['macro_f1'],-abs(a[0]-.5)))[0]

def run(source,output):
    source,output=Path(source),Path(output); output.mkdir(parents=True,exist_ok=True)
    if source.resolve()==output.resolve(): raise ValueError('Output must be separate from original V5 folder.')
    rows=[]; calibration=[]; pr=[]; audit=[]; pairs={}
    for ds,preset in itertools.product(DATASETS,PRESETS):
        prefix=f'{ds}__{preset}'
        split=pd.read_csv(source/f'{prefix}_split_log.csv',dtype={'split_hash':str}).set_index('seed',verify_integrity=True)
        logged=pd.read_csv(source/f'{prefix}_runs.csv').set_index(['model','seed'],verify_integrity=True)
        selected=pd.read_csv(source/f'{prefix}_selected_threshold.csv').set_index(['model','seed'],verify_integrity=True)
        assert set(split.index)==set(SEEDS)
        for model,seed in itertools.product(MODELS,SEEDS):
            path=source/f'{prefix}__{model}__seed{seed}__scores.npz'
            with np.load(path,allow_pickle=False) as z:
                assert {'p_test','y_test','p_val','y_val','test_indices','val_indices','split_hash','dataset','model','preset','seed'}<=set(z.files)
                assert (str(z['dataset']),str(z['model']),str(z['preset']),int(z['seed']))==(DATASETS[ds],model,preset,seed)
                y,p,yv,pv=(z[k].copy() for k in ['y_test','p_test','y_val','p_val'])
                ti,vi=z['test_indices'].copy(),z['val_indices'].copy(); sh=str(z['split_hash'])
            l=split.loc[seed]; ref=logged.loc[(model,seed)]; sg=selected.loc[(model,seed)]
            assert sh==str(l.split_hash)
            assert len(y)==len(p)==len(ti)==l.n_test and len(yv)==len(pv)==len(vi)==l.n_val
            for yy,pp in [(y,p),(yv,pv)]:
                assert yy.ndim==pp.ndim==1 and set(np.unique(yy))=={0,1} and np.isfinite(pp).all() and ((pp>=0)&(pp<=1)).all()
            assert y.sum()==l.test_dos and yv.sum()==l.val_dos
            assert len(np.unique(ti))==len(ti) and len(np.unique(vi))==len(vi) and not np.intersect1d(ti,vi).size
            identity=(sh,ti,vi,y,yv)
            key=(ds,seed)
            if key in pairs:
                assert pairs[key][0]==sh and all(np.array_equal(a,b) for a,b in zip(pairs[key][1:],identity[1:])), f'Mismatched split: {path}'
            else: pairs[key]=identity
            target=float(l.train_dos_before/l.n_train_before_smote)
            src=float(l.train_dos_after/l.n_train_after_smote)
            assert np.isclose(src,.5 if preset=='B_SMOTE' else target)
            ap=average_precision_score(y,p)
            fpr, tpr,_=roc_curve(y,p,drop_intermediate=False)
            matched=float(np.interp(.01,fpr,tpr)); brier=brier_score_loss(y,p)
            base=metrics(y,p,.5); grid=float(sg.selected_threshold); gm=metrics(y,p,grid)
            gv=metrics(yv,pv,grid); grid_recomputed=grid_select(yv,pv)
            diffs={k:abs(float(base[k])-float(ref[v])) for k,v in [('recall','recall_dos'),('fpr','fpr'),('precision','precision_dos'),('macro_f1','macro_f1'),('tn','tn'),('fp','fp'),('fn','fn'),('tp','tp')]}
            diffs.update(ap=abs(ap-ref.pr_auc),brier=abs(brier-ref.brier_score),matched=abs(matched-ref.test_tpr_at_fpr_budget_descriptive),grid_recall=abs(gm['recall']-sg.test_recall_dos),grid_fpr=abs(gm['fpr']-sg.test_fpr),grid_val_fpr=abs(gv['fpr']-sg.val_fpr))
            # Archived float32 scores can yield tiny differences in floating-point Brier calculations.
            assert max(diffs.values())<=1e-6, (path.name,diffs)
            assert abs(grid_recomputed-grid)<1e-12, (path.name,grid_recomputed,grid)
            assert gv['fpr']<=.01 and not bool(sg.thr_fallback)
            audit.append(dict(dataset=DATASETS[ds],preset=preset,model=model,seed=seed,file=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),split_hash=sh,n_test=len(y),n_val=len(yv),max_metric_abs_difference=max(diffs.values()),**{f'absdiff_{k}':v for k,v in diffs.items()},status='PASS'))
            meta=dict(dataset=DATASETS[ds],preset=preset,model=model,seed=seed,source_prior=src,target_prior=target,split_hash=sh)
            raw_cal=calibration_bins(y,p.astype(float))
            ece=sum(r['n']/len(y)*abs(r['mean_pred']-r['fraction_positive']) for r in raw_cal if r['n'])
            row={**meta,**{f'fixed_{k}':v for k,v in base.items()},**{f'grid_{k}':v for k,v in gm.items()},'grid_threshold':grid,'grid_val_fpr':gv['fpr'],'matched_tpr':matched,'ap':ap,'brier':brier,'ece10':ece,'mean_benign_score':float(p[y==0].mean()),'mean_dos_score':float(p[y==1].mean())}
            pr.append(pd.DataFrame({**meta,'recall':RECALL_GRID,'precision':pr_on_grid(y,p)}))
            for r in raw_cal: calibration.append({**meta,'variant':'raw',**r})
            if preset=='B_SMOTE':
                threshold=1-target; adj=correction(p,src,target); pm=metrics(y,p.astype(float),threshold)
                assert np.array_equal(p.astype(float)>=threshold,adj>=.5), path.name
                adj_ap=average_precision_score(y,adj); assert abs(ap-adj_ap)<1e-12
                # Exact evaluation should fall within the original grid bounds.
                lo,hi=metrics(y,p,.95),metrics(y,p,.9)
                for k in ['recall','fpr']: assert lo[k]<=pm[k]<=hi[k]
                adj_cal=calibration_bins(y,adj)
                adj_ece=sum(r['n']/len(y)*abs(r['mean_pred']-r['fraction_positive']) for r in adj_cal if r['n'])
                row.update(prior_threshold=threshold,**{f'prior_{k}':v for k,v in pm.items()},prior_brier=brier_score_loss(y,adj),prior_ece10=adj_ece,prior_ap=adj_ap)
                for r in adj_cal: calibration.append({**meta,'variant':'prior_adjusted',**r})
            rows.append(row)
    df=pd.DataFrame(rows); ad=pd.DataFrame(audit); cal=pd.DataFrame(calibration); prdf=pd.concat(pr,ignore_index=True)
    assert len(df)==80 and len(pairs)==20 and (ad.status=='PASS').all()
    df.to_csv(output/'01_per_seed_metrics.csv',index=False); ad.to_csv(output/'02_integrity_audit.csv',index=False)
    keys=['dataset','model','preset']; cols=[c for c in df.select_dtypes('number').columns if c!='seed']
    summary=df.groupby(keys)[cols].agg(['mean','std','count']); summary.columns=['_'.join(c) for c in summary.columns]; summary.reset_index().to_csv(output/'03_summary_mean_sd.csv',index=False)
    delta=[]
    for (ds,model),g in df.groupby(['dataset','model']):
        n=g[g.preset=='B_NOSMOTE'].set_index('seed'); s=g[g.preset=='B_SMOTE'].set_index('seed')
        for metric in ['fixed_recall','fixed_fpr','fixed_precision','fixed_macro_f1','grid_recall','grid_fpr','matched_tpr','ap','brier','ece10']:
            d=s[metric]-n[metric];delta.append(dict(dataset=ds,model=model,comparison='SMOTE - NoSMOTE',metric=metric,n=len(d),mean=d.mean(),sample_sd=d.std(ddof=1)))
        for metric,orig in [('recall','fixed_recall'),('fpr','fixed_fpr'),('precision','fixed_precision'),('macro_f1','fixed_macro_f1'),('brier','brier'),('ece10','ece10')]:
            for name,reference in [('Prior-adjusted SMOTE - raw SMOTE',s),('Prior-adjusted SMOTE - NoSMOTE',n)]:
                d=s['prior_'+metric]-reference[orig];delta.append(dict(dataset=ds,model=model,comparison=name,metric=metric,n=len(d),mean=d.mean(),sample_sd=d.std(ddof=1)))
    pd.DataFrame(delta).to_csv(output/'04_paired_descriptive_deltas.csv',index=False)
    cal.to_csv(output/'05_calibration_bins_per_seed.csv',index=False)
    calagg=cal.groupby(keys+['variant','bin']).agg(n_seeds=('mean_pred','count'),n_observations=('n','sum'),mean_pred=('mean_pred','mean'),fraction_positive=('fraction_positive','mean'),fraction_positive_sd=('fraction_positive','std')).reset_index();calagg.to_csv(output/'06_calibration_bins_summary.csv',index=False)
    pragg=prdf.groupby(keys+['recall']).precision.agg(['mean','std']).reset_index();pragg.to_csv(output/'07_pr_curve_summary.csv',index=False)
    # Each chart is a separate publication-ready 300 dpi PNG plus vector PDF.
    for ds,model in itertools.product(DATASETS.values(),MODELS):
        tag=ds.replace('-','_')+'_'+model
        title=f'{ds} — {"SimpleRNN" if model=="RNN" else model}'
        fig,ax=plt.subplots(figsize=(5.4,4.2),layout='constrained')
        for preset,label in zip(PRESETS,['NoSMOTE','SMOTE']):
            g=pragg[(pragg.dataset==ds)&(pragg.model==model)&(pragg.preset==preset)].sort_values('recall')
            m=df[(df.dataset==ds)&(df.model==model)&(df.preset==preset)].ap.mean()
            x=g.recall.to_numpy()*100; yy=g['mean'].to_numpy()*100; sd=g['std'].to_numpy()*100
            line,=ax.plot(x,yy,label=f'{label} (AP {100*m:.2f}%)',linewidth=1.5);ax.fill_between(x,np.maximum(0,yy-sd),np.minimum(100,yy+sd),color=line.get_color(),alpha=.15)
        ax.set(xlabel='Recall (%)',ylabel='Precision (%)',xlim=(0,100),ylim=(0,101),title=title);ax.grid(alpha=.2);ax.legend(loc='lower left',fontsize=8)
        for ext in ['png','pdf']: fig.savefig(output/f'PR_{tag}.{ext}',dpi=300)
        plt.close(fig)
        fig,ax=plt.subplots(figsize=(5.4,4.2),layout='constrained');ax.plot([0,100],[0,100],'--',color='0.5',label='Perfect calibration')
        for preset,var,label in [('B_NOSMOTE','raw','NoSMOTE'),('B_SMOTE','raw','SMOTE'),('B_SMOTE','prior_adjusted','SMOTE + prior adjustment')]:
            g=calagg[(calagg.dataset==ds)&(calagg.model==model)&(calagg.preset==preset)&(calagg.variant==var)].sort_values('bin');g=g[g.n_seeds>0]
            ax.plot(g.mean_pred*100,g.fraction_positive*100,marker='o',markersize=3,linewidth=1.4,label=label)
        ax.set(xlabel='Mean predicted probability (%)',ylabel='Observed positive fraction (%)',xlim=(0,100),ylim=(0,100),title=title);ax.grid(alpha=.2);ax.legend(loc='upper left',fontsize=8)
        for ext in ['png','pdf']:fig.savefig(output/f'Calibration_{tag}.{ext}',dpi=300)
        plt.close(fig)
    info=dict(scope='UNSW-NB15 and CICDoS2017; NoSMOTE/SMOTE; DNN/SimpleRNN; 10 seeds each',n_files=len(ad),matched_split_groups=len(pairs),max_logged_metric_abs_difference=float(ad.max_metric_abs_difference.max()),python=platform.python_version(),numpy=np.__version__,pandas=pd.__version__,scikit_learn=sklearn.__version__,matplotlib=matplotlib.__version__,notes='Calibration: 10 fixed equal-width bins, seed-wise means across nonempty bins; n_seeds reported. PR plot: mean +/- sample SD at common recall grid; AP computed separately from raw predictions. Matched FPR is descriptive test ROC interpolation. No causal attribution.')
    (output/'08_run_metadata.json').write_text(json.dumps(info,indent=2));print(json.dumps(info,indent=2))
    return df

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--source',required=True);parser.add_argument('--output',required=True);args=parser.parse_args();run(args.source,args.output)
