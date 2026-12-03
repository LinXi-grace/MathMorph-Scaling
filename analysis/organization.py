"""Conditional shape, helper-exposure and cost diagnostics from frozen measurements."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from common import U, fold

OUT = U.parent / "figures"
A = pd.read_csv(U / "abilities.csv")
rows = []


def rank(frame, axis="general", latent=False):
    parts = []
    for f, part in frame.groupby("fold"):
        name = f"general_fold{f}" if axis == "general" and f >= 0 else axis
        a = A[A.axis.eq(name)].copy()
        a["x"] = a.rank_pct
        if a.x.max() > 1:
            a.x /= 100
        if latent:
            q = a.score.quantile([.25, .75])
            a["x"] = (a.score - q.iloc[1]) / (q.iloc[1] - q.iloc[0]) + .75
        parts.append(part.merge(a[["model", "x"]], on="model", validate="many_to_one"))
    return pd.concat(parts, ignore_index=True)


def design(d, shape):
    d = d.groupby(["item","model","fold_key"], as_index=False)[["x","y"]].mean()
    d = d[d.groupby("item").model.transform("size") > 1].copy()
    d["extra"] = d.x.clip(lower=.75) - .75 if shape == "hinge" else (d.x-.75)**2
    cols = ["x"] if shape == "linear" else ["x","extra"]
    g = d.groupby("item")
    centered = d[cols+["y"]] - g[cols+["y"]].transform("mean")
    w = 1 / (g.x.transform("size").to_numpy()-1)
    return d, centered[cols].to_numpy(), centered.y.to_numpy(), w


def fit(label, frame, shape="hinge", bootstrap=True):
    d,X,y,w = design(frame, shape)
    groups, ids = np.unique(d.fold_key,return_inverse=True)
    def sums(v):
        return np.bincount(ids,weights=v,minlength=len(groups))
    gram = np.stack([sums(x*z*w) for x in X.T for z in X.T],axis=1)
    rhs = np.stack([sums(x*y*w) for x in X.T],axis=1)
    rng = np.random.default_rng(20261203)
    mult = np.ones((1,len(groups)))
    if bootstrap:
        mult = np.vstack([mult,rng.multinomial(len(groups),np.full(len(groups),1/len(groups)),size=1000)])
    n = X.shape[1]
    G = (mult @ gram).reshape(-1,n,n)
    good = np.linalg.eigvalsh(G)[:,0]>1e-9
    co = np.linalg.solve(G[good],(mult @ rhs)[good,:,None])[:,:,0]
    terms = {"slope":.1*co[:,0]}
    if shape=="hinge":
        terms = {"lower":.1*co[:,0],"upper":.1*co.sum(axis=1),"bend":.1*co[:,1]}
    if shape=="quadratic":
        terms = {"derivative_25":.1*(co[:,0]-co[:,1]),"derivative_90":.1*(co[:,0]+.3*co[:,1])}
    upper = d[d.x>.75]
    for term, v in terms.items():
        interval = np.quantile(v[1:],[.025,.975]) if bootstrap else [np.nan]*2
        rows.append(dict(analysis=label,shape=shape,term=term,estimate=v[0],low=interval[0],high=interval[1],
                         items=d.item.nunique(),models=d.model.nunique(),cells=len(d),clusters=len(groups),
                         upper_models=upper.model.nunique(),upper_pairs=(upper.groupby("item").size()>1).sum()))
    return d


def comparison():
    correct = pd.read_parquet(U/"answer_lengths.parquet").assign(correct=True)
    wrong = pd.read_parquet(U/"incorrect_lengths.parquet").assign(correct=False)
    raw = pd.concat([correct,wrong]).rename(columns={"log_words":"y"})
    raw["fold"] = raw.fold_key.map(fold)
    allrows = rank(raw)
    successes = allrows[allrows.correct]
    candidates = set(A[A.axis.eq("no_arxiv")].model)
    common = successes[successes.model.isin(candidates)]
    eligible = common.groupby("item").model.nunique().loc[lambda x:x>1].index
    full = fit("General, correct",successes)
    fit("Same targets, all configurations",successes[successes.item.isin(eligible)])
    fit("Complementary targets",successes[~successes.item.isin(eligible)])
    coverage = full[["item"]].drop_duplicates().assign(retained=lambda t:t.item.isin(eligible))
    coverage["edition"] = coverage.item.str.split("#").str[0]
    coverage.groupby("edition").retained.agg(["sum","size"]).rename(columns={"sum":"retained","size":"full"}).to_csv(U/"composition_editions.csv")
    retained = fit("Same targets, 24 configurations",common)
    fit("Contest axis, 24 configurations",rank(raw[raw.correct],"no_arxiv"))
    fit("Latent BT, correct (IQR)",rank(raw[raw.correct],latent=True))
    fit("General, correct",successes,"quadratic")
    fit("All released answers",allrows)
    fit("Incorrect released answers",allrows[~allrows.correct])
    mixed = allrows.groupby(["item","model"]).correct.transform("nunique").eq(2)
    for passed, part in allrows[mixed].groupby("correct"):
        fit("Mixed cells, "+("correct" if passed else "incorrect"),part)
    paired = allrows[mixed].pivot_table(index=["item","model","fold_key","x"],columns="correct",values="y")
    fit("Mixed cells, correct minus incorrect",paired.assign(y=paired[True]-paired[False]).reset_index())
    for m in sorted(retained.model.unique()):
        fit("Omit "+m,common[common.model.ne(m)],bootstrap=False)
    # Held-out paper prediction of within-target contrasts, conditional on the released ranks.
    cv = []
    for sample,frame in [("all",successes),("restricted",common)]:
        for shape in ["linear","hinge","quadratic"]:
            d,X,y,w = design(frame,shape)
            f = d.fold_key.map(fold).to_numpy()
            for i in range(5):
                train,test = f!=i,f==i
                b = np.linalg.lstsq(X[train]*np.sqrt(w[train,None]),y[train]*np.sqrt(w[train]),rcond=None)[0]
                cv.append(dict(sample=sample,shape=shape,fold=i,sse=sum(w[test]*(y[test]-X[test]@b)**2),weight=sum(w[test])))
    pd.DataFrame(cv).to_csv(U/"shape_prediction.csv",index=False)
    return full,retained


def helper():
    keys = ["corpus","item","model","run","body"]
    d = pd.read_parquet(U/"matched_proofs.parquet").merge(pd.read_csv(U/"identical_sample.csv",dtype=str)[keys],on=keys,validate="one_to_one")
    d = rank(d.assign(fold=-1))
    d["exposed"] = d.top_nodes.gt(1)
    for label,y in [("Any reachable helper",d.exposed.astype(float)),("Reachable declarations",np.log1p(d.top_nodes)),
                    ("Declaration width",np.log1p(d.top_width)),("Kernel depth",np.log1p(d.kernel_depth))]:
        fit(label,d.assign(y=y),"linear")
    fit("Declarations given helper",d[d.exposed].assign(y=np.log1p(d.loc[d.exposed,"top_nodes"])),"linear")
    fit("Width given helper",d[d.exposed].assign(y=np.log1p(d.loc[d.exposed,"top_width"])),"linear")
    # Joint max-standardized-deviation band across three retrospective endpoints.
    endpoints = ["units", "local_width", "kernel_depth_log"]
    measures = d.assign(units=np.log1p(d.top_nodes),local_width=np.log1p(d.width),
                        kernel_depth_log=np.log1p(d.kernel_depth))
    # Paired rank perturbations and paper resamples use the same index for all outcomes.
    cells = measures.groupby(["item","model","fold_key"],as_index=False)[endpoints].mean()
    weight = 1/(cells.groupby("item").item.transform("size").to_numpy()-1)
    axis = np.load(U/"general.npz")
    rank_draws = axis["ranks"][:,pd.Index(axis["models"]).get_indexer(cells.model)]
    paper, ip = np.unique(cells.fold_key,return_inverse=True)
    rng = np.random.default_rng(647)
    weights = np.vstack([np.ones(len(paper)),rng.multinomial(len(paper),np.full(len(paper),1/len(paper)),size=len(rank_draws)-1)])[:,ip]*weight
    xc = pd.DataFrame(rank_draws.T).groupby(cells.item).transform(lambda z:z-z.mean()).to_numpy().T
    yc = (cells[endpoints]-cells.groupby("item")[endpoints].transform("mean")).to_numpy()
    slopes = .1*((weights*xc)@yc)/np.sum(weights*xc**2,axis=1)[:,None]
    se = slopes[1:].std(axis=0,ddof=1)
    critical = np.quantile(np.max(abs((slopes[1:]-slopes[0])/se),axis=1),.95)
    pd.DataFrame(dict(metric=endpoints,slope=slopes[0],low=slopes[0]-critical*se,
                      high=slopes[0]+critical*se,critical=critical)).to_csv(U/"joint_layers.csv",index=False)
    return d


def library():
    d = pd.read_csv(U/"library_edits.csv").dropna().copy()
    d["components"] = np.rint(d.width/d.width_per_component)
    assert np.allclose(d.components*d.width_per_component,d.width)
    # Relative to each library's own scale and each system's average editing behavior.
    Z = pd.get_dummies(d[["item","model"]],drop_first=True,dtype=float)
    Z.insert(0,"intercept",1.)
    x,y = np.log2(d.components).to_numpy(),d.compression_percent.to_numpy()
    def slope(weights):
        root = np.sqrt(weights)
        zw = Z.to_numpy()*root[:,None]
        residual = x*root-zw@np.linalg.lstsq(zw,x*root,rcond=None)[0]
        return residual@(y*root)/(residual@residual)
    group, ids = np.unique(d.item,return_inverse=True)
    rng = np.random.default_rng(891)
    draws = [slope(w[ids]) for w in rng.multinomial(len(group),np.full(len(group),1/len(group)),size=400)]
    pd.DataFrame([dict(libraries=len(group),systems=d.model.nunique(),edits=len(d),
        pp_per_doubling=slope(np.ones(len(d))),low=np.quantile(draws,.025),high=np.quantile(draws,.975))]).to_csv(U/"edit_returns.csv",index=False)


def transfer():
    costs = pd.read_csv(U/"family_transfer.csv")
    records = []
    for used,build in [("used","build"),("machine_used","machine_build")]:
        for metric in ["tree","dag"]:
            by_target = costs.pivot(index="k",columns="mode",values=metric)
            price = by_target.loc[0,build]
            gain = (by_target["base"]-by_target[used]).dropna().sort_index()
            for n,net in enumerate(gain.cumsum()-price,1):
                records.append(dict(route=used,metric=metric,horizon=n,net=net,build=price))
    pd.DataFrame(records).to_csv(U/"reuse_horizons.csv",index=False)


if __name__ == "__main__":
    full,retained = comparison()
    d = helper()
    transfer()
    library()
    results = pd.DataFrame(rows)
    results.to_csv(U/"organization_diagnostics.csv",index=False)
    fig,axes = plt.subplots(1,2,figsize=(8.1,3.2),constrained_layout=True)
    labels = ["General, correct","Same targets, all configurations","Same targets, 24 configurations","Contest axis, 24 configurations"]
    for i,label in enumerate(labels):
        r=results[(results.analysis==label)&(results.term=="bend")].iloc[0]
        axes[0].errorbar(r.estimate,3-i,xerr=[[r.estimate-r.low],[r.high-r.estimate]],fmt="o",color="#13685f")
    axes[0].set_yticks(range(4),["24, contest rank","24, broad rank","All on shared items","All correct"])
    axes[0].axvline(0,color=".6",lw=.8)
    axes[0].set_xlabel("Upper minus lower slope per 10 percentiles")
    axes[0].set_title("A   Which restriction changes the sign?",loc="left",fontsize=10)
    for frame,label,color in [(full,"Full","#246b67"),(retained,"Restricted","#ab5d30")]:
        positions=frame.groupby("model").x.median()
        axes[1].hist(positions,bins=np.linspace(0,1,11),histtype="step",linewidth=2,label=label,color=color)
    axes[1].axvline(.75,linestyle=":",color=".4")
    axes[1].set(xlabel="General ability percentile (fraction)",ylabel="Configurations")
    axes[1].legend(frameon=False)
    axes[1].set_title("B   Who supplies the upper segment?",loc="left",fontsize=10)
    fig.savefig(OUT/"composition.png",dpi=210)
    print("Reachable helper proofs",d.exposed.sum(),"of",len(d))
