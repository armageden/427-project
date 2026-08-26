# Novelty audit — quick read

**Date:** 2026-08-27 · **Audit target:** this repo (CSE 427 Group 9 plant-disease comparison) · **Submission:** 2026-08-28

## TL;DR

You have **real, defensible novelty on one axis** — the isolated CLIP ViT-B/32 zero-shot arm with prompt-quality as the controlled variable (RQ4) — and **little to no novelty on the rest** (5-paradigm comparison, frozen split, accuracy-cost frontier). The most direct prior art is **Hasani et al. 2026 PLOS One**, which used the **same 15-class, 20,639-image PlantVillage subset, same 70/15/15 split, same 224×224, near-identical augmentation**, with ResNet50 in common — but **without** a CLIP arm and **without** a measured-throughput frontier. That's the gap your work fills; say so explicitly.

## What's in this repo (added by the audit)

| Path | What it is | Lines |
|---|---|---|
| `NOVELTY_AUDIT.md` | This file (top-level pointer, syncs to other devices) | — |
| `research/novelty-audit/REPORT.md` | Full evidence-based report (the main deliverable) | 328 |
| `research/novelty-audit/knowledge_graph.md` | Compact 13-section graph of audit state | 342 |
| `research/novelty-audit/brief.md` | Original audit contract | — |
| `research/novelty-audit/log.tsv` | Machine-readable log (every step + failures) | — |
| `research/novelty-audit/findings/F1.md` | Prior 3+ paradigm PlantVillage comparisons (8 sources) | 288 |
| `research/novelty-audit/findings/F2.md` | Frozen-split methodology (10 sources; verdict: not novel) | 148 |
| `research/novelty-audit/findings/F3.md` | CLIP zero-shot on plant disease (7 sources) | 116 |
| `research/novelty-audit/findings/F4.md` | Accuracy-cost frontier framing (8 sources) | 135 |
| `research/novelty-audit/findings/F5.md` | Bibliography & reading-list audit (13 entries) | 164 |
| `research/novelty-audit/findings/F6.md` | Scope realism for the 6-page paper | 49 |
| `research/novelty-audit/findings/F7_RQ4_collapse_playbook.md` | Why RQ4 failed + how it was fixed | 164 |
| `research/novelty-audit/findings/F8_reproduction_rigor.md` | Rigor inventory: above course-avg, below top-venue | 63 |
| `notebook/plant_disease_detection.ipynb` (cell 31) | **PATCHED 2026-08-27**: RQ4 expert-text matcher fixed, 15/15 coverage | — |

## The single highest-leverage action

**Re-run cell 31 in Colab.** If you see this print:

```
Expert descriptions crawled from GitHub for all 15 classes.
```

then `EXPERT_TEXTS` is non-None, and cell 34 will execute `clip_classify(EXPERT_TEXTS, "clip_expert_text")` and add a 6th row to `outputs/results.csv`. That closes the only collapsed RQ and turns the paper's RQ4 paragraph from a "documented fallback" into an actual finding. Verified end-to-end on 2026-08-27.

## Ranked Friday-night actions (~3 hours)

