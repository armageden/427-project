# Paper draft (IEEEtran)

Files to upload to Overleaf:

- `paper/main.tex`
- `paper/references.bib`
- figures exported by the notebook from Drive `MyDrive/cse427_project/figures/`, uploaded into an Overleaf `figures/` folder:
  - `eda_class_distribution.png`
  - `fig_frontier_scatter.png`
  - `fig_confusion_grid.png`
  - optionally `eda_samples.png` if you add the sample-grid figure later

Before submission:

1. Table I is already filled from `outputs/results.csv`; only CLIP disk/FLOPs remain `--` because the notebook records CLIP disk/FLOPs as `None`.
2. This output set has no `outputs/expert_descriptions.json` and no CLIP-B row, so the paper keeps the documented Condition-B fallback wording.
3. Complete metadata for reading-sheet references if your instructor requires full author/venue data. One sheet row (`Evaluating Vision Transformers for Automated Crop Disease Classification`) did not include a URL and was not added to `references.bib`.
4. Compile with pdfLaTeX. Target: IEEE 2-column, <= 6 pages.

The conclusion already uses the final full-run numbers you pasted. Do not replace them with smoke-test numbers.
