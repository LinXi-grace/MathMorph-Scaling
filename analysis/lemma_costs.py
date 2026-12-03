"""Expand a supplied helper in a Metamath assertion graph and score live conclusions."""
import itertools
def costs(nodes):
 last=[-1]*len(nodes)
 for i,(_,args) in enumerate(nodes):
    for j in args:last[j]=i
 diff=[0]*(len(nodes)+1)
 for i,j in enumerate(last):
    if j>i:diff[i]+=1;diff[j]-=1
 live=list(itertools.accumulate(diff));return max(live,default=0),sum(live)
def inline(nodes,name,template,inputs):
 result=[];memo=[]
 for ref,args in nodes:
    mapped=[memo[j] for j in args]
    if ref!=name:result.append((ref,mapped));memo.append(len(result)-1);continue
    if len(mapped)!=len(inputs):return
    env=dict(zip(inputs,mapped));local=[]
    for helper,parents in template:
        if helper in env:local.append(env[helper])
        else:
            result.append((helper,[local[k] for k in parents]))
            local.append(len(result)-1)
    if not local:return
    memo.append(local[-1])
 return result
