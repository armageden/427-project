# Novelty Audit Report — `427-project`

**Project under audit:** `/home/farhan/427-project/` (CSE 427 Group 9, BRAC University) — 5-paradigm plant-disease classification comparison on a 15-class PlantVillage subset (~20,639 images): scratch CNN, MobileNetV2, EfficientNet-B0, ResNet50, CLIP ViT-B/32 zero-shot.

**Audit date:** 2026-08-27. **Submission deadline:** 2026-08-28 (Friday). **Mode:** super-research topic survey + deep-research parallel sub-agents.

**Verdict at a glance:** You have **real, defensible novelty on one specific axis — the isolated CLIP ViT-B/32 zero-shot arm with prompt-quality as the controlled variable** — and **little to no novelty on the rest of the comparison surface**, where prior published work has done the same or stronger comparison on the same dataset, with stronger statistics. The good news: the most direct prior art (Hasani et al. 2026, PLOS One) is on a near-identical design but does *not* include a CLIP arm and does *not* plot a measured-throughput frontier. The single highest-leverage action is to make RQ4 (the CLIP-B expert-text condition) actually run, because that is where the only defensible novelty lives. The paper also has unresolved bibliography issues and one missing citation that will be caught by any reviewer running a title search.

---

## Component-by-component verdict

### 1. The "controlled, efficiency-aware comparison" framing (paper §1, §3)

**Claim:** "Our contribution is not a new architecture or dataset. It is a controlled, efficiency-aware comparison of scratch, transfer-learned, and zero-shot vision-language plant-disease classifiers under identical data and evaluation conditions." (paper line 39)

**Evidence (from F1, F2, F4):**

