"""Version-matched theorem dependencies, module quotient and proof footprints."""
from collections import Counter,defaultdict
from pathlib import Path
import gzip,json,sys
import networkx as nx
import numpy as np
import pandas as pd
from scipy.sparse.csgraph import shortest_path
from scipy.spatial.distance import jensenshannon

P=Path(__file__).resolve().parents[1]/'data'
from common import ident,family

keys=['corpus','item','model','run','body']
d=pd.read_parquet(P/'matched_proofs.parquet')
refs=pd.DataFrame(json.load(gzip.open(P/'library_footprints.json.gz','rt'))).dropna(subset=['refs'])
refs.model=refs.model.map(ident)
refs['item']=refs.corpus.str.split('--').str[-1]+'|'+refs.item
d=d.merge(refs[keys+['refs']],on=keys,validate='one_to_one')
out=[]; routes=[]; audit=[]
rng=np.random.default_rng(6313)
for v,wave in [('4.29.0','march'),('4.31.0','june'),('4.34.1','september')]:
    raw={}
    with gzip.open(P/f'v{v}.jsonl.gz','rt') as f:
        for line in f:
            if line.startswith('['):
                theorem,(module,deps)=json.loads(line)
                raw[theorem]=(module,deps)
            elif line.strip():
                raise ValueError(line[:250])
    print(v,len(raw),flush=True)
    all_thms=set(raw)
    for policy in ['all','screened']:
        def eligible(module):
            return policy=='all' or not module.startswith(('Mathlib.Logic','Mathlib.Init','Mathlib.Tactic',
                'Mathlib.Data.Nat','Mathlib.Data.Int','Mathlib.Data.Bool','Mathlib.Data.Option',
                'Mathlib.Data.Set','Mathlib.Data.Finset','Mathlib.Data.List'))
        lib={t:m for t,(m,_) in raw.items() if eligible(m)}
        libset=set(lib)
        mods=sorted(set(lib.values()))
        mid={m:i for i,m in enumerate(mods)}
        fields={t:lib[t].split('.')[1] for t in lib}
        deg=Counter()
        edges=Counter()
        neighbors=defaultdict(set)
        # Only proof-body references linking two Mathlib theorem constants.
        for t,m in lib.items():
            for u in raw[t][1]:
                if u not in lib or u==t:continue
                deg[u]+=1
                neighbors[t].add(u)
                neighbors[u].add(t)
                if lib[u]!=m:edges[tuple(sorted((mid[m],mid[lib[u]])))]+=1
        print(wave,policy,len(lib),len(edges),flush=True)
        g=nx.Graph();g.add_nodes_from(range(len(mods)))
        g.add_weighted_edges_from((a,b,np.log1p(n)) for (a,b),n in edges.items())
        community={m:i for i,group in enumerate(nx.community.louvain_communities(g,seed=39)) for m in group}
        dist=shortest_path(nx.to_scipy_sparse_array(g,nodelist=range(len(mods)),dtype=float).tocsc(),method='D',directed=False,unweighted=True).astype('float32')
        dq=np.quantile([deg[t] for t in lib],.99)
        pools=defaultdict(list)
        for t,m in lib.items():pools[(fields[t],int(np.log2(1+deg[t])))].append(mid[m])
        pools={k:np.array(v,dtype=int) for k,v in pools.items()}
        z=d[d.wave.eq(wave)]
        matched=sum(len(set(r[1][1][0])&all_thms) for r in z.refs)
        audit.append(dict(wave=wave,policy=policy,proofs=len(z),thms=len(lib),edges=sum(deg.values()),
                          modules=len(mods),communities=len(set(community.values())),mapped=matched,
                          references=sum(len(set(r[1][1][0])) for r in z.refs)))
        clean_neighbors={t:{u for u in ns if deg[u]<dq} for t,ns in neighbors.items()}
        for kind in ['direct','helpers']:
            states=[]
            for r in z.itertuples():
                direct,(_, (boundary,_))=r.refs
                ts=sorted(set(boundary)&libset&(set(direct) if kind=='direct' else set(boundary)))
                n=len(ts)
                row={k:getattr(r,k) for k in keys+['paper','wave','new_tokens','top_nodes','auto_per_100','dag']}
                row.update(policy=policy,kind=kind,theorems=ts,n=n,log_n=np.log1p(n),log_tokens=np.log1p(r.new_tokens),
                           log_units=np.log1p(r.top_nodes),family=family(r.model))
                if n:
                    m=np.array([mid[lib[t]] for t in ts])
                    fields_here=Counter(fields[t] for t in ts)
                    row.update(fields=len(fields_here), modules=len(set(m)),
                               mean_log_degree=np.mean([np.log1p(deg[t]) for t in ts]),
                               hub_share=np.mean([deg[t]>=dq for t in ts]))
                    freqs=np.array(list(fields_here.values()))/n
                    row['entropy']=-sum(freqs*np.log(freqs))
                    states.append((r,ts,fields_here))
                if n>=2:
                    a,b=np.triu_indices(n,1)
                    dm=dist[m[a],m[b]]
                    row.update(cross_field=1-sum(c*(c-1) for c in fields_here.values())/(n*(n-1)),
                               cross_community=np.mean([community[m[i]]!=community[m[j]] for i,j in zip(a,b)]),
                               module_distance=np.minimum(dm,8).mean(),disconnected=np.isinf(dm).mean(),
                               module_far=np.mean(dm>=3), theorem_near=np.mean([
                                   (ts[j] in neighbors.get(ts[i],set())) or not neighbors.get(ts[i],set()).isdisjoint(neighbors.get(ts[j],set()))
                                   for i,j in zip(a,b)]),
                               theorem_near_no_hub=np.mean([(ts[j] in neighbors.get(ts[i],set())) or
                                   not clean_neighbors.get(ts[i],set()).isdisjoint(clean_neighbors.get(ts[j],set()))
                                   for i,j in zip(a,b)]))
                    samples=np.column_stack([rng.choice(pools[(fields[t],int(np.log2(1+deg[t])))],size=64) for t in ts])
                    row['distance_excess']=row['module_distance']-np.minimum(dist[samples[:,a],samples[:,b]],8).mean()
                out.append(row)
            # Compare only distinct model configurations. Average stochastic repeats in the fit.
            groups=defaultdict(list)
            for r,ts,fc in states:groups[r.item].append((r,ts,fc))
            for item,lst in groups.items():
                for j,(r,ts,fc) in enumerate(lst):
                    for q,us,gc in lst[j+1:]:

                        left,right=sorted([r,q],key=lambda row:row.model)
                        a,b=left.model,right.model; both=len(set(ts)&set(us))
                        fields_union=sorted(fc.keys()|gc.keys())
                        routes.append(dict(item=item,paper=r.paper,wave=wave,a=a,b=b,kind=kind,policy=policy,
                            a_body=left.body,b_body=right.body,a_run=left.run,b_run=right.run,jaccard=both/(len(ts)+len(us)-both),overlap=both/min(len(ts),len(us)),
                            js=jensenshannon([fc[k] for k in fields_union],[gc[k] for k in fields_union]),
                            size=np.log1p(len(ts))+np.log1p(len(us)),imbalance=abs(np.log1p(len(ts))-np.log1p(len(us)))))

pd.DataFrame(out).to_parquet(P/'footprints.parquet',index=False)
pd.DataFrame(routes).to_parquet(P/'routes.parquet',index=False)
pd.DataFrame(audit).to_csv(P/'network_audit.csv',index=False)
