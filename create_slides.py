#!/usr/bin/env python3
"""Generate presentation slides for CSE 427 Group 9 video."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE
from pathlib import Path

# ── colors ────────────────────────────────────────────────────────
BG_DARK   = RGBColor(0x1A, 0x1A, 0x2E)  # deep navy
ACCENT    = RGBColor(0x0D, 0x94, 0x88)  # teal
WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
OFFWHITE  = RGBColor(0xE8, 0xE8, 0xF0)
DIM       = RGBColor(0x99, 0x99, 0xAA)
LIGHT_BG  = RGBColor(0x20, 0x2D, 0x50)  # lighter navy for boxes (visible)

# ── consistent layout constants ────────────────────────────────────
MARGIN    = Inches(0.8)   # left margin for all content
FULL_W    = Inches(11.7)   # full content width (= 13.333 - 0.8*2)
TITLE_Y   = Inches(0.4)   # slide title y-position
CONTENT_Y = Inches(1.5)   # start of body content

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)

FIGS = Path("/home/farhan/427-project/figures")
OUT  = Path("/home/farhan/427-project/427_group9_presentation.pptx")

# ── helper functions ───────────────────────────────────────────────

def dark_bg(slide):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = BG_DARK
    bg.line.fill.background()
    sp = bg._element.getparent()
    sp.remove(bg._element)
    sp.insert(2, bg._element)

def set_title(slide, text):
    tb = slide.shapes.add_textbox(MARGIN, TITLE_Y, FULL_W, Inches(0.9))
    tb.text_frame.word_wrap = True
    p = tb.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = text
    r.font.size = Pt(34)
    r.font.color.rgb = ACCENT
    r.font.bold = True

def body_box(slide, y=None, h=None):
    if y is None: y = CONTENT_Y
    if h is None: h = Inches(5.5)
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, MARGIN, y, FULL_W, h)
    box.fill.solid()
    box.fill.fore_color.rgb = LIGHT_BG
    box.line.fill.background()

def body_text(slide, text, y=None, w=None, size=Pt(20)):
    if y is None: y = Inches(CONTENT_Y.inches + 0.3)
    if w is None: w = Inches(FULL_W.inches + 0.6)
    tb = slide.shapes.add_textbox(Inches(MARGIN.inches + 0.2), y, w, Inches(5))
    tb.text_frame.word_wrap = True
    tb.text_frame.text = text
    for p in tb.text_frame.paragraphs:
        for run in p.runs:
            run.font.size = size
            run.font.color.rgb = WHITE

def bullet_list(slide, items, y, size=Pt(18)):
    tb = slide.shapes.add_textbox(Inches(MARGIN.inches + 0.5), y, Inches(FULL_W.inches - 1.0), Inches(5.5))
    tb.text_frame.word_wrap = True
    for i, item in enumerate(items):
        p = tb.text_frame.paragraphs[0] if i == 0 else tb.text_frame.add_paragraph()
        p.text = f"  • {item}"
        p.space_after = Pt(6)
        p.runs[0].font.size = size
        p.runs[0].font.color.rgb = WHITE

def numbered_point(slide, num, title, desc, y):
    """Consistent numbered point: bold number + bold label + description."""
    x = Inches(MARGIN.inches + 0.2)
    w = Inches(FULL_W.inches + 0.6)  # full width minus right margin
    tb = slide.shapes.add_textbox(x, y, w, Inches(0.55))
    tb.text_frame.word_wrap = True
    tb.text_frame.text = ""
    lp = tb.text_frame.paragraphs[0]
    nr = lp.add_run()
    nr.text = f"{num}.  "
    nr.font.size = Pt(18)
    nr.font.color.rgb = ACCENT
    nr.font.bold = True
    lr = lp.add_run()
    lr.text = f"{title}  —  {desc}"
    lr.font.size = Pt(16)
    lr.font.color.rgb = OFFWHITE

def center_text(slide, text, y, size=Pt(56), color=WHITE):
    tb = slide.shapes.add_textbox(MARGIN, y, FULL_W, Inches(1.5))
    tb.text_frame.word_wrap = True
    p = tb.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.size = size
    r.font.color.rgb = color
    r.font.bold = True

def add_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


# ═══════════════════════════════════════════════════════════════════
# SLIDE 1 — Title
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_bg(slide)

tb = slide.shapes.add_textbox(MARGIN, Inches(1.5), FULL_W, Inches(3.0))
tb.text_frame.word_wrap = True
p = tb.text_frame.paragraphs[0]
p.alignment = PP_ALIGN.LEFT
r = p.add_run()
r.text = "Automated Plant Disease Detection"
r.font.size = Pt(42)
r.font.color.rgb = WHITE
r.font.bold = True

p2 = tb.text_frame.add_paragraph()
p2.alignment = PP_ALIGN.LEFT
r2 = p2.add_run()
r2.text = "From Scratch to Zero-Shot"
r2.font.size = Pt(32)
r2.font.color.rgb = ACCENT
r2.font.bold = True

p3 = tb.text_frame.add_paragraph()
p3.alignment = PP_ALIGN.LEFT
r3 = p3.add_run()
r3.text = "Accuracy–Cost Frontiers and Vision-Language Evaluation on PlantVillage"
r3.font.size = Pt(20)
r3.font.color.rgb = OFFWHITE

tb2 = slide.shapes.add_textbox(MARGIN, Inches(4.8), FULL_W, Inches(1.8))
tb2.text_frame.word_wrap = True
p = tb2.text_frame.paragraphs[0]
p.alignment = PP_ALIGN.LEFT
r = p.add_run()
r.text = "Md. Tanvir Haider  ·  M. Farhan Tanvir  ·  Anindya Debnath Ani"
r.font.size = Pt(22)
r.font.color.rgb = WHITE
p2 = tb2.text_frame.add_paragraph()
p2.alignment = PP_ALIGN.LEFT
r2 = p2.add_run()
r2.text = "Group 9  ·  CSE 427 Machine Learning Lab  ·  BRAC University"
r2.font.size = Pt(18)
r2.font.color.rgb = OFFWHITE
p3 = tb2.text_frame.add_paragraph()
p3.alignment = PP_ALIGN.LEFT
r3 = p3.add_run()
r3.text = "Five paradigms  ·  One frozen split  ·  15 plant-disease classes"
r3.font.size = Pt(16)
r3.font.color.rgb = ACCENT

add_notes(slide,
    "Automated Plant Disease Detection: From Scratch to Zero-Shot. "
    "Accuracy-Cost Frontiers and Vision-Language Evaluation on PlantVillage. "
    "We're Group 9: Tanvir Haider, Farhan Tanvir, Anindya Debnath Ani, "
    "from BRAC University CSE 427 Machine Learning Lab."
)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 2 — Motivation
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_bg(slide)
set_title(slide, "Why Compare Accuracy and Cost?")

body_text(slide,
    "Plant disease classification is usually reported as a single accuracy number.\n\n"
    "But deploying a model also means asking:\n"
    "  •  How fast does it run?\n"
    "  •  How much disk space does it need?\n"
    "  •  How many parameters does it have?\n\n"
    "Our question: Not just \"which model is best\" — but \"which model is best at what cost?\"",
    w=Inches(6.0)
)

img = slide.shapes.add_picture(
    str(FIGS / "eda_class_distribution.png"),
    Inches(7.8), Inches(CONTENT_Y.inches + 0.3), width=Inches(5.0)
)

add_notes(slide,
    "Plant disease classification is usually reported as a single accuracy number. "
    "But deployment also cares about speed, disk size, parameter count. "
    "Our question: how do accuracy and cost trade off across different model paradigms?"
)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 3 — Research Questions
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_bg(slide)
set_title(slide, "Five Research Questions")

rqs = [
    ("RQ1 — Scale payoff",
     "How much more test quality does a ~7× larger CNN buy over a lightweight one?"),
    ("RQ2 — VLM gap",
     "Can a zero-training vision-language model (CLIP) close the gap with supervised fine-tuning?"),
    ("RQ3 — Frontier",
     "What does the accuracy-per-cost frontier look like when we plot macro-F1 vs latency?"),
    ("RQ4 — Prompt quality",
     "Does replacing short prompts with expert-written symptom text improve zero-shot CLIP?"),
    ("RQ5 — Transfer gain",
     "How big is the transfer-learning gain over a from-scratch CNN under the same budget?"),
]
for i, (label, desc) in enumerate(rqs):
    numbered_point(slide, i+1, label, desc, Inches(CONTENT_Y.inches + 0.3) + Inches(0.95) * i)

add_notes(slide,
    "Five research questions, five paradigms, identical conditions."
)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 4 — Dataset
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_bg(slide)
set_title(slide, "Dataset: PlantVillage (Kaggle)")

body_text(slide,
    "emmarex/plantdisease — 20,639 RGB leaf images, 15 classes\n"
    "Pepper, potato, and tomato diseases\n\n"
    "Key characteristics:\n"
    "  •  Severe class imbalance  →  macro-F1 is primary metric\n"
    "  •  Laboratory backgrounds inflate accuracy\n"
    "  •  Uniform backgrounds  →  numbers drop in field conditions",
    w=Inches(6.0)
)

img = slide.shapes.add_picture(
    str(FIGS / "eda_class_distribution.png"),
    Inches(7.8), Inches(CONTENT_Y.inches + 0.3), width=Inches(5.0)
)

add_notes(slide,
    "20,639 RGB leaf images across 15 classes of pepper, potato, and tomato diseases. "
    "Severe class imbalance — some classes have 2000+ images, others under 1000."
)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 5 — Methodology
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_bg(slide)
set_title(slide, "Methodology: One Frozen Split, All Models")

body_text(slide,
    "Stratified 70/15/15 train/val/test split — seed 42\n"
    "Split indices saved once and reused by every model\n\n"
    "This is the key to a valid comparison: every model sees exactly\n"
    "the same training, validation, and test images.\n\n"
    "Preprocessing pipeline (identical for all models):\n"
    "  •  Resize to 224×224\n"
    "  •  ImageNet mean/std normalization\n"
    "  •  Random horizontal flip, rotation ±15°, ColorJitter\n"
    "  •  Class-weighted cross-entropy + label smoothing 0.1"
)

add_notes(slide,
    "All five paradigms share the same stratified 70/15/15 split with seed 42. "
    "Split indices saved once, reused by every model."
)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 6 — Five Paradigms
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_bg(slide)
set_title(slide, "Five Paradigms Under One Protocol")

paradigms = [
    ("Scratch CNN",
     "4 Conv-BN-ReLU-MaxPool blocks + GAP. ~390K params. Honest baseline — no pretraining."),
    ("MobileNetV2",
     "ImageNet transfer. 2.24M params. Same schedule: head warmup → full unfreeze."),
    ("EfficientNet-B0",
     "ImageNet transfer. 4.03M params. Same schedule, same epoch budget."),
    ("ResNet50",
     "ImageNet transfer. 23.54M params. Heaviest supervised model."),
    ("CLIP ViT-B/32",
     "Zero-shot — no training. Two prompt conditions: short hand-crafted vs. expert symptom text."),
]
for i, (name, desc) in enumerate(paradigms):
    numbered_point(slide, i+1, name, desc, Inches(CONTENT_Y.inches + 0.1) + Inches(1.05) * i)

add_notes(slide,
    "Five paradigms. Scratch CNN, MobileNetV2, EfficientNet-B0, ResNet50, CLIP ViT-B/32."
)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 7 — Results Table
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_bg(slide)
set_title(slide, "Results: Quality and Cost on Held-Out Test Set")

rows, cols = 8, 8
tbl = slide.shapes.add_table(rows, cols,
    MARGIN, Inches(CONTENT_Y.inches + 0.2), FULL_W, Inches(5.2)).table

headers = ["System", "Params (M)", "Disk (MB)", "GFLOPs", "img/s", "ms/img", "Accuracy", "macro-F1"]
data = [
    ["Scratch CNN",      "0.39",  "1.6",    "1.5", "1480.1", "0.68", "0.9570", "0.9458"],
    ["MobileNetV2",      "2.24",  "9.2",    "0.7", "1179.1", "0.85", "0.9935", "0.9905"],
    ["EfficientNet-B0",  "4.03",  "16.4",   "0.8", "918.2",  "1.09", "0.9955", "0.9917"],
    ["ResNet50",         "23.54", "94.5",   "8.3", "350.9",  "2.85", "0.9942", "0.9921"],
    ["CLIP-A (short)",   "151.3", "~600",   "4.4", "194.8",  "5.13", "0.1302", "0.0794"],
    ["CLIP-B (expert)",  "151.3", "~600",   "4.4", "205.4",  "4.87", "0.1592", "0.0763"],
    ["Best supervised",  "—",     "—",      "—",   "—",      "—",    "0.9955", "0.9921"],
]

for c, h in enumerate(headers):
    cell = tbl.cell(0, c)
    cell.text = ""
    p = cell.text_frame.paragraphs[0]
    r = p.add_run()
    r.text = h
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = WHITE
    r.font.name = "Calibri"
    p.alignment = PP_ALIGN.CENTER
    cell.fill.solid()
    cell.fill.fore_color.rgb = ACCENT

col_widths = [Inches(2.2), Inches(1.2), Inches(1.1), Inches(1.1), Inches(1.1), Inches(1.0), Inches(1.2), Inches(1.2)]
for c, w in enumerate(col_widths):
    tbl.columns[c].width = w

for r, row in enumerate(data, start=1):
    for c, v in enumerate(row):
        cell = tbl.cell(r, c)
        cell.text = ""
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = v
        run.font.size = Pt(13)
        run.font.color.rgb = WHITE
        run.font.name = "Calibri"
        # Highlight best supervised row
        if r == 7:
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(0x0A, 0x2D, 0x3A)

# Bold the macro-F1 values for supervised models
for r in [1, 2, 3, 4]:
    cell = tbl.cell(r, 7)
    p = cell.text_frame.paragraphs[0]
    for run in p.runs:
        run.font.bold = True

add_notes(slide,
    "Here's the full results table. Scratch CNN: 94.58% macro-F1. "
    "MobileNetV2: 99.05% — a 4.47 point jump. EfficientNet-B0: 99.17%. "
    "ResNet50: 99.21% — top supervised but slowest. CLIP: 7.94%."
)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 8 — Frontier Plot
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_bg(slide)
set_title(slide, "The Frontier: Macro-F1 vs Latency")

img = slide.shapes.add_picture(
    str(FIGS / "fig_frontier_scatter.png"),
    MARGIN, Inches(CONTENT_Y.inches - 0.1), height=Inches(5.8)
)

# Callout text (bottom-right)
tb = slide.shapes.add_textbox(Inches(0.8), Inches(6.3), FULL_W, Inches(0.8))
tb.text_frame.word_wrap = True
p = tb.text_frame.paragraphs[0]
p.alignment = PP_ALIGN.LEFT
r = p.add_run()
r.text = ("ResNet50: top macro-F1 but slowest supervised (351 img/s)    |    "
         "EfficientNet-B0: within 0.0004 at 2.6× faster    |    "
         "MobileNetV2: nearly tied, 3.3× faster")
r.font.size = Pt(12)
r.font.color.rgb = DIM

add_notes(slide,
    "The central figure. Y-axis: macro-F1. X-axis: latency — lower is faster. "
    "Bubble size: parameter count. The practical frontier favors lightweight models."
)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 9 — Confusion Matrices
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_bg(slide)
set_title(slide, "Confusion Matrices: All Six Systems")

img = slide.shapes.add_picture(
    str(FIGS / "fig_confusion_grid.png"),
    MARGIN, Inches(CONTENT_Y.inches - 0.1), height=Inches(5.8)
)

add_notes(slide,
    "Confusion matrices for all six systems. Pretrained models: near-diagonal. "
    "Scratch CNN: more off-diagonal errors. CLIP: essentially guessing."
)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 10 — Per-Class F1 Heatmap
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_bg(slide)
set_title(slide, "Per-Class F1: Expert Text Helps Some, Hurts Others")

img = slide.shapes.add_picture(
    str(FIGS / "fig_per_class_f1_heatmap.png"),
    MARGIN, Inches(CONTENT_Y.inches - 0.1), height=Inches(5.8)
)

# Annotation box on right side
ax = Inches(8.5)
aw = Inches(4.0)
box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, ax, Inches(CONTENT_Y.inches - 0.1), aw, Inches(5.8))
box.fill.solid()
box.fill.fore_color.rgb = LIGHT_BG
box.line.fill.background()

tb = slide.shapes.add_textbox(Inches(ax.inches + 0.3), Inches(CONTENT_Y.inches + 0.2), Inches(aw.inches - 0.6), Inches(5.0))
tb.text_frame.word_wrap = True

items = [
    ("RQ4 — Key Finding", ACCENT, 18, True),
    ("", OFFWHITE, 6, False),  # spacer
    ("TYLCV:", ACCENT, 15, True),
    ("  short 0.265 → expert 0.578  (+0.313)", OFFWHITE, 14, False),
    ("Potato Late Blight:", ACCENT, 15, True),
    ("  short 0.253 → expert 0.009  (−0.244)", OFFWHITE, 14, False),
    ("Why? Expert text mentions 'Phytophthora infestans' — CLIP never trained on that scientific name.", DIM, 13, False),
    ("", OFFWHITE, 6, False),
    ("Takeaway:", ACCENT, 15, True),
    ("Prompt-quality effect is heterogeneous — helps some classes, hurts others.", DIM, 14, False),
]

for i, (text, color, size, bold) in enumerate(items):
    p = tb.text_frame.paragraphs[0] if i == 0 else tb.text_frame.add_paragraph()
    r = p.add_run()
    r.text = text
    r.font.size = Pt(size)
    r.font.color.rgb = color
    if bold:
        r.font.bold = True

add_notes(slide,
    "Per-class F1 heatmap. TYLCV: 0.265 to 0.578 — genuine gain. "
    "Potato Late Blight: 0.253 to 0.009 — expert text mentioned Phytophthora infestans. "
    "RQ4 answered: prompt effect is heterogeneous."
)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 11 — Key Findings
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_bg(slide)
set_title(slide, "Key Findings Across RQs")

findings = [
    ("Transfer Gain (RQ5)",
     "ImageNet transfer is the dominant improvement: Scratch CNN → MobileNetV2 +4.47 pp macro-F1."),
    ("Scale Payoff (RQ1)",
     "MobileNetV2 → ResNet50: only +0.16 pp macro-F1, but 10× more params, 3× slower."),
    ("Frontier (RQ3)",
     "EfficientNet-B0 vs ResNet50: 0.04 pp macro-F1 difference. EfficientNet-B0 2.6× faster, 1/6 disk."),
    ("VLM Gap (RQ2)",
     "Zero-shot CLIP: 7.94% macro-F1 vs 99.21% best supervised. Gap = 91 pp."),
    ("Prompt Quality (RQ4)",
     "Expert text: +0.313 F1 on TYLCV, −0.244 on Potato Late Blight. Not uniformly positive."),
]
for i, (label, desc) in enumerate(findings):
    numbered_point(slide, i+1, label, desc, Inches(CONTENT_Y.inches + 0.2) + Inches(0.98) * i)

add_notes(slide,
    "Transfer gain: 4.47pp. Scale payoff: only 0.16pp for 10× more params. "
    "Frontier favors lightweight. CLIP gap is 91pp. Prompt effect is heterogeneous."
)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 12 — Limitations
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_bg(slide)
set_title(slide, "Limitations")

body_text(slide,
    "1.  Single-seed run\n"
    "    The 0.04 pp gap between EfficientNet-B0 and ResNet50 is within the\n"
    "    noise floor for 3,096 test images at macro-F1 ≈ 0.99.\n\n"
    "2.  Laboratory backgrounds\n"
    "    PlantVillage images are lab-stripped with uniform backgrounds.\n"
    "    Accuracy would drop in field conditions.\n\n"
    "3.  Unimodal benchmark\n"
    "    Only CLIP brings multimodality — at zero-shot scale with frozen weights.\n\n"
    "4.  Single dataset\n"
    "    PlantVillage only. No cross-dataset generalization test."
)

add_notes(slide,
    "Four limitations: single seed, lab backgrounds, unimodal benchmark, single dataset."
)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 13 — Three Takeaways
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_bg(slide)
set_title(slide, "Three Takeaways")

takes = [
    ("Transfer is the dominant gain",
     "Scratch CNN → MobileNetV2: +4.47 pp macro-F1. "
     "ImageNet pretraining is the single biggest improvement in the study."),
    ("Lightweight models win the frontier",
     "EfficientNet-B0: within 0.04 pp of ResNet50, 2.6× faster, 1/6 disk space. "
     "ResNet50 only worth it if the last fraction of a point matters more than cost."),
    ("Zero-shot CLIP is far behind — even with expert text",
     "7.94% macro-F1 vs 99.21% best supervised. "
     "Expert text helps some classes, hurts others. "
     "You'd need image-encoder adaptation, not just better prompts."),
]
for i, (title, desc) in enumerate(takes):
    numbered_point(slide, i+1, title, desc, Inches(CONTENT_Y.inches + 0.3) + Inches(1.75) * i)

add_notes(slide,
    "Three takeaways. One: transfer is the dominant gain. Two: lightweight models win the frontier. "
    "Three: zero-shot CLIP is far behind — even with expert text."
)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 14 — Thank You
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_bg(slide)

tb = slide.shapes.add_textbox(MARGIN, Inches(2.0), FULL_W, Inches(1.2))
p = tb.text_frame.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = p.add_run()
r.text = "Thank You"
r.font.size = Pt(56)
r.font.color.rgb = WHITE
r.font.bold = True

tb2 = slide.shapes.add_textbox(MARGIN, Inches(4.0), FULL_W, Inches(2.0))
tb2.text_frame.word_wrap = True

links = [
    ("Paper:", "plant_disease_ieee_paper_overleaf.zip"),
    ("Notebook:", "notebook/plant_disease_detection.ipynb"),
    ("Code + data:", "427-project/"),
]
for i, (label, path) in enumerate(links):
    p = tb2.text_frame.paragraphs[0] if i == 0 else tb2.text_frame.add_paragraph()
    p.alignment = PP_ALIGN.CENTER
    r1 = p.add_run()
    r1.text = f"{label}  "
    r1.font.size = Pt(18)
    r1.font.color.rgb = ACCENT
    r1.font.bold = True
    r2 = p.add_run()
    r2.text = path
    r2.font.size = Pt(16)
    r2.font.color.rgb = OFFWHITE

add_notes(slide, "Thank you.")


# ── SAVE ───────────────────────────────────────────────────────────
prs.save(str(OUT))
print(f"Saved to {OUT}")
print(f"Slide count: {len(prs.slides)}")