| # | Action | Time | Payoff |
|---|---|---|---|
| 1 | Re-run cell 31 in Colab; confirm "crawled for all 15" prints; re-run CLIP block | 5 min | Closes the only collapsed RQ |
| 2 | Add Benabbas et al. 2025 (arXiv:2511.18989) to .bib + §2.5 | 5 min | Closes the most important missing citation |
| 3 | Fix paraphrased `r_farhan_3` title (it's "Plant Disease Detection through Multimodal LLMs and CNNs", not what the .bib says) | 5 min | Closes a reviewer title-search failure |
| 4 | Add Hasani 2026, Richter & Kim 2025, Mohanty 2016 to Related Work | 15 min | Foundational + direct-collision citations |
| 5 | Add per-class F1 figure (15-class heatmap from `outputs/per_class_f1.csv`) | 30 min | Surfaces unmined data; a real secondary contribution |
| 6 | Hedge the 0.0004 F1 difference in abstract/§5 ("within single-seed noise") | 5 min | Closes the most likely reviewer attack |
| 7 | Add CLIP FLOPs (4.4 G for ViT-B/32) to Table I | 5 min | Closes the `--` cell |
| 8 | Add Nguyen Quoc 2025 (arXiv:2505.07019 SCOLD), Gupta 2025 (arXiv:2507.08024), Moummad 2026 (arXiv:2604.27178), Noyan 2022 (arXiv:2206.04374), Ugwah & Abolghasemi 2025 to Related Work | 15 min | Closes primary-literature gaps |
| 9 | Single-sentence single-seed hedge in §5 | 5 min | Closes the multi-seed reviewer attack |
| 10 | Inline-cite the cluster `r_tanvir_*` / `r_farhan_*` / `r_ani_*`, or drop the off-topic `r_ani_1..5` (federated, multispectral, pruning, object detection — none of which are in your 5 systems) | 30 min | Cleaner Related Work |
| 11 | If RQ4 still doesn't run, promote "documented fallback" to a §4.5 paragraph (F7 Option B) | 1-2 h | Recovers RQ4 even when the experiment fails |

## What NOT to do

- **Don't fabricate RQ4 data** — if the patch doesn't work, accept the fallback and reframe honestly.
- **Don't drop RQ4 from the paper** — it's your highest-novelty hook; silent removal is worse than honest gap.
- **Don't claim novelty for the frozen split, the bubble plot, or the 5-paradigm comparison itself** — all are saturated subfields. Novelty is in the *content* (CLIP arm + frontier plot), not the *form*.
- **Don't try to swap in a different expert-text source mid-night** — stick to `abelchai/Deep-Plant-Disease-...` per the design spec.
- **Don't attempt multi-seed reruns in 24 hours** — hedge and defer.

## Quick links to the most important evidence

- **The direct-collision paper** (Hasani 2026, same dataset, same split, same augmentation): [PLOS One 21(6):e0349901](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0349901)
- **The most important missing citation** (Benabbas 2025, CNN+ViT+CLIP zero-shot on plant disease): [arXiv:2511.18989](https://arxiv.org/abs/2511.18989)
- **The RQ4 anchor paper** (SCOLD VLM for leaf disease, 186K image-caption corpus): [arXiv:2505.07019](https://arxiv.org/abs/2505.07019)
- **The RQ4 closest analogue** (prompt-based expert evaluation, 82.2% → 87.8% on maize): [arXiv:2507.08024](https://arxiv.org/abs/2507.08024)
- **The Deep-Plant-Disease primary citation** (the dataset RQ4 source-cites from): [arXiv:2604.27178](https://arxiv.org/abs/2604.27178)
- **The 4,140-trained-models bar** (Richter & Kim 2025, Sci Reports 15:18973): [https://www.nature.com/articles/s41598-025-03235-w](https://www.nature.com/articles/s41598-025-03235-w)
- **The foundational PlantVillage comparison** (Mohanty, Hughes, Salathé 2016): [Front Plant Sci 7:1419](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2016.01419/full)

## Audit methodology (for reproducibility)

- **Skill composition:** `super-research` (topic-survey mode) owns the discipline (baseline, log, no-gaming, report format). `deep-research` provides parallel sub-agent fan-out for Phase 3 prior-art search.
- **Depth:** deep (5-8 sub-agents, 25+ sources, 2 follow-up rounds). Achieved: 6 sub-agents + 2 internal angles = 8 angles, 45+ sources.
- **Sub-agent failure recovery:** WebSearch via sub-agents was broken in this environment (Google HTTP 429, DuckDuckGo form chrome). Recovery recipe: parent agent did F3 and F4 directly using `curl -sL http://export.arxiv.org/api/query?...` + direct `arxiv.org/abs/<id>` WebFetch.
- **All URLs in the report are from real WebFetch / arXiv API responses** in this session. No memory URLs.
- **Three sub-agent attempts died with `UnknownError` mid-run** (general-3, general-4, general-7). Pattern documented; only one data point per failure mode so not yet promoted to durable knowledge.

## Where to look first

- **Time-pressed (2 min):** this file
- **Time-pressed (10 min):** `research/novelty-audit/knowledge_graph.md` (compact 13-section graph)
- **Time-pressed (30 min):** `research/novelty-audit/REPORT.md` (the full evidence-based report)
- **Time-pressed (1 h):** REPORT.md + the `findings/` files for the angles most relevant to your Friday-night work
