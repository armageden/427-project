# Video Script — CSE 427 Group 9

**Duration:** 10–12 min
**Format:** Screen recording with paper PDF + Colab notebook + voiceover

---

## SEGMENT 1 — Problem & Research Questions (0:00–2:00)

### Slide: Title + Team (0:00–0:15)

**Show:** Paper page 1 (title + authors)

> "Automated Plant Disease Detection: From Scratch to Zero-Shot — Accuracy–Cost Frontiers and Vision-Language Evaluation on PlantVillage."
>
> We're Group 9 — Tanvir Haider, Farhan Tanvir, Anindya Debnath Ani — from BRAC University CSE 427 Machine Learning Lab.

### Slide: Motivation (0:15–0:45)

**Show:** `figures/eda_class_distribution.png` (the bar chart)

> Plant disease classification is usually reported as a single accuracy number. But accuracy isn't the whole story. In practice, someone deploying a model also cares about speed, disk size, and parameter count — especially if they're running on a phone or an edge device.
>
> So we asked a different question: **how do accuracy and cost trade off across different model paradigms?** Not just "which model is best" — but "which model is best *at what cost*?"

### Slide: 5 Research Questions (0:45–2:00)

**Show:** Paper §1 Introduction, scroll to the 5 RQs

> We set up five research questions and compared five paradigms under absolutely identical conditions — same data, same split, same random seed, same GPU.

**Point to each RQ as you read it:**

> - **RQ1:** How much test quality does a roughly 7x larger CNN buy over a lightweight one?
> - **RQ2:** Can a zero-training vision-language model like CLIP close the gap with supervised fine-tuning?
> - **RQ3:** What does the accuracy-per-cost frontier actually look like when we plot it?
> - **RQ4:** Does replacing short CLIP prompts with real expert-written symptom text from botany sources help? And finally...
> - **RQ5:** How big is the transfer-learning gain over a from-scratch CNN trained with the exact same budget?

---

## SEGMENT 2 — Dataset & Method (2:00–5:00)

### Slide: The Dataset (2:00–3:00)

**Show:** `figures/eda_class_distribution.png` again + notebook cell showing data loading

> We used the PlantVillage subset from Kaggle — 20,639 RGB leaf images across 15 classes of pepper, potato, and tomato diseases.
>
> You can see the imbalance here. Some classes have 2,000+ images, others have under 1,000. This is exactly why we report **macro-F1**, not just accuracy — accuracy alone would hide poor performance on rare classes.
>
> We also inherited the known limitation of PlantVillage data: uniform laboratory backgrounds. That inflates absolute accuracy numbers, and we're honest about it in the paper.

### Slide: Methodology — The Frozen Split (3:00–4:00)

**Show:** Notebook section showing `split_indices.json` loading + stratified split code

> All five paradigms share the same stratified 70/15/15 train/validation/test split with seed 42. We saved the split indices to disk once and reused them for every single model.
>
> This is the key to our comparison. If we shuffled differently for each model, we'd never know if a difference was the model or the split. This way, every model sees exactly the same training, validation, and test images.

### Slide: The 5 Paradigms (4:00–5:00)

**Show:** Notebook sections for each model architecture

> Here's what we compared:
>
> **Scratch CNN:** A small custom network — 4 conv blocks, global average pooling, about 390,000 parameters. This is our honest baseline.
>
> **MobileNetV2, EfficientNet-B0, ResNet50:** Three ImageNet-pretrained models, all fine-tuned with the exact same schedule: head warmup, then full unfreeze, AdamW optimizer, class-weighted cross-entropy.
>
> **CLIP ViT-B/32 in two conditions:** No training at all. We evaluated it zero-shot by averaging five text templates in embedding space and picking the highest cosine similarity.

---

## SEGMENT 3 — Results Walkthrough (5:00–10:00)

### Slide: The Money Table (5:00–6:30)

**Show:** Paper Table I (`outputs/results.csv` on screen)

> Here's the full results table. Let's walk through the key numbers.

**Point to each row as you speak:**

> **Scratch CNN:** 94.58% macro-F1. Not bad — this is an honestly trained baseline, not sandbagged.
>
> **MobileNetV2:** 99.05% macro-F1. That's a +4.47 percentage point jump, and it uses only 2.24 million parameters. Throughput: 1,179 images per second.
>
> **EfficientNet-B0:** 99.17% macro-F1 — 918 images per second — 4 million params — 16 MB on disk.
>
> **ResNet50:** 99.21% macro-F1. That's our top supervised number. But look at the cost: 23.5 million params, 94.5 MB on disk, and throughput drops to 351 images per second — less than half of EfficientNet-B0.
>
> **CLIP zero-shot:** 7.94% macro-F1 with short prompts. A 91-point gap to supervised. Expert text didn't close it — 7.63% macro-F1.

