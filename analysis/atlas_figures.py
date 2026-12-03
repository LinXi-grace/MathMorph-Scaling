"""Recreate the synthesis figures from released measurements and archived bootstrap fits."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from fit import load
from common import U, fold
F = U.parent / "figures"
atlas = pd.read_csv(U/"scaling_atlas.csv")
rank = pd.read_csv(U/"abilities.csv")
proofs = pd.read_parquet(U/"matched_proofs.parquet")
keys = ["corpus","item","model","run","body"]
strict = proofs.merge(pd.read_csv(U/"identical_sample.csv",dtype={"run":str})[keys],on=keys,validate="1:1")
teal, ochre, blue = "#08685c", "#ad4e23", "#485f91"
plt.rcParams.update({"font.size":9,"axes.spines.top":False,"axes.spines.right":False,"axes.labelcolor":"#253e39","pdf.fonttype":42})
def save(fig,name):
    fig.tight_layout(pad=1.3)
    fig.savefig(F/(name+".png"),dpi=190,bbox_inches="tight");plt.close(fig)
def estimates(panel,metric,axis,subset):
    return atlas[(atlas.panel==panel)&(atlas.metric==metric)&(atlas.axis==axis)&(atlas.subset==subset)&atlas.controls.isna()&atlas.family_removed.isna()&~atlas.family_within]
def bars(ax,labels,values,caption,color=teal):
    ax.barh(labels,values,color=color);ax.invert_yaxis();ax.set_xlabel(caption)
def curve(ax,frame,panel,metric,axis,subset,cross=False):
    names,_=load(axis)
    g=frame[frame.model.isin(names)].dropna(subset=[metric]).groupby(["item","model"],as_index=False).agg({metric:"mean","fold_key":"first"})
    g=g[g.groupby("item").model.transform("size")>=2].copy()
    def position(m,k):
        ms,v=load(axis+("_fold"+str(fold(k)) if cross else ""))
        return 100*v[0,ms.index(m)]
    g["x"]=[position(m,k) for m,k in zip(g.model,g.fold_key)]
    e=estimates(panel,metric,axis,subset);e=e[e.cut==.75].set_index("term")
    assert len(g)==e.iloc[0].cells and g.item.nunique()==e.iloc[0]['items']
    lo,hi=e.loc["lower"],e.loc["upper"]
    def fitted(x):return np.where(x<=75,lo.effect,hi.effect)*(x-75)/10
    g["pred"]=fitted(g.x);g["adj"]=g[metric]-(g[metric]-g.pred).groupby(g.item).transform("mean")
    g["w"]=1/(g.groupby("item").model.transform("size")-1)
    pts=[]
    for m,b in g.groupby("model"):
        pts.append([panel,m,np.average(b.x,weights=b.w),np.average(b.adj,weights=b.w),len(b)])
    p=pd.DataFrame(pts,columns=["panel","model","rank","adjusted","cells"])
    for left,right,r in [(g.x.min(),75,lo),(75,g.x.max(),hi)]:
        x=np.linspace(left,right,80);delta=(x-75)/10
        ax.fill_between(x,np.minimum(delta*r.low,delta*r.high),np.maximum(delta*r.low,delta*r.high),color=teal,alpha=.16)
        ax.plot(x,fitted(x),color=teal,lw=2)
    historical = p.model.isin(hist.model)
    ax.scatter(p['rank'],p.adjusted,s=7+32*np.sqrt(p.cells/p.cells.max()),color=np.where(historical,blue,ochre),alpha=.72)
    label_sets = {
        "area": [("Pythagoras-LM/Pythagoras-Prover-4B","Pythagoras"),("openai/gpt-62-sol | gpt-6.2 sol (max)","6.2 Sol")],
        "log_words": [("qwen/qwen3.5_2b | qwen3.5-2b","Qwen 2B"),("openai/gpt-62-sol | gpt-6.2 sol (max)","6.2 Sol")],
        "top_width": [("glm/glm-51 | glm 5.1","GLM 5.1"),("openai/gpt-62-sol | gpt-6.2 sol (max)","6.2 Sol")]}
    for model, label in label_sets[metric]:
        hit=p[p.model==model].iloc[0]
        right=hit['rank']>85
        ax.annotate(label,(hit['rank'],hit.adjusted),xytext=(-4 if right else 3,5),textcoords="offset points",ha="right" if right else "left",fontsize=6.7)
    ax.axvline(75,color="grey",ls=":",lw=1);ax.set_xlim(-2,102);ax.set_xlabel("Ability percentile");ax.axhline(0,color="grey",lw=.5)
    return p
hist=pd.read_parquet(U/"combined_machine_cells.parquet");hist["item"]="miniF2F|"+hist.item;hist["fold_key"]=hist.item
common=proofs[(proofs.status=="passed")&proofs.parsed].dropna(subset=["tokens","new_tokens","helper","top_width","top_depth","compression_log","nodes","width","depth","area","tree","kernel_depth","dag","kernel_log_expansion","kernel_log_sharing"]).copy()
common["area"]=np.log1p(common.area)
q=pd.read_parquet(U/"answer_lengths.parquet")
strict["top_width"]=np.log1p(strict.top_width)
fig,axes=plt.subplots(1,3,figsize=(9.3,3.45))
points=[]
for ax,g,p,m,a,ss,c,title in zip(axes,[pd.concat([hist,common]),q,strict],["Historical + research formal","ArXivMath answer length","ArXivLean all"],["area","log_words","top_width"],["linked_floor","general","general"],["all","all","identical"],[False,True,False],["A  Historical + research","B  Numerical explanations","C  Research proofs"]):
    points.append(curve(ax,g,p,m,a,ss,c));ax.set_title(title,loc="left",fontsize=10)
    ax.set_ylabel({"area":"Adjusted log live-claim area","log_words":"Adjusted log words","top_width":"Adjusted log declaration width"}[m])
pd.concat(points).to_csv(F/"model_points.csv",index=False);save(fig,"ability_atlas")
fig,(a,b)=plt.subplots(1,2,figsize=(8.2,3.1))
for i,(name,axis) in enumerate([("General configurations","general"),("Historical runs","specialist"),("Weakly linked","linked_floor")]):
    rr=rank[rank.axis==axis];a.scatter(rr.rank_pct,np.full(len(rr),i),s=8,alpha=.4,color=[teal,ochre,blue][i]);a.text(102,i,str(len(rr)),va="center")
a.set_yticks(range(3),["General","Historical","Linked"]);a.set_xlim(-3,120);a.set_xlabel("Within-scale percentile");a.set_title("A  Calibration coverage",loc="left")
items=["Historical + research formal","ArXivMath answer length","ArXivLean all"];labs=["Mixed formal","Numerical","Research Lean"]
for j,(p,m,axis,ss) in enumerate(zip(items,["area","log_words","top_width"],["linked_floor","general","general"],["all","all","identical"])):
    v=estimates(p,m,axis,ss).query("cut==.75").iloc[0]
    for k,(field,color) in enumerate([("lower_paired_items",blue),("upper_paired_items",teal)]):
        b.barh(j+(k-.5)*.35,v[field],height=.32,color=color,label=["Lower","Upper"][k] if j==0 else None);b.text(v[field]+3,j+(k-.5)*.35,str(int(v[field])),va="center",fontsize=8)
b.set_yticks(range(3),labs);b.set_xlim(0,430);b.legend(frameon=False,fontsize=8);b.set_xlabel("Targets with ≥2 configurations in range");b.set_title("B  Observable comparisons",loc="left")
save(fig,"coverage")
fig,(a,b)=plt.subplots(1,2,figsize=(8.1,3.25))
st=pd.read_csv(U/"static_effects.csv").query("group=='local_all'").set_index("metric").loc[["nodes","width","depth","area","multi"]]
a.errorbar(st['diff'],range(len(st)),xerr=[st['diff']-st.lo,st.hi-st['diff']],fmt='o',color=teal);a.set_yticks(range(len(st)),["Named nodes","Width","Depth","Live area","Multiply used"]);a.axvline(0,c="gray",lw=.7);a.invert_yaxis();a.set_xlabel("Machine minus human (original units)");a.set_title("A  Same theorem, different author",loc="left",fontsize=10)
disp=pd.read_csv(U/"historical_dispersion.csv").dropna(subset=["within_model"]).groupby("metric")[["between_models","within_model"]].mean().loc[["tokens","width","area"]]
disp.plot.barh(ax=b,color=[ochre,blue]);b.set_ylabel("");b.set_xlabel("Mean absolute log difference");b.legend(["Between models","Within model"],fontsize=8,frameon=False);b.set_title("B  Distinct successful programs",loc="left",fontsize=10)
save(fig,"variation")
fig,(a,b)=plt.subplots(1,2,figsize=(8.2,3.0))
for j,met in enumerate(["top_width","width","area"]):
    for i,w in enumerate(["march","june","september"]):
        r=estimates("ArXivLean "+w,met,"general","identical").query("term=='linear'").iloc[0]
        a.plot([r.low,r.high],[i+.16*(j-1)]*2,color=[teal,ochre,blue][j])
        a.scatter(r.effect,i+.16*(j-1),s=14,color=[teal,ochre,blue][j],label=["Decl. width","Local width","Live area"][j] if i==0 else None)
a.axvline(0,color="gray",lw=.8);a.set_yticks(range(3),["Mar (5)","Jun (13)","Sep (40)"]);a.legend(frameon=False,fontsize=7);a.set_xlabel("Within-target slope per rank decile");a.set_title("A  Three ArXivLean editions",loc="left")
lib=pd.read_csv(U/"library_edits.csv").merge(rank[rank.axis=="general"][["model","rank_pct"]],on="model")
for m,g in lib.groupby("model"):
    b.scatter(g.rank_pct.iloc[0],g.compression_percent.mean(),s=38,color=teal)
    b.plot([g.rank_pct.iloc[0]]*2,g.compression_percent.quantile([.25,.75]),color=teal)
b.set_xlabel("Ability percentile");b.set_ylabel("Compression (%)");b.set_title("B  Library rewriting",loc="left")
save(fig,"tasks")
fig,(a,b)=plt.subplots(1,2,figsize=(8.1,3.0))
fam=pd.read_csv(U/"family_transfer.csv")
for mode,build,label,col in [("used","build","Isolate d",teal),("machine_used","machine_build","Subtract",ochre)]:
    for k,unit in enumerate(["dag","tree"]):
        diff=fam[fam['mode']=='base'][unit].sum()-fam[fam['mode'].isin([mode,build])][unit].sum()
        denom=fam[fam['mode']=='base'][unit].sum()
        a.bar(k+(-.18 if mode=="used" else .18),100*diff/denom,width=.33,color=col,label=label if k==0 else None)
a.set_xticks([0,1],["Shared DAG","Expression tree"]);a.set_ylabel("Net savings (% of baseline)");a.legend(frameon=False,fontsize=8);a.set_title("A  Same 21 target theorems",loc="left")
for j,split in enumerate(["fixed","rolling"]):
    df=pd.read_csv(U/f"solver_{split}.csv")
    for k,var in enumerate(["base","plus"]):
        n=df[var].count();b.bar(j+(k-.5)*.34,n/len(df)*100,width=.32,color=[blue,teal][k],label=["Base","+100 lemmas"][k] if j==0 else None);b.text(j+(k-.5)*.34,n/len(df)*100+.4,str(n),ha="center")
b.set_xticks([0,1],["Fixed (450)","Rolling (1,187)"]);b.set_ylabel("Verified successes (%)");b.legend(frameon=False,fontsize=8);b.set_title("B  Bounded proof search",loc="left");save(fig,"function")
fig,(a,b)=plt.subplots(1,2,figsize=(8.1,3.15))
fp=pd.read_csv(U/"first_proof.csv").query("batch==3 and all_reviewers_full");fp=fp[fp.groupby("item").model.transform("nunique")>1]
for i,(m,g) in enumerate(fp.groupby("model")):
    a.scatter(g.item.str[-2:],g.words/g.words_human,label=m,s=33,marker=['o','s','^','D'][i])
a.axhline(1,c='gray',ls=':');a.set_xlabel("First Proof III problem");a.set_ylabel("Words / mathematician words");a.legend(fontsize=7,frameon=False);a.set_title("A  Unanimous full credit",loc="left")
g=fp[fp.item=='problem-01'].sort_values("words");bars(b,[*g.model,"Mathematician"],[*g.lemma_labels,g.lemma_labels_human.iloc[0]],"Labeled lemmas");b.set_title("B  Problem 01",loc="left");save(fig,"strategies")
wanted=["Pythagoras-LM/Pythagoras-Prover-4B","Kimina (release label)","Goedel V2 32B","DeepSeek Prover V2 7B","deepseek/deepseek_r1 | deepseek-r1","openai/o4-mini--high | o4-mini (high)","openai/gpt-55 | gpt-5.5 (xhigh)","openai/gpt-61-sol | gpt-6.1 sol (max)","openai/gpt-62-astra | gpt-6.2 astra (max)","openai/gpt-62-sol | gpt-6.2 sol (max)"]
sel=rank[(rank.axis=="linked_floor")&rank.model.isin(wanted)].sort_values("rank_pct")
fig,ax=plt.subplots(figsize=(7.8,3.45))
for i,r in enumerate(sel.itertuples()):
    col=ochre if r.model in wanted[:4] else teal
    ax.plot([r.rank_lo,r.rank_hi],[i,i],color=col);ax.scatter(r.rank_pct,i,s=22,color=col)
ax.set_yticks(range(len(sel)),[m.split(" | ")[-1].split("/")[-1] for m in sel.model]);ax.set_xlabel("Linked rank percentile and 95% bootstrap interval");ax.set_xlim(-1,102)
save(fig,"linked_ranks")
