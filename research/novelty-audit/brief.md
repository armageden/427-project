# Novelty Audit — `427-project` (Plant Disease Detection: From Scratch to Zero-Shot)

## Contract

**Project under audit:** `/home/farhan/427-project/` — a CSE 427 (ML Lab) course project at BRAC University, Group 9. The deliverable is a Colab notebook that trains and evaluates 5 plant-disease classification paradigms on a frozen 15-class PlantVillage subset: a from-scratch CNN, MobileNetV2, EfficientNet-B0, ResNet50, and CLIP ViT-B/32 zero-shot (short prompts vs. expert text descriptions). The accompanying IEEE 6-page paper claims the contribution is the *controlled, efficiency-aware comparison itself* — explicitly **not** a new architecture or dataset (paper line 39).

**Audit question:** *Does this project have defensible novelty on its side, and what should be improved before submission?*

**Primary output:** A single `REPORT.md` with:
1. A **component-by-component novelty verdict** (claim → evidence → verdict), covering: (a) the comparison itself vs. published PlantVillage benchmarks, (b) the frozen-split / accuracy-cost frontier framing, (c) the prompt-quality isolation (RQ4), (d) execution rigor / reproducibility, (e) the paper's positioning and related-work coverage.
2. A **gap / improvement list** with concrete, ranked actions the team can take before Friday submission.
3. A **risk log** for the RQ4 collapse (CLIP-B did not run) and the half-filled bibliography.

**Stopping condition:** When at least 25 distinct sources have been surveyed across 5–8 independent angles, two follow-up rounds have been spent, and a single REPORT.md has been written.

**Mode:** `super-research` topic survey, executed via `deep-research`-style parallel sub-agents.

**Depth:** `deep` — 5–8 sub-agents in round 1, up to 2 follow-up rounds, 25+ sources target.

**Out of scope:** Re-running the training, modifying the notebook, peer review of writing quality, grading.

## Assumptions

- The "novelty" the team can claim is the **meta-contribution** (controlled comparison, frozen split, accuracy-cost frontier, isolated prompt-quality variable) — not new methods. Audit must judge this on its own terms.
- The **paper is a writeup of the notebook**; the notebook is the actual deliverable. Both must be evaluated.
- **Reading-sheet references in the .bib that aren't connected to a specific claim** don't count as evidence of novelty — they count as decoration. Audit should flag this.
- The 15-class subset and frozen-split design are **assumed to be correct** — the audit judges whether the *comparison* is novel, not whether the dataset is novel.
- Today's date: 2026-08-27. Submission deadline: 2026-08-28 (Friday). All improvement suggestions must be feasible within ~24 hours.

## Angles (round 1 — to be expanded into sub-agent prompts)

| # | Angle | What sub-agent investigates |
|---|---|---|
| 1 | **Prior PlantVillage benchmarks** | Existing papers that compare 3+ paradigms on PlantVillage: which models, what split, what metrics, what they conclude. Does the 5-system, frozen-split, accuracy-cost frontier framing already exist? |
| 2 | **Frozen-split / identical-data methodology** | Published work using a single saved split to compare many models fairly. Is "split_indices.json + reuse" a recognized practice or a contribution? |
| 3 | **CLIP zero-shot on PlantVillage specifically** | Prior work applying CLIP to plant disease, especially prompt-engineering, template ensembling, and expert-text vs. class-name comparisons. The RQ4 specific question. |
| 4 | **Accuracy-cost / efficiency frontier framing** | Literature that plots accuracy vs. params/FLOPs/latency for *agricultural* classifiers — does the "bubble plot with macro-F1 vs. latency" figure already exist in the literature? |
| 5 | **VLM + agricultural expert text** | The 2025 arXiv "Multimodal Vision-Language Models in Precision Agriculture" paper the team cites (r_farhan_3, 2504.20419) and any 2024–2026 follow-ups. How does this work relate? |
| 6 | **Course context / scope realism** | Is the work calibrated to an undergraduate ML lab course? Are the contribution claims appropriate for the venue (IEEE conference, 6 pages) and the team size (3 students, 1 deadline)? |
| 7 | **RQ4 collapse: how to recover or report** | The expert-text condition (CLIP-B) did not run — no `expert_descriptions.json`, no row in results. What are the options: rerun, fall back, or reframe as a partial finding? Concrete 24-hour playbook. |
| 8 | **Reproduction & rigor surface** | The notebook reproducibility story (Colab T4, Drive checkpoints, smoke test, frozen split, fixed hyperparameters, no peeking, etc.) — how does this compare to reproducibility standards in the field? |

Round 1 will spawn sub-agents for angles 1–6 in parallel (these are the novelty-adjacent ones). Angles 7–8 are execution / recovery — they may be folded into the report directly or run as a second round if budget allows.

## Log file

`/home/farhan/427-project/research/novelty-audit/log.tsv` — TSV with header row, one row per sub-agent run / claim-check / follow-up. Failed runs logged with status.

## Deliverable

`/home/farhan/427-project/research/novelty-audit/REPORT.md` — single document, written in one pass at Phase 5.