### Slide: The Frontier Plot (6:30–8:00)

**Show:** `figures/fig_frontier_scatter.png` — full screen

> This scatter plot is the central figure of the paper. It answers RQ3 visually.

**Point to each bubble:**

> Y-axis is macro-F1. X-axis is latency — lower is better, meaning faster inference. Bubble size is proportional to parameter count.
>
> Look at the top right: **ResNet50** has the highest macro-F1 but is the slowest supervised model.
>
> Now look at the top-left frontier: **MobileNetV2** and **EfficientNet-B0** are nearly tied on accuracy but run 2-3x faster with a fraction of the disk size.
>
> The practical takeaway is right here in the shape of the frontier: you get almost all the accuracy from a 2-million-parameter MobileNetV2. Adding 10x the parameters and 3x the latency buys you less than two-tenths of a percentage point.

### Slide: Confusion Matrices (8:00–9:00)

**Show:** `figures/fig_confusion_grid.png` — the 6-panel grid

> Here are the confusion matrices for all six systems. Focus on the top row — scratch, MobileNetV2, EfficientNet-B0, ResNet50.
>
> The pretrained models are near-diagonal: almost all mass is on the diagonal. The scratch CNN has more off-diagonal errors, particularly confusing similar-looking disease classes.
>
> Bottom row is CLIP. You can see it's essentially guessing for most classes — with one interesting exception.

### Slide: Per-Class F1 Heatmap (9:00–10:00)

**Show:** `figures/fig_per_class_f1_heatmap.png`

> This is the per-class F1 heatmap. 15 rows, 6 columns. Redder means better.
>
> The key story is in the **TYLCV row** — Tomato Yellow Leaf Curl Virus. Short prompts gave 0.265 F1. Expert text gave 0.578 — that's a genuine +0.313 gain. The expert text actually helped here because "yellow leaf curl virus" is specific enough that a short prompt didn't capture it well.
>
> But look at Potato Late Blight: 0.253 dropped to 0.009. The expert text mentioned "Phytophthora infestans" — the scientific name. CLIP's training data probably didn't see that term in the same visual context, so the embedding actually got worse.
>
> The takeaway: prompt quality matters, but the effect is **heterogeneous** — it helps some classes and hurts others. That's RQ4.

---

## SEGMENT 4 — Limitations & Conclusions (10:00–11:30)

### Slide: Limitations (10:00–10:45)

**Show:** Paper §5 Discussion and Limitations

> We need to be upfront about what this study is and isn't.
>
> **First**, this is a single-seed run. The macro-F1 differences between the top models — 0.0004 between EfficientNet-B0 and ResNet50 — are within the noise floor for 3,096 test images. So we can't claim one is definitively better, and we don't.
>
> **Second**, the lab backgrounds inflate absolute accuracy. These numbers would drop in field conditions.
>
> **Third**, this is a unimodal image benchmark. Only CLIP brings multimodality, and it does so at zero-shot scale with frozen weights.

### Slide: Conclusions (10:45–11:30)

**Show:** Paper §6 Conclusion

> To wrap up: three key takeaways.
>
> **One:** ImageNet transfer is the dominant improvement. Our scratch CNN to MobileNetV2 gap — +4.47 percentage points — is the single biggest gain in the entire study.
>
> **Two:** The practical frontier favors lightweight models. EfficientNet-B0 is within 0.0004 of ResNet50 on macro-F1 while running 2.6x faster and using 1/6th the disk space.
>
> **Three:** Zero-shot CLIP with expert text doesn't close the gap. The prompt-quality effect is real but heterogeneous — and at frozen-CLIP scale, you'd need image-encoder adaptation, not just better prompts, to make VLMs competitive on this task.

---

## SEGMENT 5 — Closing (11:30–12:00)

> That's the project. The notebook runs end-to-end on Google Colab with a T4 GPU, the paper compiles with IEEEtran, and every number in the paper is traceable back to `outputs/results.csv`.
>
> Thank you.

---

## Production Notes

- **Record the screen**, not your face. Switch between:
  - The paper PDF (for structure, tables, figures)
  - The Colab notebook (for code cells, showing it runs)
  - Individual figure PNGs full-screen (especially the frontier plot and heatmap)
- **Pace yourself**: 5 research questions × ~18 seconds each in Segment 1. Leave pauses between sections.
- **The frontier plot is the star** — give it a full 90 seconds on screen.
- Upload to YouTube as **Unlisted**.