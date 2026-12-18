# Automated Plant Disease Detection: From Scratch to Zero-Shot

**Accuracy–cost frontiers and vision-language evaluation on PlantVillage**

CSE 427 (Machine Learning Lab) — Group 9, BRAC University
Team: Md. Tanvir Haider · M. Farhan Tanvir · Anindya Debnath Ani

A controlled comparison of five plant-disease classification paradigms under one frozen
stratified split of a 15-class PlantVillage subset (~20,639 images): a from-scratch CNN,
ImageNet transfer learning (MobileNetV2, EfficientNet-B0), a heavier ResNet50, and zero-shot
CLIP ViT-B/32 with short prompts vs. expert-written symptom/botany descriptions.
Evaluated on the held-out test split with both quality (accuracy, macro-F1) and cost
(parameters, FLOPs, disk, measured T4 throughput).

## Headline results

| System | Params (M) | Disk (MB) | GFLOPs | img/s | Acc. | macro-F1 |
|---|---:|---:|---:|---:|---:|---:|
| Scratch CNN | 0.39 | 1.6 | 1.5 | 1480.1 | 0.9570 | 0.9458 |
| MobileNetV2 | 2.24 | 9.2 | 0.7 | 1179.1 | 0.9935 | 0.9905 |
| EfficientNet-B0 | 4.03 | 16.4 | 0.8 | 918.2 | 0.9955 | 0.9917 |
| ResNet50 | 23.54 | 94.5 | 8.3 | 350.9 | 0.9942 | 0.9921 |
| CLIP ViT-B/32 — short prompts | 151.28 | ~600 | 4.4 | 194.8 | 0.1302 | 0.0794 |
| CLIP ViT-B/32 — expert text | 151.28 | ~600 | 4.4 | 205.4 | 0.1592 | 0.0763 |

**What the numbers say**

- **Transfer learning is the dominant gain:** macro-F1 0.9458 (scratch CNN) → 0.9905 (MobileNetV2).
- **Scale buys almost nothing on this benchmark:** ResNet50 tops supervised macro-F1 (0.9921) but only by +0.0016 over MobileNetV2 at 10× the parameters and ~3.4× lower throughput.
- **The accuracy–cost frontier favors lightweight transfer-learned models:** EfficientNet-B0 is within 0.0004 macro-F1 of ResNet50 at 918 img/s vs 351 img/s.
- **Zero-shot CLIP is far behind** (0.0794 macro-F1 vs 0.9921). Replacing short prompts with expert symptom/botany text does **not** close the gap — net macro-F1 0.0763 (−0.0031), with heterogeneous per-class effects (helps TYLCV 0.265→0.578, hurts Potato Late blight 0.253→0.009).

## Honest limitations

- Laboratory-stripped near-duplicate images inflate absolute accuracy vs. field conditions.
- Severe class imbalance is why macro-F1 is the primary metric.
- The benchmark is unimodal — multimodality enters only through the pretrained VLM and external text.
- Single-seed run; the top supervised differences (0.0004) are within the single-seed noise floor.

## Repo map

| Path | What |
|---|---|
| `notebook/plant_disease_detection.ipynb` | The full experiment notebook (Colab, T4) |
| `paper/main.tex`, `paper/references.bib` | IEEEtran paper draft and references |
| `figures/` | Confusion matrices, curves, EDA, frontier scatter |
| `docs/.../design.md` | Design spec |
| `NOVELTY_AUDIT.md` + `research/novelty-audit/` | Prior-art audit (what is / isn't novel) |
| `427_group9_presentation.pptx`, `427_defense_guide.pdf` | Presentation and defense guide |

## Run it

1. Open `notebook/plant_disease_detection.ipynb` in Google Colab (GPU: T4).
2. Smoke test: set `SMOKE_TEST = True` → *Runtime → Run all* (~5 min end-to-end check).
3. Full runs: `SMOKE_TEST = False` → *Run all*; checkpoints persist to Drive and survive disconnects.
