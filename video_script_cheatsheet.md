# Video Script — Cheatsheet (Quick Reference)

---

## SEGMENT 1 — Problem & RQs (0:00–2:00)

### Title + Team (0:00–0:15)
**Show:** Paper page 1
- "Automated Plant Disease Detection: From Scratch to Zero-Shot"
- Group 9 — Tanvir Haider, Farhan Tanvir, Anindya Debnath Ani
- CSE 427 Machine Learning Lab, BRAC University

### Motivation (0:15–0:45)
**Show:** `eda_class_distribution.png`
- Plant disease classification usually reported as single accuracy number
- But deployment also cares about speed, disk size, parameter count
- Our question: **how do accuracy and cost trade off across different model paradigms?**
- "Which model is best at what cost?"

### 5 Research Questions (0:45–2:00)
**Show:** Paper §1, scroll through RQs
- RQ1 — How much does a 7× larger CNN buy over a lightweight one?
- RQ2 — Can zero-shot CLIP close the gap with supervised fine-tuning?
- RQ3 — What does the accuracy-per-cost frontier look like?
- RQ4 — Does expert-written symptom text improve zero-shot CLIP?
- RQ5 — How big is the transfer-learning gain over from-scratch?

---

## SEGMENT 2 — Dataset & Method (2:00–5:00)

### The Dataset (2:00–3:00)
**Show:** `eda_class_distribution.png` + notebook data loading cell
- PlantVillage subset from Kaggle: 20,639 RGB images, 15 classes
- Pepper, potato, tomato diseases
- Severe class imbalance → **macro-F1** is primary metric
- Known limitation: lab backgrounds inflate accuracy

### The Frozen Split (3:00–4:00)
**Show:** `split_indices.json` loading code
- Stratified 70/15/15 train/val/test, seed 42
- Split saved once, reused by every model
- This makes comparison valid: every model sees exactly the same images

### The 5 Paradigms (4:00–5:00)
**Show:** Notebook model architecture cells
- **Scratch CNN:** 4 conv blocks + GAP + linear head (~390K params). Honest baseline.
- **MobileNetV2, EfficientNet-B0, ResNet50:** ImageNet-pretrained. Same schedule: head warmup → full unfreeze. AdamW + class-weighted CE.
- **CLIP ViT-B/32:** Zero-shot, two prompt conditions. No training at all.

---

## SEGMENT 3 — Results (5:00–10:00)

### The Money Table (5:00–6:30)
**Show:** Paper Table I (`outputs/results.csv`)
- Scratch CNN: 94.58% macro-F1 — honestly trained, not sandbagged
- MobileNetV2: 99.05% (+4.47pp). 2.24M params, 1,179 img/s.
- EfficientNet-B0: 99.17%. 918 img/s. 4M params. 16 MB.
- ResNet50: 99.21% — top supervised. But 23.5M params, 94.5 MB, 351 img/s.
- CLIP zero-shot: 7.94% macro-F1. 91-point gap to supervised.

### The Frontier Plot (6:30–8:00)
**Show:** `fig_frontier_scatter.png` — full screen (90 seconds)
- Y-axis: macro-F1. X-axis: latency (lower = faster). Bubble size = params.
- Top right: ResNet50 — highest macro-F1 but slowest supervised.
- Top-left frontier: MobileNetV2 & EfficientNet-B0 — nearly tied on accuracy, 2-3× faster.
- Takeaway: 2M-param MobileNetV2 gives you almost all the accuracy. 10× more params buys <0.2pp.

### Confusion Matrices (8:00–9:00)
**Show:** `fig_confusion_grid.png`
- Top row: pretrained models near-diagonal
- Scratch CNN: more off-diagonal errors between similar diseases
- Bottom row: CLIP essentially guessing for most classes

### Per-Class F1 Heatmap (9:00–10:00)
**Show:** `fig_per_class_f1_heatmap.png`
- TYLCV row: short prompts 0.265 → expert text 0.578 (+0.313). Expert text genuinely helped here.
- Potato Late Blight: 0.253 → 0.009. Expert text used "Phytophthora infestans" — CLIP didn't recognize it.
- Takeaway: prompt effect is heterogeneous. Helps some, hurts others. RQ4 answered.

---

## SEGMENT 4 — Limitations & Conclusions (10:00–11:30)

### Limitations (10:00–10:45)
**Show:** Paper §5
- Single-seed run. 0.0004 gap is within noise floor for 3,096 test images.
- Lab backgrounds inflate accuracy.
- Unimodal image benchmark. Only CLIP brings multimodality.

### Conclusions (10:45–11:30)
**Show:** Paper §6
1. ImageNet transfer = dominant gain. +4.47pp scratch → MobileNetV2.
2. Practical frontier favors lightweight. EfficientNet-B0 2.6× faster, 1/6th disk, 0.0004 behind ResNet50.
3. Zero-shot CLIP + expert text doesn't close gap. Need image-encoder adaptation, not just better prompts.

---

## SEGMENT 5 — Closing (11:30–12:00)

- Notebook runs end-to-end on Colab T4
- Paper compiles IEEEtran
- Every number traceable to `outputs/results.csv`
- Thank you.

---

## Key Numbers (Memorize These)

| Metric | Scratch | MobileNetV2 | EffNet-B0 | ResNet50 | CLIP-A |
|---|---|---|---|---|---|
| macro-F1 | 0.9458 | 0.9905 | 0.9917 | 0.9921 | 0.0794 |
| img/s | 1480 | 1179 | 918 | 351 | 195 |

- Transfer gain: +4.47pp (scratch → MobileNetV2)
- Scale payoff: +0.0016 (MobileNetV2 → ResNet50)
- VLM gap: 0.9127 (ResNet50 → CLIP)
- Prompt Δ: -0.0031 macro-F1 (CLIP-A → CLIP-B)

---

## Figure Order on Screen

1. `eda_class_distribution.png` (dataset + class imbalance)
2. `fig_frontier_scatter.png` (the star — 90 seconds)
3. `fig_confusion_grid.png` (6-panel)
4. `fig_per_class_f1_heatmap.png` (TYLCV highlight)