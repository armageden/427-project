# Design Spec: Automated Plant Disease Detection — Lightweight vs. Heavyweight vs. Zero-Shot

- **Date:** 2026-08-26
- **Course:** CSE 427 (Machine Learning Lab), BRAC University
- **Status:** Approved scope (5 systems: scratch CNN + MobileNetV2 + EfficientNet-B0 + ResNet50 + CLIP) + hybrid multimodal upgrade. Topic confirmed **selected** (green mark) on the class list `CSE427_LAB_Section_3_M26.xlsx`; whole 3-person team builds this project together.
- **Hard deadline:** Friday, 2026-08-28 (submission form + all artifacts)
- **Team:** 3 members — Md. Tanvir Haider, M. Farhan Tanvir, Anindya Debnath Ani (roles per Section 9, assigned by team agreement)
- **Compute:** Google Colab free tier (T4 GPU) only — no local GPU available

## 1. Problem Statement & Research Questions

Compare plant-disease classifiers along three paradigms on the PlantVillage subset:

| RQ | Question |
|---|---|
| RQ1 | How much test accuracy does a ~7× larger supervised CNN buy over a lightweight one? |
| RQ2 | Can a zero-training vision-language model (CLIP zero-shot) close the gap with supervised fine-tuning? |
| RQ3 | What is the accuracy-per-cost frontier when params, FLOPs, disk size, and measured latency are priced in? |
| RQ4 | Does grounding zero-shot prompts in externally sourced expert symptom/botany text improve accuracy over short hand-crafted class prompts? |
| RQ5 | How large is the transfer-learning gain — i.e., the gap between a from-scratch CNN and ImageNet-pretrained fine-tuned models under identical budgets? |

**Thesis:** across five paradigms — from-scratch supervised, transfer-learned lightweight (×2), transfer-learned heavyweight, and training-free vision-language — lightweight supervised models dominate the accuracy/cost frontier on this benchmark, while zero-shot CLIP quantifies how far VLMs are from task-specific supervision on agricultural imagery and how much of that gap is a *text quality* problem.

## 2. Dataset

- **Source:** Kaggle `emmarex/plantdisease` (PlantVillage subset), downloaded in-notebook via `kagglehub` (anonymous public access first; Kaggle API key as fallback, supplied via Colab Secret — never hardcoded).
- **Content:** ~20,639 RGB leaf images (~256×256), 15 classes across pepper, potato, tomato.
- **Known issues (documented, not fixed):**
  - Severe imbalance: potato-healthy ≈ 152 images vs tomato yellow leaf curl ≈ 3,209.
  - Near-duplicate images with laboratory-stripped backgrounds inflate accuracy vs. field conditions → Limitations section material.

### Text Modality Source (hybrid — no dataset switch)
- Expert-written crop/disease text descriptions imported from the **Deep-Plant-Disease** companion release (ACM MM 2025; `text_description` folder hosted separately in its GitHub repo — small download, no image data pulled).
- **Build-time verification (minute one):** confirm descriptions cover our 15 pepper/potato/tomato classes. Fallback if not: condition A only (hand-crafted prompts), spec otherwise unchanged.
- Images stay 100% emmarex PlantVillage; the text is joined by class name.

### Split Protocol
- Single **stratified 70/15/15** train/val/test split, `seed=42`.
- Split indices saved once (`split_indices.json`) and reused by **all four models** — identical data, fair comparison.
- Test set is evaluated exactly once per model, at the end. No peeking-driven decisions.

## 3. Preprocessing & Augmentation

- Resize to 224×224; ImageNet mean/std normalization.
- Train-only augmentation: random horizontal flip, rotation ±15°, ColorJitter(brightness=0.2, contrast=0.2). Val/test: resize + normalize only.
- Class imbalance handling: **class-weighted cross-entropy** (weights ∝ 1/class frequency, normalized). One method, applied identically to all three CNNs. No sampling tricks.

## 4. Models

| Tier | Model | Torchvision/HF id | Params (approx) |
|---|---|---|---|
| From-scratch baseline | Custom small CNN (4× Conv-BN-ReLU-Pool + GAP + FC) | defined in-notebook | ~0.5M |
| Lightweight | MobileNetV2 | `mobilenet_v2`, IMAGENET1K_V1 | ~3.5M |
| Lightweight | EfficientNet-B0 | `efficientnet_b0`, IMAGENET1K_V1 | ~5.3M |
| Heavyweight | ResNet50 | `resnet50`, IMAGENET1K_V2 | ~25.6M |
| Zero-shot (multimodal) | CLIP ViT-B/32 | `openai/clip-vit-base-patch32` (HF transformers) | ~151M, **no training** |

