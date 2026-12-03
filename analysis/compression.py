"""Analyze source sharing, explicit actions and certificate sharing on matched proofs."""
from fit import *
from source_layout import ACTIONS, representation

keys = ["corpus","item","model","run","body"]
source = pd.read_parquet(U/"source_layouts.parquet")
strict = pd.read_csv(U/"identical_sample.csv", dtype=str)[keys]
d = pd.read_parquet(U/"matched_proofs.parquet").merge(strict,on=keys,validate="one_to_one")
d = d.merge(source,on=keys,validate="one_to_one")
records=[]
for r in d.itertuples():
    costs = list(map(int,r.costs))
    links = [{x["parent"]:int(x["count"]) for x in col} for col in r.links]
    live = {r.target}
    for i in range(r.target,-1,-1):
        if i in live:
            live.update(links[i])
    calls = {i:sum(links[j].get(i,0) for j in live) for i in live-{r.target}}
    once = sum(k==1 for k in calls.values())
    profitable = sum(k*(costs[i]-1)>costs[i] for i,k in calls.items())
    n = len(calls)
    n0 = sum(costs)
    n1,n2,n3,n4 = [representation(costs,links,r.target,mode) for mode in ("written","linear","inline","greedy")]
    assert n==r.reachable and n1==r.reachable_body_tokens
    assert n3==int(r.unshared_body_tokens)
    assert n4<=n1<=n0 and n2<=n1
    bit = lambda a,b:np.log2(max(a,1)/max(b,1))
    records.append(dict(**{k:getattr(r,k) for k in keys}, live=n, once=once,
        profitable=profitable, nonpositive=n-profitable, outside=len(costs)-1-n,
        profitable_share=profitable/n if n else np.nan, once_share=once/n if n else np.nan,
        written_bits=bit(n3,n0), live_bits=bit(n3,n1), unreachable_overhead=bit(n0,n1),
        single_use_overhead=bit(n1,n2), recoverable_bits=bit(n1,n4),
        attainable_bits=bit(n3,n4), N0=str(n0), N1=str(n1), N2=str(n2), N3=str(n3), N4=str(n4)))
v = d.merge(pd.DataFrame(records),on=keys,validate="one_to_one")
actions=[f"action_{x}" for x in ACTIONS]
total=v[actions].sum(axis=1).replace(0,np.nan)
for x in actions:
    v[f"{x}_share"]=v[x]/total
counts=['live','once','profitable','nonpositive','outside',*actions]
for x in counts:
    v[f'log_{x}']=np.log1p(v[x])
v["log_tokens"]=np.log1p(v.new_tokens)
v["log_kernel_dag"]=np.log1p(v.dag)
v["kernel_sharing_bits"]=v.kernel_log_sharing/np.log(2)
v["kernel_inline_bits"]=v.kernel_log_expansion/np.log(2)
v["local_repeat_share"]=v.multi_use/v.nodes.replace(0,np.nan)
v["local_unadopted_share"]=1-v.adopted/v.nodes.replace(0,np.nan)
v["profitable_minus_nonpositive"]=v.log_profitable-v.log_nonpositive
overview=['profitable_share','once_share','profitable_minus_nonpositive','written_bits','live_bits',
          'unreachable_overhead','single_use_overhead','recoverable_bits','attainable_bits',
          'kernel_sharing_bits','kernel_inline_bits','local_repeat_share','local_unadopted_share']
m=[*[f'log_{x}' for x in counts],*overview,*[f'{x}_share' for x in actions]]
for cohort,g in [('matched research proofs',v),('September',v[v.wave.eq('september')])]:
    regress('Compression and actions',g,m,'general',subset=cohort,block='paper')
    regress('Compression and actions',g,m,'general',subset=cohort,controls=('log_tokens',),block='paper')
    for x in ('OpenAI','Google','Anthropic'):
        regress('Compression and actions',g,m,'general',subset=cohort,drop=x,block='paper')
    regress('Compression and actions',g,m,'general',subset=cohort,family_fe=True,block='paper')
axis=pd.read_csv(U/'abilities.csv').query("axis=='general'")
high=set(axis[axis.rank_pct>75].model)
hi=v[v.model.isin(high)]
regress('Compression and actions',hi,m,'general',subset='above 75',block='paper')
regress('Compression and actions',hi,m,'general',subset='above 75',controls=('log_tokens',),block='paper')
for x in ('OpenAI','Google','Anthropic'):
    regress('Compression and actions',hi,m,'general',subset='above 75',drop=x,block='paper')
regress('Compression and actions',hi,m,'general',subset='above 75',family_fe=True,block='paper')
regress('Compression and actions',v[v.live.gt(0)],['log_once','log_profitable','log_nonpositive',
    'profitable_minus_nonpositive','profitable_share','once_share'],'general',subset='helper-bearing paired outcomes',block='paper')
v.drop(columns=['links','costs']).to_parquet(U/'compression_proofs.parquet',index=False)
pd.DataFrame(results).to_csv(U/'compression_scaling.csv',index=False)