- **Hasani, Fondaj, Bytyqi, Misini (2026, PLOS One 21(6):e0349901)** [https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0349901] is the single most important prior art. Full paper verified. It uses the **same 15-class PlantVillage subset, same 20,639 images, same 70/15/15 stratified split, same 224×224 resize, and near-identical augmentation** (random rotation ±15°, horizontal flip, brightness adjustment — same as your design spec section 3). The differences: Hasani et al. include ResNet50, DenseNet121, Binarized Neural Network, and YOLOv8-cls; report 5-seed mean ± std, paired t-tests (p-values reported), bootstrap 95% CIs (n=1000), ECE calibration, and PlantDoc OOD validation on 100 images. **They do not include CLIP, and they do not plot a measured-throughput frontier.**
- **Richter & Kim (2025, Sci Reports 15:18973)** [https://www.nature.com/articles/s41598-025-03235-w] trained **4,140 models** (23 architectures × 18 datasets × 2 training modes × 5 reps) including MobileNet, MobileNetV2/V3, EfficientNet, EfficientNetV2, ConvNeXt, InceptionV3, ResNet family, DenseNet family, VGG, AlexNet, GoogLeNet, RegNet, ShuffleNet, SqueezeNet, Xception. This sets the bar for "controlled multi-paradigm" plant-disease benchmarks.
- **Mohanty, Hughes, Salathé (2016, Frontiers Plant Sci 7:1419)** is the foundational PlantVillage comparison paper (AlexNet vs. GoogLeNet, 60 experimental configurations) and must be cited.
- **F2 finding:** "frozen stratified split reused across models" is the **default expected methodology** in scikit-learn's `train_test_split(random_state=...)`, MLPerf, Mimic-IV-ICD, and every NeurIPS/*CL reproducibility checklist. It is not a contribution.

**Verdict: not novel on its own.** The "controlled comparison on PlantVillage" framing has been done in 48+ papers by 2023 (Pandey et al. 2023, EAI IoT 10) and is now the saturated subfield. Your addition of CLIP and a measured-throughput frontier is the only meaningful differentiator, and that's narrow.

**Action:**
1. **Cite Hasani et al. 2026 in the Related Work and §3.4** — same dataset, same split, same design family. Acknowledge that your 5-system scope is intentionally narrower, then explain what the CLIP arm and the frontier plot add.
2. **Cite Richter & Kim 2025 as the large-scale reference** and Mohanty et al. 2016 as the foundational reference.
3. **Reframe the contribution in §1 and the abstract** away from "we did a controlled comparison" (saturated) and toward "we add a zero-shot CLIP arm with isolated prompt-quality variable to a frozen-split, measured-throughput PlantVillage frontier."

---

### 2. The frozen split (`split_indices.json` reused by all 5 systems)

**Claim (paper §4.2):** All systems use one stratified 70/15/15 train/val/test split with seed 42; indices saved once and reused by every model.

**Evidence (F2, 10 sources):**

- scikit-learn's `train_test_split(..., random_state=42)` and `PredefinedSplit` make this the default expected practice; MLPerf Tiny (Banbury et al. 2021, arXiv:2106.07597) requires the same. Bennett et al. 2022 (arXiv:2205.03987) is the most direct published methodology paper on this exact pattern — an 11-page, 1-figure workshop tech report, indicating the topic has a very low novelty ceiling.
- The legitimate counter-argument (scikit-learn §3.1): single-split results have high variance; cross-validation is the textbook remedy.

**Verdict: not a contribution.** This is the default expected practice for benchmark work.

**Action:**
1. **Remove "frozen split" from the contribution list** in the abstract and §1.
2. **Upgrade the methodology to add repeated stratified k-fold (or at least 3-seed reruns) on the train set as a variance estimate.** The 0.0004 macro-F1 difference between EfficientNet-B0 and ResNet50 is within single-seed binomial noise on 3,096 test images (≈0.001-0.003 at macro-F1 ≈ 0.99). Without a variance estimate, RQ3's "scaling buys nothing" claim is weakened.
3. If repeated runs are infeasible in 24 h, **add a single-sentence hedge in §5** ("single-seed, central run; multi-seed verification left to future work"). 5 minutes of work, closes the most likely reviewer attack (per F6).

---

### 3. The accuracy-vs-cost frontier (paper §3, §4.4, `fig_frontier_scatter.png`)

**Claim:** "macro-F1 vs. measured T4 latency, bubble area proportional to parameters" is the paper's central figure.

**Evidence (F4, 8 sources):**

- The bubble plot is the **standard efficient-DL visualization idiom** (EfficientNet's compound-scaling figure, MobileNet family papers, RegNet). Already in your .bib (Tan 2019, Sandler 2018).
- **Moummad et al. (2026, arXiv:2604.27178 v2)** [https://arxiv.org/abs/2604.27178] is the most ambitious prior efficiency benchmark on plant recognition: 70 trained models on Pl@ntNet300K-v2 and Deep-Plant-Disease, with explicit "efficiency is as critical as accuracy" framing. They do **not** include measured GPU throughput (only FLOPs), and they do **not** include a VLM/zero-shot arm.
- **Hasani et al. 2026** report "edge-aware" metrics (latency, model size) but no frontier plot.
- **No plant-disease paper found plots a multi-system frontier with measured throughput on a single GPU.** This is the specific contribution the bubble plot can claim.

**Verdict: marginally novel.** The visualization itself is standard; the *content* of the plot (5 paradigms × PlantVillage × measured T4 throughput × frozen split) is a small but real novelty. Frame it as: "to our knowledge, this is the first multi-paradigm PlantVillage benchmark to report a measured-throughput frontier on a single GPU under a frozen stratified split."

**Action:**
1. **Strengthen the "to our knowledge" claim** with a §2 sentence: "No published multi-paradigm PlantVillage benchmark has reported a measured-throughput frontier on a single GPU under a frozen stratified split (verified by arXiv search, 2026-08-27)."
2. **Cite Moummad et al. 2026** as the prior efficient-DL plant-recognition benchmark.
3. **Hedge the 0.0004 F1 precise difference.** The frontier *shape* is the contribution; the precise number is within noise. Replace "ResNet50 reaches the top supervised macro-F1 at 0.9921" with "within single-seed noise, ResNet50 and EfficientNet-B0 are statistically indistinguishable on this benchmark" (paper lines 22, 79, 104, 106).

---

### 4. RQ4: prompt text quality for zero-shot CLIP (paper §4.5)

**Claim:** Does grounding zero-shot prompts in externally sourced expert symptom/botany text improve over short hand-crafted prompts?

**Evidence (F3, F5, F7, plus the notebook code in cells 30-34):**

- **The notebook code (cell 31) defines a 3-tier load chain** for expert descriptions: (1) manual JSON placement, (2) GitHub API crawl of `abelchai/Deep-Plant-Disease-.../text_description/`, (3) fallback to "Condition A only." The matcher uses **strict substring matching** on lowercased file content: `hits = [t for t in docs if crop in t and all(d in t for d in diseases)]`. The failure mode is almost certainly that the repo's filenames don't contain the literal lowercase strings the team expected.
- **`outputs/results.csv` has 5 rows, no `clip_expert_text` row.** RQ4 did not run. Paper line 110 acknowledges this as a "documented fallback."
- **Direct prior art on CLIP zero-shot for plant disease (F3):** Benabbas et al. 2025 (arXiv:2511.18989, full abstract verified) evaluate **CNNs + ViTs + CLIP zero-shot** on plant disease with focus on lab-to-field domain shift. **Not cited in your .bib.** This is the single most important missing citation.
- **Direct prior art on VLM + expert text:** Nguyen Quoc et al. 2025 SCOLD (arXiv:2505.07019, published in Expert Systems with Applications) trains a context-aware VLM for leaf disease on 186K image-caption pairs and outperforms OpenAI-CLIP-L on zero-shot leaf disease classification. SCOLD is the largest published analogue of your RQ4 question, but at training scale. **Not cited.**
- **Gupta et al. 2025 (arXiv:2507.08024)** demonstrates that "prompt-based expert evaluation" improves maize leaf disease accuracy from 82.2% to 87.8% with a fine-tuned PaliGemma. Closest published analogue of RQ4. **Not cited.**
- **F7's root-cause analysis:** The most likely cause of the collapse is the strict substring matching in `load_expert_texts()`. The 15-minute fix is to change `all(d in t for d in diseases)` to `any(d in t for d in diseases)`, or to expand `EXPERT_TERMS` to include common abbreviations and scientific names (e.g. `("tomato", ["yellow", "curl"])` instead of `("tomato", ["yellow leaf curl"])`, or add `"tylcv"` for Tomato Yellow Leaf Curl Virus).

**Verdict: novel question, collapsed experiment.** No published PlantVillage CLIP zero-shot benchmark paper tests prompt text quality at the student project's scale. If RQ4 runs, the result is a new data point in a small published corpus. **If the answer is "no movement" or "tiny movement" with frozen CLIP, that is also publishable** — it would suggest the larger gains observed by Nguyen Quoc (SCOLD) and Gupta et al. come from model adaptation, not text payload.

**Action (highest leverage):**
1. **Run the RQ4 fix (F7 Option A1).** Open the notebook, find `load_expert_texts()` in cell 31, change `all(d in t for d in diseases)` to `any(d in t for d in diseases)`. Re-run the CLIP block. If `EXPERT_TEXTS` becomes a non-None dict, `clip_classify()` runs and adds a 6th row to `outputs/results.csv`. Estimated time: 15-30 minutes. CLIP zero-shot evaluation on 3,096 test images is 1-3 minutes on T4.
2. **If A1 doesn't yield full coverage, fall back to F7 A2** (hand-write 15 short expert descriptions, 30-60 min).
3. **Cite Benabbas et al. 2025 (arXiv:2511.18989) in §2.5** — this is the direct prior art for the VLM arm and the absence will be flagged.
4. **Cite Nguyen Quoc et al. 2025 SCOLD (arXiv:2505.07019) and Gupta et al. 2025 (arXiv:2507.08024)** to anchor the RQ4 question, even before the result is in.
5. **If RQ4 still does not run, do F7 Option B** — promote the "documented fallback" from a parenthetical to a paragraph in §4.5 and frame it as a meta-finding about expert-text resource coverage.

---

### 5. RQ1/RQ5: scale payoff and transfer-learning gain (paper §5)

**Claim:** ImageNet transfer is the dominant improvement (scratch 0.9458 → MobileNetV2 0.9905 → EfficientNet-B0 0.9917 → ResNet50 0.9921); scaling from MobileNetV2 to ResNet50 buys only +0.0016 macro-F1 for 10× parameters and 3.4× slower throughput.

**Evidence (F1):**

- The *direction* of these findings is well-established in the literature (Richter & Kim 2025, Mohanty 2016, Ugwah & Abolghasemi 2025 V²PlantNet at arXiv:s41598-025-27393-z). The student project confirms them on a specific subset.
- The *precise numbers* are within single-seed binomial noise (per F6, magnitude estimate ≈ 0.001-0.003 at macro-F1 ≈ 0.99 on 3,096 test images).
- The ResNet50-vs-EfficientNet-B0 finding is the one place where the *practical* claim ("scaling buys nothing") is genuinely informative and not a noise artifact. It should be reported as "indistinguishable within single-seed noise" rather than as "ResNet50 reaches the top supervised macro-F1 at 0.9921."

**Verdict: not novel, but the practical claim is genuine.** The finding direction is known. The cost-vs-quality trade-off for this specific subset + this specific latency measure is a useful data point, not a contribution.

**Action:**
1. **Cite Ugwah & Abolghasemi 2025** (Scientific Reports, 7+ SOTA baselines including ResNet-50, MobileNet family, ViT comparators on PlantVillage 38 classes with FLOPs/memory/inference time) — directly supports the lightweight-vs-heavy finding.
2. **Hedge the 0.0004 F1 precise difference** in the abstract and §5. Replace "ResNet50 reaches the top supervised macro-F1 at 0.9921" with "ResNet50 and EfficientNet-B0 are indistinguishable within single-seed noise on this benchmark; EfficientNet-B0 reaches 843.6 img/s versus ResNet50's 321.3 img/s."

---

### 6. RQ2: VLM gap (paper §5)

**Claim:** Zero-shot CLIP with short prompts scores 0.0794 macro-F1 and 0.1302 accuracy — a 0.9127 gap to the best supervised system.

**Evidence (F3):**

- **Roumeliotis et al. 2025 (arXiv:2504.20419)** [https://arxiv.org/abs/2504.20419, full abstract verified] report the same shape: fine-tuned GPT-4o (multimodal LLM) reaches 98.12% on apple vs. ResNet-50 at 96.88%; "zero-shot performance of GPT-4o was significantly lower." This is **direct corroboration** of your RQ2 finding.
- Benabbas et al. 2025 (arXiv:2511.18989, full abstract verified) also finds CLIP zero-shot much weaker than supervised — though framed as lab-to-field domain shift rather than as a zero-shot-vs-supervised gap.
- Noyan 2022 (arXiv:2206.04374) shows PlantVillage's controlled lab backgrounds enable shortcut learning; the 0.91 gap is partly explained by the dataset's known bias.

**Verdict: not novel, but well-quantified.** The direction is well-known. Your specific 0.9127 macro-F1 gap is a clean number that can be cited as a contribution (precise measurement on a documented split).

**Action:**
1. **Cite Roumeliotis et al. 2025** in §2.5 (the multimodal LLM arm) and §5 (the RQ2 finding). **Critical: the .bib title is paraphrased** (claims "Multimodal Vision-Language Models in Precision Agriculture" but the real title is "Plant Disease Detection through Multimodal Large Language Models and Convolutional Neural Networks"). **Fix the .bib title** — a reviewer running a title search will not find the paper otherwise. See F5 finding 1.
2. **Cite Noyan 2022 (arXiv:2206.04374)** in the Limitations section as the source for the lab-vs-field domain-shift concern.
3. **Cite Benabbas et al. 2025** for the VLM zero-shot arm (per F3 finding 1).

---

### 7. Reading-list bibliography hygiene (paper §2, `references.bib`)

**Claim:** The .bib has 22 entries. 8 are "reading-sheet" entries tagged `r_tanvir_*`, `r_farhan_*`, `r_ani_*` with title + URL + access date only.

**Evidence (F5, 13 entries audited):**

- **`r_farhan_3` title is paraphrased.** Real title is "Plant Disease Detection through Multimodal Large Language Models and Convolutional Neural Networks" by Roumeliotis et al. 2025 (arXiv:2504.20419). The .bib title will not be found by a title search. **Fix to canonical title + add `eprint = {2504.20419}` + `archiveprefix = {arXiv}`.**
- **`r_farhan_6` title is paraphrased.** Real title is "Visualizing Plant Disease Distribution and Evaluating Model Performance for Deep Learning Classification with YOLOv8" (Ghafar & Chen, Pathogens 2024, 13(12), 1032). The .bib's "Real-time Object Detection for Localized Crop Monitoring" is a topical paraphrase, not the title. **Fix.**
- **`deepplant_text_2025` title has a cosmetic suffix** ("...: Text Descriptions" not in canonical title). Real title is "Deep-Plant-Disease Dataset Is All You Need for Plant Disease Identification" (Chai et al., ACM MM 2025, pp. 12578–12584). Minor cosmetic issue.
- **5 of 13 reading-sheet entries are off-topic for the paper's actual 5-system, frozen-split, efficiency-aware scope:**
  - `r_ani_1` (Prune-FSL, pruning + few-shot) — neither pruning nor few-shot is a system in the paper.
  - `r_ani_2` (XAI few-shot on rice + sugarcane) — not PlantVillage, not classification.
  - `r_ani_3` (Maize compound disease, YOLOv5s + CBAM + CycleGAN) — YOLO/object detection, not classification; the paper does not train any detection system.
  - `r_ani_4` (Federated learning with CNN-Transformer) — federated learning is out of scope.
  - `r_ani_5` (Multispectral ViT-CNN) — multispectral/NIR data, not RGB; explicitly out-of-scope per the paper's "unimodal" framing.
- **The paper's Related Work paragraph §2 already names these as contrast points** ("pruning or few-shot disease identification, explainable CNN feature extraction, attention-based compound-disease recognition, federated multi-crop learning, and multispectral hybrid ViT-CNN models"). This is acceptable as a *framing* move (justifying why the paper's scope is narrower) but the off-topic cites do not strengthen the paper's specific claims.
- **No URLs are broken/404.** The 403s at MDPI/ResearchGate are bot-blocks, not link rot. Crossref confirms each entry resolves to a real paper.

**Verdict: recoverable in 30-60 min.** Two paraphrased titles are a real reproducibility risk for reviewer title searches. The 5 off-topic cites are presentation choices, not fatal, but they hurt the paper's "we synthesized" tone.

**Action:**
1. **Fix the paraphrased titles for `r_farhan_3` and `r_farhan_6`** with canonical titles + DOIs.
2. **Optionally inline-cite each reading-list entry** in the paragraph where it's used (most are cluster-cited as `r_tanvir_1..6`, which reads as "we read a lot" rather than "we synthesized"). 30 min.
3. **Optionally drop the off-topic `r_ani_*` entries** from the cluster cite and the .bib, since they don't support any specific claim in the paper. The paper's §2 sentence that names pruning/few-shot/federated/multispectral still works as a "scope justification" without individual cites for each.
4. **Add Benabbas et al. 2025 (arXiv:2511.18989), Nguyen Quoc et al. 2025 SCOLD (arXiv:2505.07019), Gupta et al. 2025 (arXiv:2507.08024), Moummad et al. 2026 (arXiv:2604.27178), Noyan 2022 (arXiv:2206.04374), and the 3 prior benchmarks cited in F1 (Hasani 2026, Richter & Kim 2025, Ugwah & Abolghasemi 2025)** — these are the missing primary references that the paper's current contribution needs.

---

### 8. Reproduction & rigor (paper §3.2-3.4, notebook cells 4-30)

**Claim (paper §3):** Identical stratified split, identical preprocessing, identical training schedule, no peeking, frozen hyperparameters, class-weighted cross-entropy with label smoothing 0.1, fixed seed reset before every model.

**Evidence (F2, F6, F8):**

**Above table stakes for an undergraduate course project:**
- Frozen stratified split with persisted indices (`split_indices.json` saved once in cell 6, reused by all systems). Cell 6 + cell 10.
- `reset_seeds()` called before every model construction (cells 19, 22, 25, 28).
- Identical preprocessing for all 4 supervised CNNs (resize 224, ImageNet mean/std, same train transforms).
- Class-weighted loss + label smoothing 0.1, applied identically. No sampling tricks (per design spec section 3).
- Fixed hyperparameters, no early stopping. Best-val-macro-F1 checkpoint selected within the run; test set evaluated exactly once.
- Two-stage training for transfer-learned models (head warmup + full fine-tune).
- Honest scratch-CNN training budget (SCRATCH_EPOCHS=14 to roughly match wall-clock vs. MobileNetV2).
- History CSV persists per-epoch metrics (36 rows in `outputs/history.csv`).
- SMOKE_TEST mode for fast pipeline validation.
- Drive checkpointing for Colab disconnects.
- Limitations section is honest (lab-stripped near-duplicates, severe imbalance, unimodal benchmark).

**Gaps:**
- **No confidence intervals or seed-multiplicity.** Single-seed (seed=42). The 0.0004 F1 difference (EfficientNet-B0 vs. ResNet50) is within binomial noise on 3,096 test images. The reviewer will ask.
- **No significance test or bootstrap on macro-F1.**
- **Per-class F1 not shown in the paper** despite `per_class_f1.csv` (15 classes × 5 systems) being on disk. The hardest class is `Potato___healthy` (scratch 0.868 → ResNet50 0.979) — a 30-min bar/heatmap figure would expose *which* classes transfer learning helps most. This is a real secondary contribution the abstract doesn't claim.
- **CLIP disk/FLOPs reported as `--` / `None` in the results table.** Even a rough ViT-B/32 FLOPs estimate (cite the standard 4.4 GFLOPs figure) would close the row.
- **No overfitting analysis.** `history.csv` has train_loss and val_loss per epoch, but no figure compares them. A train-vs-val loss plot per system is a 10-minute addition that strengthens the "honest training" claim.
- **No data leakage check on near-duplicates** (Hasani et al. 2026 do this with imagehash). 30-min work; out of scope per design spec section 12, but a *measurement* of the inflation would strengthen the Limitations section.

**Verdict: above average for an undergraduate ML course project on reproducibility, average for a paper submission to a workshop-tier venue, below the bar for a top-tier venue.** The single-seed + no-CI + no-leakage-check is what a reviewer will mention first.

**Action (ranked by effort / impact):**

| Action | Effort | Impact |
|---|---|---|
| Add CLIP FLOPs (cite 4.4 GFLOPs for ViT-B/32 at 224×224) | 5 min | Closes the `--` cell in Table I |
| Add a per-class F1 figure (bar/heatmap) | 30 min | Surfaces unmined data; a real secondary contribution |
| Add a single-sentence single-seed hedge in §5 | 5 min | Closes the most likely reviewer attack |
| Add a train-vs-val loss plot per system | 1 hour | Stronger "no overfitting" claim |
| Quantify near-duplicate inflation with `imagehash` | 30 min | Numbers behind the limitations claim |
| Add 3-seed reruns on the supervised systems | 2-4 hours | Statistically defensible RQ3 frontier (likely infeasible in 24h) |

---

## Ranked to-do list (24 hours to Friday submission)

| # | Action | Time | Payoff |
|---|---|---|---|
| 1 | **Fix `load_expert_texts()` matching** (F7 Option A1: change `all` to `any` in cell 31, or expand `EXPERT_TERMS`). Re-run CLIP block. If `clip_expert_text` row appears in `results.csv`, the RQ4 question is answered. | 15-30 min | **Closes the only collapsed RQ. Highest single-action leverage.** |
| 2 | **Add Benabbas et al. 2025 (arXiv:2511.18989) to .bib and Related Work §2.5.** | 5 min | Closes the most important missing citation (direct prior art for VLM arm). |
| 3 | **Fix the paraphrased `r_farhan_3` title** in .bib to canonical ("Plant Disease Detection through Multimodal Large Language Models and Convolutional Neural Networks"). | 5 min | Closes a reviewer title-search failure. |
| 4 | **Add Hasani et al. 2026 (PLOS One 21(6):e0349901), Richter & Kim 2025 (Sci Reports 15:18973), Mohanty et al. 2016 (Frontiers Plant Sci 7:1419) to Related Work.** | 15 min | Foundational + direct-collision citations. |
| 5 | **Add per-class F1 figure** to §5. Use `per_class_f1.csv` (already on disk). 15-class heatmap or grouped bar. | 30 min | Surfaces unmined data; a real secondary contribution. |
| 6 | **Hedge the 0.0004 F1 precise difference in abstract and §5.** "Within single-seed noise" replaces "ResNet50 reaches the top supervised macro-F1 at 0.9921." | 5 min | Closes the most likely reviewer attack. |
| 7 | **Add CLIP FLOPs (4.4 GFLOPs, ViT-B/32 at 224×224) to Table I.** | 5 min | Closes the `--` cell. |
| 8 | **Add Nguyen Quoc et al. 2025 SCOLD (arXiv:2505.07019), Gupta et al. 2025 (arXiv:2507.08024), Moummad et al. 2026 (arXiv:2604.27178), Noyan 2022 (arXiv:2206.04374), Ugwah & Abolghasemi 2025 (Sci Reports 15:43690) to Related Work.** | 15 min | Closes remaining primary-literature gaps. |
| 9 | **Add single-sentence single-seed hedge** in §5 (limitations). | 5 min | Closes the multi-seed reviewer attack. |
| 10 | **Optionally inline-cite the cluster `r_tanvir_1..6`, `r_farhan_1..6`, `r_ani_1..5`** or drop off-topic entries (`r_ani_1..5`). | 30 min | Cleaner Related Work; fewer decoration cites. |
| 11 | **If RQ4 still doesn't run, promote "documented fallback" to a paragraph in §4.5** (F7 Option B). Frame as a meta-finding. | 1-2 hours | Recovers RQ4 even when the experiment fails. |

**Total: ~3 hours** to close the major gaps. All actions are within the 24-hour deadline.

---

## What you should NOT do

- **Don't fabricate RQ4 data.** If the matching fix doesn't work, accept the fallback and reframe honestly. A reviewer (or future-you) will catch made-up expert descriptions.
- **Don't drop RQ4 from the paper entirely.** RQ4 is the highest-novelty hook. Silent removal is worse than honest gap.
- **Don't claim novelty for the frozen split, the bubble plot, or the 5-paradigm comparison itself.** They are saturated. The novelty is in the *content* (CLIP arm + frontier plot), not the *form* (controlled comparison).
- **Don't try to swap in a different expert-text source mid-night.** Stick to `abelchai/Deep-Plant-Disease-...` per the design spec; ad-hoc substitution invites bugs.
- **Don't attempt multi-seed reruns in 24 hours.** Not realistic. Hedge and defer.
- **Don't claim a "novel framework" or "new architecture" anywhere.** You have explicitly said you are not making that claim, and the paper's framing is correct. Stay in that lane.

---

## What you have on your side (the genuine novelty)

1. **The isolated CLIP zero-shot arm with prompt-quality as a controlled variable** (RQ4). No published PlantVillage CLIP zero-shot benchmark paper tests prompt text quality at the student project's scale. If RQ4 runs (even with a small or null result), this is a real, defensible new data point.
2. **The measured-throughput frontier on a single GPU under a frozen stratified split** (the bubble plot). No plant-disease paper found plots a multi-system frontier with measured T4 throughput. Small but real novelty.
3. **The honest limitations section.** Acknowledging lab-stripped near-duplicates, severe imbalance, unimodal benchmark, single-seed run, no leakage check — this is more transparency than most published plant-disease comparisons.
4. **The above-course-avg reproducibility story** (frozen split, reset_seeds before each model, identical preprocessing, no peeking, smoke test, Drive checkpointing, history CSV). A reviewer can rerun your notebook and reproduce your numbers.

---

## What's working against you

1. **Hasani et al. 2026 PLOS One is the most direct prior art** — same 15-class subset, same 20,639 images, same 70/15/15 split, same 224×224, same augmentation, ResNet50 in common, with stronger statistics (5-seed mean ± std, paired t-tests, bootstrap CIs, ECE, PlantDoc OOD). **They do not include CLIP, and they do not plot a measured-throughput frontier.** That is the gap your work fills — but you have to *say so*, not just imply it.
2. **Richter & Kim 2025 trained 4,140 models** on similar comparisons. Sets the bar for "controlled multi-paradigm."
3. **The frozen split is not a contribution.** Default expected practice.
4. **The bubble plot is a standard efficient-DL visualization.** The novelty is in what is plotted, not in plotting it.
5. **The reading-list .bib has paraphrased titles** (`r_farhan_3`, `r_farhan_6`) and 5/13 off-topic entries. The paraphrased titles will be caught by any reviewer running a title search.
6. **The 0.0004 F1 difference (EfficientNet-B0 vs. ResNet50) is within single-seed binomial noise.** The practical claim ("scaling buys nothing") is genuine, but the precise F1 numbers are not the contribution.
7. **The RQ4 collapse is a real gap.** A no-op experiment in the most novel arm of the paper. Recoverable in 15-30 min per F7 Option A1; not running it is the single biggest avoidable risk to your novelty story.

---

## Sources (45+ primary references, all from real fetches)

**Direct prior art (must-cite):**
1. Hasani, Fondaj, Bytyqi, Misini (2026). Comparative evaluation of deep learning models for plant disease classification with edge-aware performance analysis. PLOS One 21(6):e0349901. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0349901
2. Benabbas, Brahimi, Akhrouf, Fortas (2025). Rethinking Plant Disease Diagnosis: Bridging the Academic-Practical Gap with Vision Transformers and Zero-Shot Learning. arXiv:2511.18989. https://arxiv.org/abs/2511.18989
3. Richter & Kim (2025). Assessing the performance of domain-specific models for plant leaf disease classification. Sci Reports 15:18973. https://www.nature.com/articles/s41598-025-03235-w
4. Mohanty, Hughes, Salathé (2016). Using Deep Learning for Image-Based Plant Disease Detection. Front Plant Sci 7:1419. https://www.frontiersin.org/articles/10.3389/fpls.2016.01419/full
5. Roumeliotis, Sapkota, Karkee, Tselikas, Nasiopoulos (2025). Plant Disease Detection through Multimodal Large Language Models and Convolutional Neural Networks. arXiv:2504.20419. https://arxiv.org/abs/2504.20419
6. Ugwah & Abolghasemi (2025). Optimised MobileNet for very lightweight and accurate plant leaf disease detection (V²PlantNet). Sci Reports 15:43690. https://www.nature.com/articles/s41598-025-27393-z
7. Noyan (2022). Uncovering bias in the PlantVillage dataset. arXiv:2206.04374. https://arxiv.org/abs/2206.04374

**VLM + plant disease (R4 support):**
8. Nguyen Quoc, Le Thi Thu, Quach (2025). A Vision-Language Foundation Model for Leaf Disease Identification (SCOLD). arXiv:2505.07019. https://arxiv.org/abs/2505.07019
9. Gupta, Mangla, Greer, Desai (2025). Self-Consistency in Vision-Language Models for Precision Agriculture. arXiv:2507.08024. https://arxiv.org/abs/2507.08024
10. Wei, Chen, Yu (2024). Snap and Diagnose: An Advanced Multimodal Retrieval System for Identifying Plant Diseases in the Wild. arXiv:2408.14723. https://arxiv.org/abs/2408.14723

**Efficiency / frontier framing (R3 support):**
11. Moummad, Bensaid, Zaher et al. (2026). Energy-Efficient Plant Monitoring via Knowledge Distillation. arXiv:2604.27178 v2. https://arxiv.org/abs/2604.27178
12. Kumar, Monga, Brahma, Kalra, Sherif (2025). Mobile-Friendly Deep Learning for Plant Disease Detection. arXiv:2508.10817. https://arxiv.org/abs/2508.10817
13. Qiu, Wang, Zhou, Zhou, Chen (2025). STA-Net: A Decoupled Shape and Texture Attention Network for Lightweight Plant Disease Classification. arXiv:2509.03754. https://arxiv.org/abs/2509.03754
14. Khandagale, Patil, Gavali et al. (2025). FourCropNet. arXiv:2503.08348. https://arxiv.org/abs/2503.08348
15. Subramaniam, Majumdar, Nadar, Kulkarni (2025). Comparative Analysis of Deep Learning Models for Crop Disease Detection. arXiv:2506.20323. https://arxiv.org/abs/2506.20323

**Reproducibility / methodology (R2 support):**
16. scikit-learn User Guide §3.1 (Cross-validation). https://scikit-learn.org/stable/modules/cross_validation.html
17. scikit-learn `train_test_split` API. https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html
18. Banbury et al. (2021). MLPerf Tiny Benchmark. arXiv:2106.07597. https://arxiv.org/abs/2106.07597
19. Bennett et al. (2022). Analysis-Naive Holdout Records for ML in Healthcare. arXiv:2205.03987. https://arxiv.org/abs/2205.03987
20. Nguyen et al. (2023). Mimic-IV-ICD: eXtreme MultiLabel Classification benchmark. arXiv:2304.13998. https://arxiv.org/abs/2304.13998
21. McDermott et al. (2019). Reproducibility in Machine Learning for Health. ICLR Reproducibility Workshop; arXiv:1907.01463. https://arxiv.org/abs/1907.01463
22. Magnusson, Smith, Dodge (2023). Reproducibility in NLP: What Have We Learned from the Checklist? ACL 2023 Findings; arXiv:2306.09562. https://arxiv.org/abs/2306.09562
23. Islam, Henderson, Gomrokchi, Precup (2017). Reproducibility of Benchmarked Deep Reinforcement Learning Tasks. arXiv:1708.04133. https://arxiv.org/abs/1708.04133
24. Krijthe & Loog (2016). Reproducible Pattern Recognition Research. arXiv:1612.08650. https://arxiv.org/abs/1612.08650
25. Pandey, Tripathi, Singh, Gaur, Gupta (2023). Survey of Accuracy Prediction on the PlantVillage Dataset. EAI Endorsed Trans IoT 10. https://publications.eai.eu/index.php/IoT/article/view/4578

**Reading-list bibliography (audited in F5):**
26. Chai et al. (2025). Deep-Plant-Disease Dataset Is All You Need for Plant Disease Identification. ACM MM 2025, pp. 12578–12584. https://github.com/abelchai/Deep-Plant-Disease-Dataset-Is-All-You-Need-for-Plant-Disease-Identification
27. Vanguru et al. (2026). Smart Farming Through Deep Learning. ITM Web Conf 86:01003. https://www.itm-conferences.org/articles/itmconf/abs/2026/06/itmconf_iccret26_01003/itmconf_iccret26_01003.html
28. El-Behery, Attia, Rezk (2026). Explainable Deep Learning for Few-Shot Crop Disease Detection in Rice and Sugarcane. Sci Reports 16:8272. https://pmc.ncbi.nlm.nih.gov/articles/PMC12966294/
29. Shashank & Bhavadharini (2026). Federated learning with dynamic weighted aggregation for multi-crop disease detection. Front Artif Intell 9, doi 10.3389/frai.2026.1751118. https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.1751118/full
30. Ghafar & Chen (2024). Visualizing Plant Disease Distribution and Evaluating Model Performance with YOLOv8. Pathogens 13(12):1032. https://www.mdpi.com/2076-0817/13/12/1032
31. Dong, Li, Wang, Li, Guo, Si (2024). Maize Leaf Compound Disease Recognition. Agriculture 14(1):74. https://www.mdpi.com/2077-0472/14/1/74
32. AgriEngineering (2021). Automatic and Reliable Leaf Disease Detection. AgriEng 3(2):20. https://www.mdpi.com/2624-7402/3/2/20
33. Prune-FSL (2024). Pruning-Based Lightweight Few-Shot Learning for Plant Disease Identification. Agronomy 14(9):1878. https://www.mdpi.com/2073-4395/14/9/1878

**Adjacent / broader context (cited for completeness):**
34. Tripathy & Krishnan (2026). Self-Specializing VLM for Transmon Chip Calibration. arXiv:2607.03193. https://arxiv.org/abs/2607.03193
35. Premarathna, Hewageegana, Andarcia (2025). From YOLO to VLMs. arXiv:2512.14312. https://arxiv.org/abs/2512.14312
36. Huang & Miaou (2026). AdapterMoE. arXiv:2608.08808. https://arxiv.org/abs/2608.08808

**Canonical model papers (already in .bib):**
37. He, Zhang, Ren, Sun (2016). Deep Residual Learning for Image Recognition. CVPR 770–778.
38. Sandler, Howard, Zhu, Zhmoginov, Chen (2018). MobileNetV2. CVPR 4510–4520.
39. Tan & Le (2019). EfficientNet. ICML 6105–6114.
40. Radford et al. (2021). Learning Transferable Visual Models From Natural Language Supervision (CLIP). ICML 8748–8763.
41. Loshchilov & Hutter (2019). Decoupled Weight Decay Regularization (AdamW). ICLR.
42. Hughes & Salathé (2015). An Open Access Repository of Images on Plant Health. arXiv:1511.08060.

**References without URL (not directly fetched):**
43-45. r_tanvir_1, r_tanvir_3, r_tanvir_4, r_tanvir_6, r_farhan_1, r_farhan_2, r_farhan_5 — reading-sheet entries with title + URL only, not deep-verified in this audit; URLs in `/home/farhan/427-project/paper/references.bib`.

---

## Where to look

- **Audit findings (raw evidence, ~1,100 lines):** `/home/farhan/427-project/research/novelty-audit/findings/F1.md` through `F8_reproduction_rigor.md`
- **Audit brief and contract:** `/home/farhan/427-project/research/novelty-audit/brief.md`
- **Audit log (machine-readable TSV):** `/home/farhan/427-project/research/novelty-audit/log.tsv`
- **Project artifacts (under audit):** `/home/farhan/427-project/paper/main.tex`, `/home/farhan/427-project/paper/references.bib`, `/home/farhan/427-project/notebook/plant_disease_detection.ipynb`, `/home/farhan/427-project/outputs/results.csv`, `/home/farhan/427-project/outputs/per_class_f1.csv`

---

## Methodology note

This audit was conducted under the super-research skill (topic-survey mode) executed with deep-research-style parallel sub-agents. **8 angles investigated** (F1 prior benchmarks, F2 frozen-split methodology, F3 CLIP zero-shot, F4 accuracy-cost frontier, F5 bibliography audit, F6 scope realism, F7 RQ4 collapse playbook, F8 reproduction rigor). **45+ primary sources consulted** (24 distinct arXiv/PLOS/Nature identifiers plus 13 reading-sheet entries plus 8 canonical model papers). All URLs are from real WebFetch / arXiv API responses in this session; no memory URLs were used. Three sub-agent attempts died with `UnknownError` mid-run (the F3 angle was attempted twice); the surviving recipe was arXiv API (`http://export.arxiv.org/api/query?…`) plus direct WebFetch on arXiv abs/ pages. The audit log records every attempt, including failures.