The scratch CNN is an *honest* difficulty baseline: trained with the same optimizer family, augmentation, and evaluation as everything else — never sandbagged. Its gap to the pretrained models is itself a reported finding (RQ5). It receives a compute-matched budget (epochs scaled so wall-clock ≈ MobileNetV2's), documented once in the notebook.

### Supervised Training Protocol (identical protocol for all CNNs)
- Stage 1 — head warmup: freeze backbone, train new classifier head, 2 epochs, AdamW lr=1e-3.
- Stage 2 — fine-tune: unfreeze entire backbone, 5 epochs, AdamW lr=1e-4, label smoothing 0.1.
- Batch 64 (documented fallback: 32 on OOM). Total 7 epochs each — fixed, no early stopping, no tuning. Select best-val-macro-F1 checkpoint within the run.
- Checkpoints + history CSV saved to Google Drive after every epoch (survives Colab disconnects).

### CLIP Zero-Shot Protocol (two conditions)
- **Condition A — short prompts:** exactly 5 hand-crafted templates ("a photo of a {desc}.", "a close-up photo of a {desc}.", …) averaged in embedding space. Class descriptions map folder names to natural language, e.g. `Tomato__Tomato_YellowLeaf__Curl_Virus` → "a tomato leaf with yellow leaf curl virus"; `*_healthy` → "a healthy {crop} leaf".
- **Condition B — expert text:** identical 5-template wrapping applied around the imported expert symptom/botany descriptions per class (Section 2). Same averaging, same images, only the text payload changes — isolates RQ4.
- Prediction = argmax cosine similarity; batched evaluation over the same test split. No linear probe (out of scope).

## 5. Evaluation Protocol

**Quality metrics:** accuracy, macro-F1 (primary, due to imbalance), weighted F1, per-class F1/report, confusion matrices (test set).

**Efficiency metrics (the money table):**
- Params: trainable-parameter count.
- FLOPs: `thop` profiling at 224×224 (measured for CLIP too — zero-shot still pays inference cost).
- Disk size: fp32 state_dict MB.
- Throughput: img/s on the same T4, batch 64, 20 warmup batches then timed loop (fp32). Same device, same precision, same protocol for all four.

**Deliverable figure:** accuracy (or macro-F1) vs. latency scatter, bubble size ∝ params — this is the paper's central plot. Result tables report CLIP under both conditions; the scatter uses each model's best CLIP condition.

## 6. Notebook Structure (single `.ipynb` deliverable)

| § | Content |
|---|---|
| 0 | Setup: installs, version printout, seeds, Drive mount, dataset download |
| 1 | EDA: class distribution bar chart, sample image grid |
| 2 | Data pipeline: transforms, stratified split, loaders, `split_indices.json` |
| 3 | Shared utilities: train loop, eval loop, metric extraction, efficiency profilers |
| 4 | From-scratch CNN baseline |
| 5 | MobileNetV2 |
| 6 | EfficientNet-B0 |
| 7 | ResNet50 |
| 8 | CLIP zero-shot: expert-text import → condition A (short prompts) → condition B (expert descriptions) |
| 9 | Combined results: main table, scatter plot, confusion matrices |
| 10 | Conclusions |

Each model section ends with its own results summary so the notebook reads standalone.

## 7. IEEE Paper Plan (LaTeX mandatory)

- Overleaf, official IEEE conference template (`IEEEtran`), 6 pages, 2-column.
- Outline: Abstract · Introduction (RQs) · Related Work · Dataset & Methodology · Experiments & Results · Discussion & Limitations · Conclusion.
- Page budget: Intro+Related ≈ 1.5 · Methodology ≈ 1.5 · Results ≈ 2 · Discussion+Conclusion ≈ 1.
- Figures: class distribution, sample grid, **accuracy-vs-latency scatter**, one combined confusion-matrix figure. Tables: main quality+efficiency results, per-class F1 if space allows.
- Writing starts **before** final numbers exist; result cells filled as runs land.

## 8. Presentation Plan

- Recorded 10–12 min screen capture (OBS Studio), no face required, **all 3 members speak**.
- Structure: problem & RQs (2 min) → dataset/method walkthrough on the paper PDF (3 min) → notebook snippets: pipeline, one training run, CLIP prompts, results plots (5 min) → limitations & conclusions (1–2 min).
- Upload to YouTube (unlisted) or Google Drive; share link in submission form.

## 9. Individual Contributions (draft — team adjusts)

| Member | Owns |
|---|---|
| A | Data pipeline + scratch CNN baseline + MobileNetV2 + EfficientNet-B0 + EDA figures |
| B | ResNet50 + CLIP + evaluation harness, tables, scatter plot |
| C | LaTeX paper lead + presentation recording/editing |
| All | Paper proofread; contribution statement written together |

## 10. Timeline (absolute dates)

| When | Milestone |
|---|---|
| Wed 2026-08-26 evening | Notebook skeleton; data downloaded; EDA + split done; first training launched |
| Thu 2026-08-27 midday | All 5 systems trained/evaluated (scratch CNN ≈ +15–20 min GPU); tables + scatter plotted |
| Thu afternoon/evening | Paper drafted and filled in Overleaf |
| Thu night | Presentation recorded |
| Fri 2026-08-28 | Buffer: re-runs, polish, contribution form, submit. **No new work scheduled.** |

## 11. Risks & Mitigations

| Risk | Mitigation |
|---|---|
| Colab disconnect / quota exhaustion | Drive checkpoints every epoch; teammate's account as backup runtime |
| OOM on ResNet50 | Batch 32 fallback (documented, applied uniformly) |
| Weak CLIP prompts | Template ensembling; honest reporting either way — the gap itself is a finding |
| Expert text doesn't cover our 15 classes | Verified in minute one of build; fallback = condition A only, spec otherwise unchanged |
| Same-section overlap: another student presents "Continual Learning for Plant Disease Detection" on PlantVillage | Explicitly differentiate in Related Work/presentation: they adapt over time; we compare paradigms at fixed data with efficiency + VLM conditions |
| Duplicate-image leakage inflates scores | Stated openly in Limitations; dedup explicitly out of scope at this deadline |
| Training slower than planned | Drop to 5 total epochs uniformly (budget change applied to all models, noted in paper) |

## 12. Out of Scope

Hyperparameter search · CLIP linear probe · field-image (PlantDoc) robustness testing · duplicate detection/removal · mobile deployment demo app · wholesale dataset switch (LeafNet 2.0 / PlantExpertVQA / Deep-Plant-Disease images — evaluated and rejected 2026-08-26: scale vs. deadline, class counts too small, or task redesign) · VQA-style tasks.
