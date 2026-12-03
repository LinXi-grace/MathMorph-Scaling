"""Verify the comparisons that connect proof structure to functional outcomes."""
import numpy as np
import pandas as pd
from common import U

def main():
    families = pd.read_csv(U/"reused_lemmas.csv")
    signs = pd.crosstab(np.sign(families.net_nodes),np.sign(families.net_area))
    np.testing.assert_array_equal(signs.values,[[5,20,0],[8,3,150],[9,5,8087]])
    human = pd.read_csv(U/"human_alternatives.csv")
    assert len(human)==381
    for metric,expected in zip(("nodes","depth","peak","area"),(4,2,1,8)):
        assert (human["a_"+metric]-human["b_"+metric]).abs().median()==expected
    for split,denominator,counts in [("fixed",450,(1,1)),("rolling",1187,(130,267))]:
        solver = pd.read_csv(U/f"solver_{split}.csv")
        assert len(solver)==denominator and tuple(solver[["base","plus"]].count())==counts
        if split=="rolling":
            assert tuple(solver[["base","plus"]].dropna().sum())==(664,616)
    costs = pd.read_csv(U/"family_transfer.csv")
    summed = costs.groupby("mode")[["tree","dag"]].sum()
    for use,build,available,expected in [("used","build","available",(304379,4138)),
            ("machine_used","machine_build","machine_available",(404608,2966))]:
        assert (summed.loc["base"]==summed.loc[available]).all()
        assert tuple(summed.loc["base"]-summed.loc[use]-summed.loc[build])==expected
    model_points = pd.read_csv(U.parent/"figures/model_points.csv")
    cell_counts=model_points.groupby("panel").cells.sum()
    assert cell_counts["ArXivMath answer length"]==6066 and cell_counts["ArXivLean all"]==270
    expected={"mathlib_direct":-.029,"mathlib_direct_theorems":-.049,
              "mathlib_closure":-.035,"mathlib_theorems":-.047}
    ledger=pd.read_csv(U/"scaling_atlas.csv")
    estimates=ledger.query("panel=='ArXivLean all' and subset=='mechanisms' and term=='linear' and controls.isna()").set_index("metric")
    for metric,value in expected.items():
        assert round(estimates.at[metric,"effect"],3)==value
    print("Historical, functional, library-footprint and model-support checks passed.")

if __name__=="__main__":
    main()
