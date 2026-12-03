"""Reuse the project's fixed ability axis and within-target regression."""
from pathlib import Path
import sys
P=Path(__file__).resolve().parents[1]/'data'
from fit import *
keys=['corpus','item','model','run','body']
points=pd.read_csv(U/'abilities.csv').query("axis=='general'")
ranks=dict(zip(points.model,points.rank_pct/100))
g=pd.read_parquet(P/'footprints.parquet')
g['rank']=g.model.map(ranks)
strict=pd.read_csv(U/'identical_sample.csv',dtype=str)[keys]
h=g.merge(strict,on=keys,validate='many_to_one')
metrics=['log_n','fields','modules','entropy','cross_field','cross_community','mean_log_degree','hub_share',
         'module_distance','module_far','disconnected','theorem_near','theorem_near_no_hub','distance_excess']
controls=('log_n','log_tokens','log_units')
for (policy,kind), z in h.groupby(['policy','kind']):
    panel=policy+'/'+kind
    regress(panel,z,metrics,'general',block='paper')
    regress(panel,z,metrics[1:],'general',controls=controls,block='paper')
    hi=z[z['rank']>.75]
    regress(panel,hi,metrics,'general',subset='above 75',block='paper')
    regress(panel,hi,metrics[1:],'general',subset='above 75',controls=controls,block='paper')
    if policy=='screened':
        regress(panel,z,metrics[1:],'general',subset='same family',controls=controls,family_fe=True,block='paper')
        regress(panel,z,metrics[1:],'general',subset='automation proxy',controls=controls+('auto_per_100',),block='paper')
        for metric in metrics[1:]:
            exact=z.copy()
            exact['target_item']=exact.item
            exact['item']=exact.item+'@'+exact.n.astype(str)
            regress(panel,exact,[metric],'general',subset='exact count',block='paper')
        for fam in sorted(z.family.unique()):
            regress(panel,z,metrics[1:],'general',subset='family deletion',drop=fam,controls=controls,block='paper')
        regress(panel,z[z.wave.eq('september')],metrics[1:],'general',subset='September',controls=controls,block='paper')
        wide=g[(g.policy==policy)&(g.kind==kind)].copy()
        regress(panel,wide,metrics[1:],'general',subset='all certified with ranks',controls=controls,block='paper')
pd.DataFrame(results).to_csv(P/'network_scaling.csv',index=False)

# Both endpoints belong to the strict cohort. Pair-regression paper resampling preserves all its dependent pairs.
pairs=pd.read_parquet(P/'routes.parquet')
same = pairs.assign(same_model=pairs.a.eq(pairs.b)).groupby(['policy','kind','item','same_model']).jaccard.median().unstack()
if {True,False}<=set(same.columns):
    same.dropna().to_csv(P/'repeat_overlap.csv')
pairs=pairs[pairs.a.ne(pairs.b)].copy()
# The original paths also contain submissions outside the strict cohort. Use keys per run in routes.
for side in ['a','b']:
    q=strict.rename(columns={'model':side,'body':side+'_body','run':side+'_run'})
    pairs=pairs.merge(q[['item',side,side+'_body',side+'_run']],on=['item',side,side+'_body',side+'_run'],validate='many_to_one')
pairs['min_rank']=np.minimum(pairs.a.map(ranks),pairs.b.map(ranks))
pairs['gap']=abs(pairs.a.map(ranks)-pairs.b.map(ranks))
pairs['midpoint']=(pairs.a.map(ranks)+pairs.b.map(ranks))/2
pairs['same_family']=pairs.a.map(family).eq(pairs.b.map(family)).astype(float)
stats=[]
for (kind,policy),k in pairs.groupby(['kind','policy']):
    for scope,g in [('all',k),('above 75',k[k.min_rank>.75])]:
        for met in ['jaccard','overlap','js']:
            v=g.groupby(['item','paper','a','b'],as_index=False)[[met,'midpoint','gap','size','imbalance','same_family']].mean()
            v=v[v.groupby('item').a.transform('size')>1]
            x=['midpoint','gap','size','imbalance','same_family']
            u=v[x+[met]]-v.groupby('item')[x+[met]].transform('mean')
            X=u[x].to_numpy();y=u[met].to_numpy()
            w=1/v.groupby('item').a.transform('size').to_numpy()
            paper,ids=np.unique(v.paper,return_inverse=True)
            gram=np.stack([np.bincount(ids,weights=w*a*b) for a in X.T for b in X.T],axis=1)
            rhs=np.stack([np.bincount(ids,weights=w*a*y) for a in X.T],axis=1)
            rng=np.random.default_rng(79)
            samples=np.vstack([np.ones(len(paper)),rng.multinomial(len(paper),np.full(len(paper),1/len(paper)),400)])
            co=np.einsum('bij,bj->bi',np.linalg.pinv((samples@gram).reshape(-1,len(x),len(x)),hermitian=True),samples@rhs)*.1
            for i in range(2):
                lo,hi=np.quantile(co[1:,i],[.025,.975])
                stats.append(dict(kind=kind,policy=policy,scope=scope,metric=met,term=x[i],estimate=co[0,i],low=lo,high=hi,
                                  items=v.item.nunique(),pairs=len(v),median=v[met].median()))
pd.DataFrame(stats).to_csv(P/'pair_scaling.csv',index=False)

# Equal-weight target summaries for the field- and degree-matched counterfactual.
v=h[(h.policy=='screened') & (h.kind=='helpers')].dropna(subset=['distance_excess'])
q=v.groupby(['item','paper','model']).distance_excess.mean().groupby(['item','paper']).mean().reset_index()
by_paper=q.groupby('paper').distance_excess.agg(['sum','size']).to_numpy()
rng=np.random.default_rng(22)
draws=by_paper[rng.integers(len(by_paper),size=(4000,len(by_paper)))].sum(axis=1)
lo,hi=np.quantile(draws[:,0]/draws[:,1],[.025,.975])
rng=np.random.default_rng(33)
samples=rng.integers(len(by_paper),size=(4000,len(by_paper)))
paper_values=[group.distance_excess.to_numpy() for _,group in q.groupby('paper')]
median_draws=[np.median(np.concatenate([paper_values[j] for j in draw])) for draw in samples]
median_lo,median_hi=np.quantile(median_draws,[.025,.975])
pd.DataFrame([dict(items=len(q),papers=len(by_paper),effect=q.distance_excess.mean(),low=lo,high=hi,
                   median=q.distance_excess.median(),median_low=median_lo,median_high=median_hi,
                   negative_items=(q.distance_excess<0).sum())]).to_csv(P/'null_baseline.csv',index=False)
