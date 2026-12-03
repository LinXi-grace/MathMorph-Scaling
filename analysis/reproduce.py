"""Refit the central analyses and check point estimates, intervals and denominators."""
from pathlib import Path
import numpy as np
import pandas as pd
from fit import regress, results
from common import U

def main():
    proofs = pd.read_parquet(U / "matched_proofs.parquet")
    keys = ["corpus","item","model","run","body"]
    ids = pd.read_csv(U / "identical_sample.csv", dtype={"run":str})
    z = proofs.merge(ids[keys], on=keys, validate="1:1")
    assert len(z)==273 and z.item.nunique()==58 and z.model.nunique()==21
    raw = ["new_tokens","helper","top_width","top_depth","nodes","width","depth","area",
           "tree","kernel_depth","dag","reachable","reused_helpers","profitable_helpers","helper_calls",
           "mathlib_direct_theorems","mathlib_theorems","top_nodes","auto_search","mathlib_direct","mathlib_closure"]
    z[raw] = np.log1p(z[raw].astype(float))
    core = raw[:11]+["compression_log","kernel_log_expansion"]
    def lean(metrics, subset, **kwargs):
        regress("ArXivLean all", z, metrics, "general", subset=subset, block="paper", **kwargs)
    lean(core,"identical")
    lean(["top_width","top_depth","compression_log"],"topology",controls=("top_nodes","new_tokens"))
    lean(["top_width"],"identical",shape="hinge")
    lean(["reachable","reused_helpers","profitable_helpers","helper_calls","mathlib_direct_theorems",
          "mathlib_theorems","mathlib_direct","mathlib_closure","auto_per_100"],"mechanisms")
    lean(["reachable"],"mechanisms",controls=("new_tokens","auto_search","mathlib_theorems"))
    q = pd.read_parquet(U / "answer_lengths.parquet")
    regress("ArXivMath answer length",q,["log_words"],"general",cross=True,shape="hinge",block="fold_key")
    lib = pd.read_csv(U / "library_edits.csv")
    lib["width"] = np.log1p(lib.width)
    regress("LeanLean October",lib,["compression_percent","width","width_per_component"],"general")
    fresh = pd.DataFrame(results)
    archive = pd.read_csv(U / "scaling_atlas.csv")
    keys = ["panel","metric","axis","subset","shape","term","controls","family_removed","family_within","cut"]
    for frame in (fresh,archive):
        for k in ("controls","family_removed"): frame[k]=frame[k].fillna("")
    compare = fresh.merge(archive, on=keys, suffixes=("", "_ref"), validate="1:m")
    assert len(compare)==len(fresh)
    for col in ["items","cells","models","effect","low","high"]:
        np.testing.assert_allclose(compare[col], compare[col+"_ref"], atol=1e-8)
    fresh.to_csv(U.parent/"figures/refitted.csv",index=False)
    print(f"{len(fresh)} estimates reproduced, including denominators and both interval endpoints.")

if __name__=="__main__":
    main()
