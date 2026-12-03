# MathMorph: The Shape of Mathematical Proofs Across AI Capability Scales

How does mathematical capability change which facts a prover exposes, which tools it brings to bear, and which parts of an argument it leaves reusable? MathMorph studies that question by comparing successful mathematical proofs of the same theorem across scored configurations.

[Paper PDF](paper/MathMorph-Scaling.pdf) · [Supplement PDF](paper/Supplement.pdf) · [Source provenance](provenance/SOURCES.md)

In 273 checked ArXivLean proofs of 58 research targets, higher-ranked AI systems expose fewer auxiliary declarations. They retain fewer helpers that earn back their source cost and fewer that do not. The share of effective helpers changes little across the full comparison. In the upper range its direction depends on model family. Once declaration count and proof length are held fixed, top-level width changes little. Kernel depth, library geometry and exact theorem overlap have wider uncertainty. The same-theorem Hare case illustrates why the layers matter. The shorter proof uses a polynomial identity in place of coefficient recurrences and has a larger kernel DAG.

![Ability slopes for absolute helper counts, shares, and source and kernel compression](figures/compression.png)

The paper situates these results alongside historical proofs, numerical research explanations and directed library editing. It also tests the value of reuse. Two logically equivalent lemmas trade places under tree and DAG costs, and adding earlier lemmas changes success in a bounded solver under rolling evaluation. These results describe distinct tasks and resource costs.

## Reproduce from the frozen measurements

Use Python 3.12 and the pinned dependencies. From the repository root:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python analysis/reproduce.py
python analysis/organization.py
python analysis/compression.py
python analysis/compression_figure.py
python analysis/network_fit.py
python analysis/figures.py
python analysis/atlas_figures.py
python analysis/check_synthesis.py
```

To build both PDFs, run `python paper/build.py` with Chromium installed. Set `CHROME` to the executable path if automatic detection fails. The manuscript and supplement are editable HTML with an A4 print stylesheet.

| Evidence | Input or output |
|---|---|
| Ability coordinates and ranks | [Calibration items](data/calibration_items.parquet), [scores and ranks](data/abilities.csv), saved NPZ draws and [rank validation](data/rank_validation.csv) |
| Identical verified sample | [Proof keys](data/identical_sample.csv), [proof observations](data/matched_proofs.parquet), [comparison ledger](data/scaling_atlas.csv) |
| New sharing and action analysis | [Declaration graphs and action counters](data/source_layouts.parquet), [proof-level sizes](data/compression_proofs.parquet), [scaling estimates](data/compression_scaling.csv) |
| Mathlib references and network | [Proof references](data/library_footprints.json.gz), [network audit](data/network_audit.csv), [slope table](data/network_scaling.csv), [theorem overlaps](data/pair_scaling.csv), [equal-count check](data/rarefaction.csv) |
| Task and release sensitivity | [ArXivMath composition audit](data/organization_diagnostics.csv), [historical–research interactions](data/historical_frontier_interactions.csv), [LeanLean edits](data/library_edits.csv) |
| Abstraction and downstream use | [Controlled costs](data/family_transfer.csv), [realized reuse](data/reused_lemmas.csv), [rolling transfer](data/solver_rolling.csv), [fixed split](data/solver_fixed.csv) |

`analysis/Export.lean` exports theorem names, modules and proof-body constants from the matched Mathlib environments. To rebuild network measurements, run it with `lake env lean` inside each pinned checkout, gzip stdout into `data/v4.29.0.jsonl.gz`, `data/v4.31.0.jsonl.gz` and `data/v4.34.1.jsonl.gz`, then run `python analysis/measure.py` and `python analysis/network_rarefaction.py`. [Exact versions and provenance](provenance/SOURCES.md).

This repository accompanies the second MathMorph paper. The earlier [MathMorph release](https://github.com/LinXi-grace/MathMorph/tree/59ecedf6e257acd4aa24b34266a9b945806815a8) provides the broader project record. The second paper adds a source-layout decomposition and integrates the theorem network analysis. See provenance for source attribution and applicable terms.
