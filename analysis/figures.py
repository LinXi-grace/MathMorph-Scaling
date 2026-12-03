from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
root=Path(__file__).resolve().parents[1]
d=pd.read_csv(root/"figures/refitted.csv")
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,"axes.spines.top":False,"axes.spines.right":False,"pdf.fonttype":42})
def forest(ax,rows):
    ax.axvline(0,color="#8c9290",lw=.9)
    for i,(label,r,color) in enumerate(rows):
        ax.plot([r.low,r.high],[i,i],color=color,lw=1.8)
        ax.plot(r.effect,i,"o",color=color,ms=5)
    ax.set_yticks(range(len(rows)),[r[0] for r in rows]);ax.invert_yaxis()
    ax.grid(axis="x",alpha=.16);ax.spines["left"].set_visible(False);ax.tick_params(axis="y",length=0)
    ax.set_xlabel("Slope per 10 ability-rank percentiles")
def row(panel,metric,subset="identical",term="linear"):
    t=d[(d.panel==panel)&(d.metric==metric)&(d.subset==subset)&(d.term==term)]
    assert len(t)==1
    return t.iloc[0]
def save(fig,name):
    fig.tight_layout(pad=1.1);fig.savefig(root/f"figures/{name}.pdf",bbox_inches="tight");fig.savefig(root/f"figures/{name}.png",dpi=175,bbox_inches="tight");plt.close(fig)
p="ArXivLean all";teal="#00685f";blue="#405283";rust="#a54226"
fig,ax=plt.subplots(figsize=(6.8,3.35))
labels=[("New source tokens","new_tokens"),("Auxiliary declarations","helper"),("Declaration width","top_width"),("Declaration depth","top_depth"),("Local claim width","width"),("Local claim depth","depth"),("Local memory area","area"),("Kernel tree size","tree"),("Kernel depth","kernel_depth"),("Kernel DAG size","dag")]
forest(ax,[(label,row(p,m),(teal if i<4 else blue if i<7 else rust)) for i,(label,m) in enumerate(labels)])
save(fig,"representation")
fig,(a,b)=plt.subplots(1,2,figsize=(7.1,2.65),gridspec_kw={"width_ratios":[1,1]})
rows=[]
for label,m in [("Width","top_width"),("Depth","top_depth"),("Sharing","compression_log")]:
    rows.extend([(label+" · raw",row(p,m),teal),(label+" · fixed size",row(p,m,"topology"),blue)])
forest(a,rows);a.set_title("A   Declaration graph",loc="left",fontsize=10)
rows=[]
for panel,metric,label,sub in [(p,"top_width","Formal width","identical"),("ArXivMath answer length","log_words","Answer length","all")]:
    for term in ("lower","upper"):rows.append((label+" · "+term,row(panel,metric,sub,term),teal if term=="lower" else rust))
forest(b,rows);b.set_title("B   Two ability ranges",loc="left",fontsize=10)
save(fig,"size_and_range")
