"""Unit-cost live conclusions, no recomputation; exact ideal DP for small DAGs."""
from pathlib import Path
from functools import lru_cache
from collections import Counter
import json, pandas as pd, networkx as nx

def metrics(parents,exact_limit=15):
    n=len(parents); child=[0]*n
    g=nx.DiGraph();g.add_nodes_from(range(n))
    for i,ps in enumerate(parents):
        for j in ps:
            assert j<i
            g.add_edge(j,i);child[j]|=1<<i
    pre=[sum(1<<j for j in set(p)) for p in parents];full=(1<<n)-1
    def live(s):return sum(bool((s>>j)&1 and child[j]&~s) for j in range(n))
    raw=[live((1<<k)-1) for k in range(1,n+1)]
    peak,area=max(raw,default=0),sum(raw)
    @lru_cache(None)
    def opt(s):
        if s==full:return 0,0
        costs=[]
        for i,p in enumerate(pre):
            if s>>i&1 or p&~s:continue
            t=s|1<<i;l=live(t);a,b=opt(t);costs.append((max(l,a),l+b))
        return min(a for a,b in costs),min(b for a,b in costs)
    op,oa=opt(0) if n<=exact_limit else (None,None)
    closure=nx.transitive_closure_dag(g)
    bip=nx.Graph();bip.add_nodes_from(range(2*n));bip.add_edges_from((i,j+n) for i,j in closure.edges())
    w=n-len(nx.bipartite.maximum_matching(bip,top_nodes=set(range(n))))//2
    return dict(nodes=n,depth=nx.dag_longest_path_length(g)+1 if n else 0,width=w,peak=peak,area=area,min_peak=op,min_area=oa)
