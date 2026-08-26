# F8 — Reproduction & Rigor Surface

**Date:** 2026-08-27  
**Source:** Codebase analysis of notebook + paper + design spec.

## What's already in place (rigor positives)

- **Frozen stratified split with persisted indices.** Cell 6 saves `split_indices.json` once, all 5 systems load it. (Paper section 4.2, design spec section 2.)
- **Seed reset before every model construction.** Cells 19, 22, 25, 28 all call `reset_seeds()`. The function definition is in cell 18.
- **Same preprocessing pipeline for all 4 supervised models.** Resize 224, ImageNet mean/std, identical train transforms.
- **Class-weighted loss + label smoothing 0.1** applied identically to all 4 CNNs. No sampling tricks (per design spec section 3) — this is methodologically clean.
- **Fixed hyperparameters, no peeking.** HEAD_EPOCHS=2, FT_EPOCHS=5, AdamW lr=1e-4 in fine-tune. No early stopping. Best-val-macro-F1 checkpoint selected *within the run*, but the test set is evaluated exactly once at the end (design spec section 4).
- **Two-stage training for transfer-learned models.** Head warmup (frozen backbone, lr=1e-3, 2 epochs) → full fine-tune (lr=1e-4, 5 epochs). Standard practice, but explicitly stated in the design spec.
- **Honest scratch CNN training budget.** SCRATCH_EPOCHS=14 chosen to roughly match wall-clock (MobileNetV2's budget). The scratch model is **not** sandbagged; this is methodologically correct.
- **Same metric suite across all systems.** accuracy, macro-F1, weighted F1, per-class F1, confusion matrix on the held-out test set. Throughput measured identically (T4, batch 64, 20 warmup batches, then timed loop).
- **CLIP isolated from training data.** CLIP is evaluated zero-shot on the same test split, no linear probe, no fine-tuning. This is correctly stated and matches the design.
- **CLIP prompt structure is identical between Condition A and B.** Same 5 templates, same averaging, only the text payload changes. RQ4 isolation is correctly engineered.
- **History CSV persists per-epoch metrics.** `outputs/history.csv` has 36 rows, full training curve data. Useful for reviewer reproduction.
- **SMOKE_TEST mode for fast pipeline validation.** `SMOKE_TEST = True` flips subsets to 8/class and 1 epoch/stage. Allows end-to-end check in ~5 min.
- **Drive checkpointing for Colab disconnects.** Every epoch's checkpoint persists to `MyDrive/cse427_project/`. Survives runtime loss.
- **EXPLAINABILITY:** the confusion matrices are saved for every system (5 PNG files in `figures/`), so per-class failure modes are inspectable.
- **Limitations section is honest.** Paper line 22 names: lab-stripped near-duplicates, severe imbalance motivating macro-F1, unimodal benchmark. These are real risks; acknowledging them is a rigor marker.

## What's weak or missing (rigor gaps)

- **No confidence intervals or seed-multiplicity.** The results are single-seed (seed=42). For a 0.0004 F1 difference between EfficientNet-B0 (0.9917) and ResNet50 (0.9921), it is impossible to tell whether this is signal or noise from a single run. **Standard rigor upgrade:** run 3+ seeds on at least the supervised systems and report mean ± std. Realistic in 24 hours? Probably not for the 4-CNN sweep, but at minimum the RQ3 frontier claim should be hedged ("within single-seed noise, EfficientNet-B0 and ResNet50 are statistically indistinguishable on this benchmark").
- **No significance test or bootstrap on macro-F1.** Same issue as above.
- **No class-stratified accuracy breakdown beyond F1.** Per-class F1 is reported (per_class_f1.csv) but the paper doesn't show it. Class-level failure modes (which crop/disease is hardest, which confusion pairs dominate) are unexploited data. The per-class F1 CSV is sitting on disk, ready.
- **CLIP disk/FLOPs reported as `--` / `None` in the results table.** This is a measured gap. Even a rough CLIP FLOPs estimate (or the standard cited figure for ViT-B/32 at 224×224) would close the row.
- **No overfitting analysis.** The history.csv has train_loss and val_loss per epoch, but no figure compares them. A train-vs-val loss plot per system would be a 10-minute addition that supports the "the scratch CNN is honestly trained" claim.
- **No data leakage check on near-duplicates.** The paper acknowledges near-duplicates in the dataset (line 22, design spec section 2) but does not measure how much of the supervised accuracy is inflated by them. A duplicate-detection pass (perceptual hash, e.g. `imagehash` library) is 30 minutes of work and would quantify the inflation. Out-of-scope per design spec section 12, but a *measurement* of the inflation would strengthen the limitations section.
- **Mixed precision not stated.** The throughput numbers are fp32 on T4 (paper line 62). This is fine for transparency, but reviewers will ask "why not fp16/AMP?" — the answer is reproducibility across all systems at the same precision, which is correct.
- **CLIP image preprocessing not specified.** The HF `CLIPProcessor` handles this internally, but the paper doesn't state "CLIP's native 224×224 center-crop preprocessing was used." A one-sentence statement closes this.

## Rigor verdict

The project is **above average for an undergraduate ML course project** on reproducibility and rigor, **average for a paper submission** to a workshop-tier venue, and **below the bar for a top-tier venue**. The frozen-split + same-pipeline + same-device methodology is the strongest part. The single-seed + no-CI + no-leakage-check is the weakest part, and that's what a reviewer will mention first.

## Concrete additions ranked by effort / impact

| Action | Effort | Impact |
|---|---|---|
| Add CLIP FLOPs (cite standard figure for ViT-B/32) | 5 min | Closes the `--` cell in Table I |
| Add a one-sentence statement of CLIP preprocessing in §4 | 5 min | Removes a reviewer question |
| Add per-class F1 figure or table to the paper | 30 min | Surfaces the "which classes fail" signal already in per_class_f1.csv |
| Add a train-vs-val loss plot per system | 1 hour | Stronger "no overfitting" claim |
| Add a 3-seed rerun on at least one supervised system | 2-4 hours | Statistically defensible RQ3 frontier |
| Quantify near-duplicate inflation with `imagehash` | 30 min | Numbers behind the limitations claim |
| Add significance test (bootstrap on test set predictions) | 1 hour | Same as above |

## Confidence

- High on the rigor-positive inventory (verified by reading the notebook).
- High on the rigor-gap inventory (verified by absence in the paper).
- The "single-seed is below the bar for top venues" claim is field-typical; this is a standard reviewer note, not a controversial position.

## Files referenced

- `/home/farhan/427-project/notebook/plant_disease_detection.ipynb` cells 4, 6, 8, 11, 18-28, 30-34, 36-41
- `/home/farhan/427-project/paper/main.tex` lines 22, 56, 62, 65, 80
- `/home/farhan/427-project/outputs/history.csv`
- `/home/farhan/427-project/outputs/per_class_f1.csv`
- `/home/farhan/427-project/docs/superpowers/specs/2026-08-26-plant-disease-lightweight-vs-heavyweight-design.md` sections 3, 4, 5
