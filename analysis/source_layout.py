"""Source-body sharing under single-token name substitution."""
import re
from collections import Counter

ACTIONS = {
    "decompose": "have suffices let obtain rcases cases induction constructor refine",
    "rewrite": "rw nth_rw rewrite simp simpa simp_all dsimp subst",
    "apply": "apply exact exact_mod_cast",
    "automation": "aesop grind omega linarith nlinarith ring ring_nf norm_num positivity decide fun_prop",
}


def tactic_counts(source):
    starts = re.findall(r"(?m)(?:^\s*(?:[·•]\s*)?|\bby\s+|<;>\s*|;\s*)([A-Za-z_]+)\b", source)
    counts = Counter(starts)
    return {f"action_{kind}": sum(counts[word] for word in words.split()) for kind, words in ACTIONS.items()}


def representation(costs, references, target, mode):
    live = {target}
    for i in range(target,-1,-1):
        if i in live:
            live.update(references[i])
    sizes = list(costs)
    refs = [Counter(r) for r in references]
    for i in sorted(live-{target},reverse=True):
        users = [(j,refs[j][i]) for j in live if refs[j][i]]
        calls = sum(k for _,k in users)
        saving = calls*(sizes[i]-1)-sizes[i]
        if mode == "written" or (mode == "linear" and calls>1) or (mode == "greedy" and saving>0):
            continue
        for j,k in users:
            sizes[j] += k*(sizes[i]-1)
            del refs[j][i]
            for parent,hits in refs[i].items():
                refs[j][parent] += k*hits
        live.remove(i)
    return sum(sizes[i] for i in live)
