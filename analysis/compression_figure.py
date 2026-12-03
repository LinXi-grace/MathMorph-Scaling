"""Render the paper's comparison of absolute helper counts, shares and compression layers."""
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from common import U

mpl.rcParams.update({'font.size':9,'axes.spines.right':False,'axes.spines.top':False,
                     'axes.titleweight':'bold','font.family':'DejaVu Sans'})
d = pd.read_csv(U/'compression_scaling.csv')
d = d[d.controls.isna() & d.family_removed.isna() & ~d.family_within]
fig,axes=plt.subplots(1,3,figsize=(10,3.15),layout='constrained')
for ax,(title,rows,mul,xlabel) in zip(axes,[
    ('A   How many?',{'log_once':'Used once','log_profitable':'Positive saving','log_nonpositive':'No positive saving','log_outside':'Outside body reach'},1,'Log count slope'),
    ('B   What proportion?',{'once_share':'Used once','profitable_share':'Positive saving'},100,'Percentage-point slope'),
    ('C   Where is sharing?',{'live_bits':'Source inlining','kernel_sharing_bits':'Kernel tree / DAG','kernel_inline_bits':'Kernel binder expansion'},1,'Bit slope')]):
    for i,(metric,label) in enumerate(rows.items()):
        for case,offset,color in [('matched research proofs',.12,'#14766b'),('above 75',-.12,'#b35230')]:
            r=d[d.metric.eq(metric)&d.subset.eq(case)].iloc[0]
            ax.errorbar(r.effect*mul,len(rows)-i+offset,xerr=np.array([[r.effect-r.low],[r.high-r.effect]])*mul,
                        fmt='o',color=color,capsize=2.5,ms=4)
    ax.set_yticks(range(len(rows),0,-1),rows.values())
    ax.set_ylim(.5,len(rows)+.6)
    ax.axvline(0,lw=.8,color='.60')
    ax.set_xlabel(xlabel)
    ax.set_title(title,loc='left')
from matplotlib.lines import Line2D
axes[2].legend(handles=[Line2D([],[],color='#14766b',marker='o',label='Full matched range'),
                        Line2D([],[],color='#b35230',marker='o',label='Above percentile 75')],
               loc='lower right',bbox_to_anchor=(1,.07),frameon=False,fontsize=7.7)
fig.savefig(U.parent/'figures/compression.png',dpi=200)
