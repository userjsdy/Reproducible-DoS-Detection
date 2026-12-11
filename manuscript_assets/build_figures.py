# SPDX-License-Identifier: MIT
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('--posthoc',type=Path,required=True);p.add_argument('--v5',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.labelsize':9,'axes.titlesize':9,'legend.fontsize':8,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'figure.facecolor':'white'})
colors={'B_NOSMOTE':'#2166AC','B_SMOTE':'#B35806','CW':'#1B7837','corrected':'#762A83'}
labels={'B_NOSMOTE':'NoSMOTE','B_SMOTE':'SMOTE','CW':'CW','corrected':'SMOTE + prior adjustment'}
def save(fig,name):
    fig.savefig(a.output/f'{name}.png',dpi=300,facecolor='white'); fig.savefig(a.output/f'{name}.pdf',facecolor='white'); plt.close(fig)
# Fig. 1, same 8 method subsections, with updated wording in section 2.7.
fig,ax=plt.subplots(figsize=(6.6,2.65));fig.subplots_adjust(left=.015,right=.985,top=.98,bottom=.02);ax.set(xlim=(0,3),ylim=(0,3));ax.axis('off')
positions=[(0,2),(1,2),(2,2),(2,1),(1,1),(0,1),(0,0),(1,0)]
texts=['Research Design','Datasets and Binary\nLabel Preparation','Partitioning and\nPreprocessing','Class-Imbalance\nHandling','Neural Architectures\nand Training','One-Step SimpleRNN–\nDense Equivalence','Evaluation Metrics and\nThreshold Analysis','Reproducibility and\nStatistical Analysis']
for (x,y),t in zip(positions,texts):
    ax.add_patch(FancyBboxPatch((x+.08,y+.19),.84,.62,boxstyle='round,pad=0.025,rounding_size=.045',facecolor='#E1EFE9',edgecolor='#3B7564',lw=.9));ax.text(x+.5,y+.5,t,ha='center',va='center',fontsize=8.1,color='#183C32')
for (x,y),(u,v) in zip(positions,positions[1:]):
    d=np.array([u-x,v-y]);start=np.array([x+.5,y+.5])+d*np.array([.44,.34]);end=np.array([u+.5,v+.5])-d*np.array([.44,.34]);ax.annotate('',end,start,arrowprops=dict(arrowstyle='-|>',lw=1.0,color='#52635D',shrinkA=0,shrinkB=0,mutation_scale=9))
save(fig,'Fig1_Methodology')
# Fig. 2, raw fixed threshold, exact per-seed metrics from prior analysis and archived CW runs.
raw=pd.read_csv(a.posthoc/'01_per_seed_metrics.csv');frames=[raw[['dataset','model','preset','seed','fixed_recall','fixed_fpr']]]
for ds,stem in [('UNSW-NB15','UNSW_NB15'),('CICDoS2017','CICDoS2017')]:
    d=pd.read_csv(a.v5/f'{stem}__CW_runs.csv');assert len(d)==20 and d.groupby('model').seed.nunique().eq(10).all();frames.append(d.rename(columns={'recall_dos':'fixed_recall','fpr':'fixed_fpr'})[frames[0].columns])
allr=pd.concat(frames);assert len(allr)==120 and allr.groupby(['dataset','model','preset']).seed.nunique().eq(10).all()
fig,axs=plt.subplots(1,2,figsize=(6.6,3.05));
for i,(ds,ax) in enumerate(zip(['UNSW-NB15','CICDoS2017'],axs)):
    for pre in ['B_NOSMOTE','B_SMOTE','CW']:
        for model,mark in [('DNN','o'),('RNN','s')]:
            d=allr[(allr.dataset==ds)&(allr.preset==pre)&(allr.model==model)];x,y=d[['fixed_fpr','fixed_recall']].mean()*100;xs,ys=d[['fixed_fpr','fixed_recall']].std(ddof=1)*100
            ax.errorbar(x,y,xerr=xs,yerr=ys,fmt=mark,color=colors[pre],ms=4,capsize=2,lw=1.1,alpha=.85,label=f'{labels[pre]} – {"SimpleRNN" if model=="RNN" else model}')
    ax.set_title(f'({chr(97+i)}) {ds}');ax.set_xlabel('False-positive rate (%)');ax.set_ylabel('DoS recall (%)');ax.grid(alpha=.2)
h,l=axs[0].get_legend_handles_labels();fig.legend(h,l,loc='lower center',ncol=3,frameon=False,fontsize=7.4);fig.subplots_adjust(left=.09,right=.98,wspace=.42,bottom=.29,top=.88);save(fig,'Fig2_Recall_FPR_Tradeoff')
# Fig. 3, PR curves and per-seed mean ± sample SD at common recall grid.
pr=pd.read_csv(a.posthoc/'07_pr_curve_summary.csv');cal=pd.read_csv(a.posthoc/'06_calibration_bins_summary.csv');summary=pd.read_csv(a.posthoc/'03_summary_mean_sd.csv');panels=[(ds,m) for ds in ['UNSW-NB15','CICDoS2017'] for m in ['DNN','RNN']]
fig,axs=plt.subplots(2,2,figsize=(6.6,5.1));
for i,((ds,m),ax) in enumerate(zip(panels,axs.flat)):
    for pre,ls in [('B_NOSMOTE','-'),('B_SMOTE','--')]:
        d=pr[(pr.dataset==ds)&(pr.model==m)&(pr.preset==pre)].sort_values('recall');s=summary[(summary.dataset==ds)&(summary.model==m)&(summary.preset==pre)].iloc[0];x=d.recall.to_numpy()*100;y=d['mean'].to_numpy()*100;sd=d['std'].to_numpy()*100;ax.plot(x,y,color=colors[pre],ls=ls,lw=1.3,label=f'{labels[pre]} (AP {s.ap_mean*100:.2f}%)');ax.fill_between(x,np.clip(y-sd,0,100),np.clip(y+sd,0,100),color=colors[pre],alpha=.12)
    ax.set(xlim=(0,100),ylim=(0,102),xlabel='Recall (%)',ylabel='Precision (%)');ax.set_title(f'({chr(97+i)}) {ds} – {"SimpleRNN" if m=="RNN" else m}');ax.grid(alpha=.18);ax.legend(loc='lower left',frameon=False,fontsize=7)
fig.tight_layout(pad=1.0);save(fig,'Fig3_Precision_Recall')
fig,axs=plt.subplots(2,2,figsize=(6.6,5.6));
for i,((ds,m),ax) in enumerate(zip(panels,axs.flat)):
    ax.plot([0,1],[0,1],color='#777777',ls=':',lw=1,label='Perfect calibration')
    for pre,var,sty,marker in [('B_NOSMOTE','raw','-','o'),('B_SMOTE','raw','--','s'),('B_SMOTE','prior_adjusted','-.','^')]:
        d=cal[(cal.dataset==ds)&(cal.model==m)&(cal.preset==pre)&(cal.variant==var)].sort_values('bin');assert len(d)>0,(ds,m,var,cal.variant.unique());key='corrected' if var!='raw' else pre;ax.plot(d.mean_pred,d.fraction_positive,color=colors[key],ls=sty,marker=marker,ms=3,lw=1.2,label=labels[key])
    ax.set(xlim=(-.015,1.015),ylim=(-.015,1.015),xlabel='Mean predicted probability',ylabel='Observed positive fraction');ax.set_title(f'({chr(97+i)}) {ds} – {"SimpleRNN" if m=="RNN" else m}');ax.grid(alpha=.18);ax.set_aspect('equal',adjustable='box')
h,l=axs.flat[0].get_legend_handles_labels();fig.legend(h,l,loc='lower center',ncol=2,frameon=False,fontsize=8);fig.subplots_adjust(left=.10,right=.99,wspace=.42,hspace=.48,bottom=.16,top=.94);save(fig,'Fig4_Calibration')
for f in sorted(a.output.glob('*.png')):
    with Image.open(f) as im:print(f.name,im.size,im.info.get('dpi'))
