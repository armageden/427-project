# Paper draft (IEEEtran)

Files to upload to Overleaf:

- `paper/main.tex`
- `paper/references.bib`
- `figures/` — all 15 figures (4 are cited in the paper, the other 11 are supplementary)
- `supplementary/` — 4 CSVs/JSONs for reviewer verification

## Top-level layout

```
plant_disease_ieee_paper_overleaf.zip
├── README.md                  (this file)
├── main.tex                   (152 lines, the paper)
├── references.bib             (257 lines, 30 entries)
├── figures/
│   ├── eda_class_distribution.png     ← cited as fig:eda in §3.1
│   ├── fig_frontier_scatter.png      ← cited as fig:frontier in §4.2 (paper's central figure)
│   ├── fig_confusion_grid.png       ← cited as fig:cm in §4.2 (6-panel grid)
│   ├── fig_per_class_f1_heatmap.png ← cited as fig:perclass-heatmap in §4.4 (the new one, RQ4 visual)
│   ├── eda_samples.png              ← supplementary (one image per class, for reviewer browse)
│   ├── cm_scratch_cnn.png           ← supplementary (per-system confusion matrix)
│   ├── cm_mobilenet_v2.png          ← supplementary
│   ├── cm_efficientnet_b0.png       ← supplementary
│   ├── cm_resnet50.png              ← supplementary
│   ├── cm_clip_short_prompts.png    ← supplementary
│   ├── cm_clip_expert_text.png      ← supplementary (RQ4 row)
│   ├── curves_scratch_cnn.png       ← supplementary (per-system training curves)
│   ├── curves_mobilenet_v2.png      ← supplementary
│   ├── curves_efficientnet_b0.png   ← supplementary
│   └── curves_resnet50.png          ← supplementary
└── supplementary/
    ├── results.csv              ← source of Table I (6 rows)
    ├── per_class_f1.csv         ← source of Table II and fig:perclass-heatmap
    ├── split_indices.json       ← the frozen stratified 70/15/15 split (seed 42)
    └── history.csv              ← per-epoch training metrics for all 4 supervised systems
```

## Why the extra figures are included

The paper itself `\includegraphics`-es only 4 of the 15 figures (marked with `← cited` above). The other 11 are bundled so a reviewer or instructor can:

- Open any per-system `cm_*.png` to inspect misclassification patterns
- Open any `curves_*.png` to check that no supervised system overfit
- Open `eda_samples.png` to see one example per class
- Cross-check every number in Table I against `supplementary/results.csv`
- Cross-check every number in Table II / the heatmap against `supplementary/per_class_f1.csv`
- Reproduce the exact train/val/test split from `supplementary/split_indices.json`

This is what a reviewer-friendly submission looks like. The 3.8 MB total zip size is dominated by `eda_samples.png` (2.98 MB) — drop that one if you want a smaller zip, but the rest are cheap (~0.8 MB total).

## Current state (2026-08-28)

1. **Table I** filled from `outputs/results.csv` (6 rows: scratch_cnn, mobilenet_v2, efficientnet_b0, resnet50, clip_short_prompts, clip_expert_text). CLIP disk/FLOPs are filled in (~600 MB, 4.4 GFLOPs) using the published Radford 2021 ViT-B/32 reference figure; the caption explains that the HuggingFace `CLIPModel` wrapper is not introspectable by `thop`, so the published reference is the honest number.
2. **Table II** is a 15-class × 6-system per-class F1 table; data sourced from `supplementary/per_class_f1.csv`.
3. **fig:perclass-heatmap** (new this pass) is a 15×6 per-class F1 heatmap with the TYLCV × CLIP-B gain highlighted; the RQ4 paragraph references it alongside Table II.
4. **CLIP-B row is present** (acc 0.1592, macro-F1 0.0763, weighted F1 0.1255, throughput 205.4 img/s). Δmacro-F1 vs CLIP-A = -0.0031 (small negative, but accuracy and weighted-F1 rose). RQ4 paragraph in §4.4 reports the per-class heterogeneity (TYLCV +0.313, Potato Late blight -0.244, etc.).
5. **§2 Related Work** is restructured: Mohanty 2016 anchors the foundational PlantVillage benchmark; Richter & Kim 2025 (4,140 models) and Ugwah & Abolghasemi 2025 (V²PlantNet) set the bar; Hasani 2026 PLOS One is the closest direct prior art with explicit deltas (a/b/c); Moummad 2026 cited for the energy-efficient plant monitoring line. Benabbas 2025 (arXiv:2511.18989) cited for the CNN+ViT+CLIP zero-shot arm parallel.
6. **§2 cluster cleanup**: `r_ani_3..5` (object detection, federated, multispectral) are dropped from the in-text cluster and from `references.bib`. `r_ani_1` (pruning-based few-shot) and `r_ani_2` (explainable few-shot) are kept as conceptually adjacent references.
7. Bibliography: 30 entries total. All 30 cite keys used in `main.tex` resolve in `references.bib`. Brace balance verified (126/126 in main.tex, 219/219 in references.bib).

## Before submission

1. Compile with pdfLaTeX. Target: IEEE 2-column, ≤ 6 pages.
2. After upload, the Overleaf project should have: `main.tex`, `references.bib`, a `figures/` folder with the 15 PNGs, and a `supplementary/` folder with the 4 CSVs/JSONs. The .tex file uses `\graphicspath{{figures/}{../figures/}}` so it can find the cited figures regardless of the working directory Overleaf uses.

The conclusion already uses the final full-run numbers from `outputs/results.csv`. Do not replace them with smoke-test numbers.
