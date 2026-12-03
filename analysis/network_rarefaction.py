"""Expected module coverage under equal-sized subsampling without replacement."""
from pathlib import Path
from collections import Counter
import gzip,json,sys
P=Path(__file__).resolve().parents[1]/'data'
from fit import *
from math import comb
g=pd.read_parquet(P/'footprints.parquet')
keys=['corpus','item','model','run','body']
h=g.merge(pd.read_csv(U/'identical_sample.csv',dtype=str)[keys],on=keys,validate='many_to_one')
z=[]
for version,wave in [('4.29.0','march'),('4.31.0','june'),('4.34.1','september')]:
    v=h[h.wave.eq(wave)].copy()
    needed=set().union(*map(set,v.theorems))
    mapping={}
    for line in gzip.open(P/f'v{version}.jsonl.gz','rt'):
        name,(mod,_)=json.loads(line)
        if name in needed:mapping[name]=mod
    v['module_profile']=v.theorems.map(lambda t:Counter(mapping[x] for x in t))
    for k in [2,4,8,16]:
        def expected(profile):
            n=sum(profile.values())
            if n<k:return np.nan
            return sum(1-comb(n-x,k)/comb(n,k) for x in profile.values())
        v[f'modules_{k}']=v.module_profile.map(expected)
    z.append(v)
z=pd.concat(z)
for (policy,kind),d in z.groupby(['policy','kind']):
    panel=policy+'/'+kind
    metrics=[f'modules_{k}' for k in [2,4,8,16]]
    regress(panel,d,metrics,'general',block='paper')
    regress(panel,d,metrics,'general',block='paper',controls=('log_tokens','log_units'))
    for fam in ['OpenAI','Google']:
        regress(panel,d,metrics,'general',block='paper',drop=fam)
    p75=set(pd.read_csv(U/'abilities.csv').query("axis=='general' and rank_pct>75").model)
    regress(panel,d[d.model.isin(p75)],metrics,'general',block='paper',subset='above 75')
for policy,d in z.groupby('policy'):
    a=d.pivot(index=keys+['paper','wave'],columns='kind',values='n').reset_index()
    a['helper_only_share']=(a.helpers-a.direct)/a.helpers.replace(0,np.nan)
    regress(policy,a,['helper_only_share'],'general',block='paper')
pd.DataFrame(results).to_csv(P/'rarefaction.csv',index=False)
