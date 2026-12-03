"""Equal-target within-item regression. Refit from calibration ranks and target-cluster weights."""
from common import *
from functools import lru_cache
from scipy.stats import rankdata
@lru_cache(None)
def load(axis):
 d=np.load(U/(axis+'.npz'));return list(d['models']),d['ranks']
results=[]; skipped=[]
def regress(panel,d,metrics,axis, *, subset='all', controls=(), shape='linear',cut=.75, drop='', cross=False, nboot=B, family_fe=False, scale='rank', block='item'):
 names,ranks=load(axis);g=d.copy();g['item']=g.item.astype(str)
 if drop and drop not in set(g.loc[g.model.isin(names),'model'].map(family)):return
 if drop:g=g[g.model.map(family)!=drop]
 g=g[g.model.isin(names)].copy()
 if 'fold_key' not in g:g['fold_key']=g.item
 if 'target_item' not in g:g['target_item']=g.item
 if block not in g:g[block]=g.item
 caches={}
 for met in metrics:
  design=list(dict.fromkeys([met,*controls]));v=g.dropna(subset=design)
  if v.empty:continue
  v=v.groupby(['item','model'],as_index=False).agg({**{k:'mean' for k in design},**{k:'first' for k in dict.fromkeys(['fold_key',block,'target_item']) if k not in ('item','model')}})
  unit='item'
  if family_fe:
   v['within']=v.item+'|'+v.model.map(family);unit='within'
  v=v[v.groupby(unit).model.transform('size')>=2].sort_values([unit,'model'])
  if not len(v):continue
  y=v[met].to_numpy()
  key=(tuple(zip(v.item,v.model)),tuple(v.fold_key),tuple(v[block]),controls,shape,cut,cross,nboot)
  if key not in caches:
   I,grp=np.unique(v[unit],return_inverse=True);cnt=np.bincount(grp);starts=np.r_[0,np.cumsum(cnt)[:-1]]
   targets,cs=np.unique(v[block],return_inverse=True);nt=len(targets)
   if nt<2:continue
   ns=[names.index(m) for m in v.model];N=nboot+1
   xx=np.repeat(ranks[:1,ns],N,axis=0) if ranks.shape[0]<N else ranks[:N,ns].copy()
   if cross:
    fs=v.fold_key.map(fold).to_numpy()
    for f in np.unique(fs):
     nsf,rf=load(axis+'_fold'+str(f));cols=np.where(fs==f)[0]
     if any(v.model.iloc[i] not in nsf for i in cols):raise ValueError((axis,f))
     xx[:,cols]=rf[:N,[nsf.index(v.model.iloc[i]) for i in cols]]
   x0=xx[0];knots=cut
   low=v[x0<=knots];high=v[x0>knots]
   support=[low.model.nunique(),high.model.nunique(),low.loc[low.groupby(unit).model.transform('nunique')>=2,'target_item'].nunique(),high.loc[high.groupby(unit).model.transform('nunique')>=2,'target_item'].nunique()]
   if shape=='hinge' and min(support)<2:
    skipped.append((panel,met,subset,'insufficient within-side support',*support));continue
   def center(a):return a-np.add.reduceat(a,starts,axis=1)[:,grp]/cnt[grp]
   X=[center(xx)]
   if shape=='hinge':X.append(center(np.maximum(xx-knots,0)))
   for col in controls:X.append(center(v[col].to_numpy()[None,:]))
   rng=np.random.default_rng(seed(panel+' weights'))
   weights=np.ones((N,len(v)))
   if nboot:weights[1:]=rng.multinomial(nt,np.ones(nt)/nt,size=nboot)[:,cs]
   weights/= (cnt[grp]-1)
   A=np.stack([np.stack([np.sum(weights*x*z,axis=1) for z in X],axis=1) for x in X],axis=1)
   eig=np.linalg.eigvalsh(A);good=eig[:,0]>np.maximum(1e-9,1e-9*eig[:,-1])
   if not good[0]:continue
   inv=np.linalg.pinv(A,hermitian=True)
   caches[key]=X,weights,inv,good,starts,grp,cnt,support,x0
  X,weights,inv,good,starts,grp,cnt,support,x0=caches[key]
  yy=y-np.add.reduceat(y,starts)[grp]/cnt[grp]
  rhs=np.stack([np.sum(weights*xx*yy,axis=1) for xx in X],axis=1)
  coef=np.einsum('nij,nj->ni',inv,rhs)*.1
  vals={'linear':coef[:,0]} if shape=='linear' else {'lower':coef[:,0],'upper':coef[:,0]+coef[:,1],'upper_minus_lower':coef[:,1]}
  for term,vals_ in vals.items():
   draws=vals_[1:][good[1:]];ci=np.quantile(draws,[.025,.975]) if len(draws)>=max(30,.8*nboot) else [np.nan,np.nan]
   results.append(dict(panel=panel,metric=met,axis=axis,subset=subset,controls='+'.join(controls),family_removed=drop,family_within=family_fe,shape=shape,cut=cut if shape=='hinge' else None,term=term,items=v.target_item.nunique(),clusters=v[block].nunique(),models=v.model.nunique(),cells=len(v),families=v.model.map(family).nunique(),min_rank=100*min(x0),max_rank=100*max(x0),n_lower_models=support[0],n_upper_models=support[1],lower_paired_items=support[2],upper_paired_items=support[3],effect=vals_[0],low=ci[0],high=ci[1],valid_boot=len(draws),crossfit=cross))
