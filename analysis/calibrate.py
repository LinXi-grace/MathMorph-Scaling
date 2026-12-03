"""Item-matched fractional Bradley–Terry fit with task-cluster bootstrap and explicit bridge sensitivity."""
from common import *
from scipy.special import expit
from scipy.stats import rankdata
import json
def bt(w):
 # Penalize scores around the component mean to stabilize all-win / all-loss cases.
 n=len(w);x=np.zeros(n);t=w+w.T
 for _ in range(45):
  p=expit(x[:,None]-x);cur=t*p*(1-p);L=np.diag(cur.sum(1)+.25)-cur
  step=np.linalg.solve(L,(w-t*p).sum(1)-.25*x)
  x+=np.clip(step,-2,2)
  if abs(step).max()<1e-6:break
 return x
def ranks(d,tag,boot=True):
 # Drop isolated calibration items. Pair exposure is balanced per item-model.
 c=d.pivot_table(index=['bench','block','id'],columns='model',values='y')
 c=c[c.count(axis=1)>=2].dropna(axis=1,how='all');ms=c.columns.to_list()
 mask=c.notna().to_numpy();v=c.fillna(0).to_numpy(); loss=mask-v;n=mask.sum(1)-1
 def fit(w):return bt((v*(w/n)[:,None]).T@loss)
 x=fit(np.ones(len(c)));boot_scores=[]
 if boot:
  rng=np.random.default_rng(408);idx=c.index.to_frame(index=False);groups=idx.groupby('bench').indices
  for b in range(B):
   w=np.zeros(len(c))
   for g in groups.values():
    blocks,inv=np.unique(idx.block.to_numpy()[g],return_inverse=True);w[g]=rng.multinomial(len(blocks),np.ones(len(blocks))/len(blocks))[inv]
   boot_scores.append(fit(w))
 scores=np.vstack([x,*boot_scores]);r=(rankdata(scores,axis=1)-1)/(len(ms)-1)
 tab=pd.DataFrame({'model':ms,'axis':tag,'score':x,'rank_pct':r[0]*100,'calibration_items':mask.sum(0),'benchmarks':[(c[m].dropna().index.get_level_values(0).unique().tolist()) for m in ms],'family':[family(m) for m in ms],'base':[base(m) for m in ms]})
 if boot:
  tab['rank_lo'],tab['rank_hi']=np.quantile(r[1:]*100,[.025,.975],axis=0)
 np.savez_compressed(U/(tag+'.npz'),models=np.array(ms),ranks=r)
 return tab

if __name__ == "__main__":
    data = pd.read_parquet(U / "calibration_items.parquet")
    general = data[~data.bench.isin(["ProofNet", "PutnamBridge"])]
    ranks(general, "general")
    ranks(data[data.bench == "ProofNet"], "specialist")
    ranks(data, "linked_floor")
    for k in range(5):
        # Original fold retained for contest prompts whose text was removed.
        ranks(general[general.original_fold != k], f"general_fold{k}")
