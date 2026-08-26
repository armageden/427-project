# Automated Plant Disease Detection: From Scratch to Zero-Shot

CSE 427 (Machine Learning Lab), BRAC University — Group 9
Team: Md. Tanvir Haider · M. Farhan Tanvir · Anindya Debnath Ani

Five paradigms on one frozen split of PlantVillage (~20,639 images, 15 classes):
scratch CNN · MobileNetV2 · EfficientNet-B0 · ResNet50 · CLIP ViT-B/32 zero-shot
(short prompts vs. expert-written disease descriptions).

## Run it

1. Open `notebook/plant_disease_detection.ipynb` in Google Colab (GPU: T4).
2. First pass: set `SMOKE_TEST = True` → *Runtime → Run all* (~5 min end-to-end check).
3. Real runs: set `SMOKE_TEST = False` → *Run all*; checkpoints persist to Drive
   (`MyDrive/cse427_project/`) and survive disconnects.
4. Friday acceptance test: fresh runtime → Restart & run all, error-free.

## Repo map

| Path | What |
|---|---|
| `notebook/plant_disease_detection.ipynb` | The single deliverable notebook |
| `paper/main.tex` + `paper/references.bib` | IEEEtran paper draft and references |
| `docs/superpowers/specs/2026-08-26-...-design.md` | Approved design spec |
| `process/general-plans/` | Implementation plan archive |
| `NOVELTY_AUDIT.md` | Top-level pointer to the 2026-08-27 novelty audit (read this first on any device) |
| `research/novelty-audit/` | Full audit: REPORT.md, knowledge_graph.md, brief.md, log.tsv, 8 finding files |

## Deliverables checklist

- [ ] `.ipynb` runs top-to-bottom on fresh runtime (acceptance test)
- [ ] IEEE 6-page LaTeX paper compiles ≤ 6 pages
- [ ] 10–12 min recorded presentation link works logged-out
- [ ] Individual contribution statements drafted
