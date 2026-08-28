#!/usr/bin/env python3
"""Generate defense guide PDF for CSE 427 Group 9."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, mm
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, HRFlowable)
from pathlib import Path

OUT = Path("/home/farhan/427-project/427_defense_guide.pdf")

# ── single style hierarchy with consistent left edge ───────────────
styles = getSampleStyleSheet()
W, H = A4
ML = 0.9 * inch   # margin-left
MR = 0.9 * inch   # margin-right

base = ParagraphStyle("base", fontName="Helvetica", fontSize=10, leading=14, textColor=colors.HexColor("#222222"), spaceAfter=4)

title_st = ParagraphStyle("title_st", parent=base, fontName="Helvetica-Bold", fontSize=24, leading=28, textColor=colors.HexColor("#0D9488"), spaceAfter=2)
sub_st = ParagraphStyle("sub_st", parent=base, fontName="Helvetica", fontSize=16, leading=20, textColor=colors.HexColor("#555555"), spaceAfter=2)
h1_st = ParagraphStyle("h1_st", parent=base, fontName="Helvetica-Bold", fontSize=14, leading=17, textColor=colors.HexColor("#1A1A2E"), spaceAfter=2, spaceBefore=14)
h2_st = ParagraphStyle("h2_st", parent=base, fontName="Helvetica-Bold", fontSize=12, leading=15, textColor=colors.HexColor("#0D9488"), spaceAfter=2, spaceBefore=8)
p_st = ParagraphStyle("p_st", parent=base, fontName="Helvetica", fontSize=10, leading=14, textColor=colors.HexColor("#222222"), spaceAfter=4)
b_st = ParagraphStyle("b_st", parent=p_st, fontName="Helvetica-Bold")
i_st = ParagraphStyle("i_st", parent=p_st, fontName="Helvetica-Oblique", fontSize=9, textColor=colors.HexColor("#777777"))
quote_st = ParagraphStyle("quote_st", parent=p_st, fontSize=9.5, leading=13, textColor=colors.HexColor("#333333"), borderColor=colors.HexColor("#0D9488"), borderWidth=1, borderStyle="solid", borderPadding=10, backColor=colors.HexColor("#F5FAFA"))
answer_st = ParagraphStyle("answer_st", parent=quote_st, backColor=colors.HexColor("#E8F6F5"))
small_st = ParagraphStyle("small_st", parent=p_st, fontSize=8.5, leading=11, textColor=colors.HexColor("#666666"))

# ── document ─────────────────────────────────────────────────────
doc = SimpleDocTemplate(
    str(OUT), pagesize=A4,
    leftMargin=ML, rightMargin=MR,
    topMargin=0.7 * inch, bottomMargin=0.7 * inch,
    title="CSE 427 Group 9 - Paper Defense Guide",
    author="Group 9, CSE 427, BRAC University",
)

S = []
def H1(t): S.append(Paragraph(t, h1_st))
def H2(t): S.append(Paragraph(t, h2_st))
def P(t):  S.append(Paragraph(t, p_st)))
def B(t):  S.append(Paragraph(t, b_st)))
def I(t):  S.append(Paragraph(t, i_st)))
def Q(t):  S.append(Paragraph(t, quote_st)))
def A(t):  S.append(Paragraph(t, answer_st)))
def R():   S.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#DDDDDD"))))
def SP(h=0.15): S.append(Spacer(1, h * inch)))

def LIST(items):
    for label, body in items:
        S.append(Paragraph(f"<b>{label}</b> {body}", p_st)))
        SP(0.08)

# ═════════════════════════════════════════════════════════════════
# PAGE 1 — TITLE + ABSTRACT + INTRODUCTION
# ═════════════════════════════════════════════════════════════════

P("Automated Plant Disease Detection");  # using p_st so it sits at same left margin
S[-1].style = ParagraphStyle("t1", parent=title_st, fontSize=24, leading=28)
S[-1] = Paragraph("Automated Plant Disease Detection — From Scratch to Zero-Shot", title_st)
SP(0.1)
P("Paper Defense Guide · Presenting to Faculty", sub_st)
SP(0.05)
P("Group 9 · CSE 427 Machine Learning Lab · BRAC University")
SP(0.05)
P("Md. Tanvir Haider · M. Farhan Tanvir · Anindya Debnath Ani", small_st)

SP(0.4)
H1("1. The Abstract — Your Elevator Pitch")
R()
SP()

P("The abstract is a mini-version of the entire paper. Here is what each sentence means and why it matters:")
SP()

Q("<b>Sentence 1:</b> \"We compare five plant-disease classification paradigms under one frozen stratified split of a 15-class PlantVillage subset.\" — <b>\"Frozen\"</b> means the split indices were saved and reused. Every model saw the exact same training, validation, and test images. Without this, no comparison is valid.")
SP()
Q("<b>Sentence 2:</b> \"The evaluation prices both quality and cost: accuracy, macro-F1, parameters, approximate FLOPs, disk size, and measured T4 throughput.\" — Most undergraduate projects stop at accuracy. You added five cost metrics. This shows engineering judgment — you are thinking about deployment, not just benchmarks.")
SP()
Q("<b>Sentence 3:</b> \"ImageNet transfer lifts macro-F1 from 0.9458 (scratch CNN) to 0.9905 (MobileNetV2) and 0.9917 (EfficientNet-B0). ResNet50 reaches 0.9921 but EfficientNet-B0 is within 0.0004 at 918.2 img/s vs 350.9 img/s.\" — Memorize these numbers. They come up in every conversation.")
SP()
Q("<b>Sentence 4:</b> \"Zero-shot CLIP remains far behind at 0.0794 macro-F1, and replacing prompts with expert text does NOT close the gap (CLIP-B 0.0763, Δ = −0.0031).\" — Honest reporting of a negative result. The expert text helped some classes but hurt others.")
SP()
Q("<b>Sentence 5:</b> \"We report these numbers with explicit limitations: laboratory-stripped images inflate accuracy, severe class imbalance motivates macro-F1, and the benchmark is unimodal.\" — You preemptively list the three biggest criticisms before anyone else can raise them.")

SP(0.3)
H1("2. Five Research Questions — and Their Answers")
R()
SP()

questions = [
    ("RQ5 — Transfer Gain:", "How big is the transfer gain over from-scratch? <b>Answer:</b> +4.47 pp macro-F1. ImageNet pretraining is the single biggest improvement in the study."),
    ("RQ1 — Scale Payoff:", "How much does ~7× larger buy over a lightweight model? <b>Answer:</b> +0.16 pp. Almost nothing. 10× the parameters for a rounding error of improvement."),
    ("RQ3 — Frontier:", "What does accuracy-per-cost trade-off look like? <b>Answer:</b> EfficientNet-B0 is within 0.0004 macro-F1 of ResNet50, runs 2.6× faster, uses 1/6 disk space."),
    ("RQ2 — VLM Gap:", "Can zero-shot CLIP close the gap with supervised? <b>Answer:</b> No. 7.94% vs 99.21% macro-F1. A 91 pp gap."),
    ("RQ4 — Prompt Quality:", "Does expert-written symptom text improve CLIP? <b>Answer:</b> Sometimes yes (TYLCV +0.313), sometimes no (Potato Late Blight −0.244). Heterogeneous."),
]
LIST(questions)

# ═════════════════════════════════════════════════════════════════
# PAGE 2 — METHODOLOGY + RESULTS TABLE
# ═════════════════════════════════════════════════════════════════
S.append(PageBreak())
SP(0.05)

H1("3. Dataset and Methodology — The Credibility Engine")
R()
SP()

H2("The Frozen Split")
P("<b>Stratified 70/15/15 train/val/test split, seed 42. Split indices saved to JSON and reused for every model.</b>")
Q("This is the single most defensible technical decision in the paper. Every model saw exactly the same training, validation, and test images. Anyone can load <font face='Courier'>split_indices.json</font> and reproduce your exact train/val/test assignment.")

H2("Preprocessing Pipeline")
P("<b>Resize 224×224, ImageNet mean/std, horizontal flip, rotation ±15°, ColorJitter, class-weighted cross-entropy + label smoothing 0.1.</b>")
Q("Every model got exactly the same preprocessing. No per-model tuning. Class imbalance handled through loss weighting, not oversampling. Label smoothing prevents overconfidence.")

H2("Five Paradigms Compared")
LIST([
    ("Scratch CNN (0.39M params):", "4 Conv-BN-ReLU-MaxPool + GAP + linear head. 94.58% macro-F1 — respectable for a model this tiny, not sandbagged."),
    ("MobileNetV2 (2.24M):", "ImageNet transfer. Head warmup, full unfreeze, AdamW. 99.05% macro-F1."),
    ("EfficientNet-B0 (4.03M):", "ImageNet transfer. 99.17% macro-F1."),
    ("ResNet50 (23.54M):", "ImageNet transfer. 99.21% macro-F1 — top supervised. But 94.5 MB disk."),
    ("CLIP ViT-B/32 (151M):", "Two prompt conditions. Zero-shot. No training. 7.94% macro-F1."),
])

SP(0.3)

H1("4. Results Table — The Headline Numbers")
R()
SP()

P("This is the single most important slide in your presentation. Every claim traces back to this table:")

data = [
    ["System", "Params (M)", "Disk (MB)", "GFLOPs", "img/s", "ms/img", "Accuracy", "macro-F1"],
    ["Scratch CNN", "0.39", "1.6", "1.5", "1,480", "0.68", "0.9570", "0.9458"],
    ["MobileNetV2", "2.24", "9.2", "0.7", "1,179", "0.85", "0.9935", "0.9905"],
    ["EfficientNet-B0", "4.03", "16.4", "0.8", "918", "1.09", "0.9955", "0.9917"],
    ["ResNet50", "23.54", "94.5", "8.3", "351", "2.85", "0.9942", "0.9921"],
    ["CLIP-A (short)", "151", "~600", "4.4", "195", "5.13", "0.1302", "0.0794"],
    ["CLIP-B (expert)", "151", "~600", "4.4", "205", "4.87", "0.1592", "0.0763"],
]

tbl = Table(data, hAlign="LEFT", colWidths=[1.0*inch] + [0.75*inch]*4 + [0.7*inch]*3)
tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0D9488")),
    ("TEXTCOLOR",  (0, 0), (-1, 0), colors.white),
    ("FONTNAME",   (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE",   (0, 0), (-1, -1), 9),
    ("ALIGN",      (1, 0), (-1, -1), "CENTER"),
    ("ALIGN",      (0, 0), (-1, 0), "CENTER"),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#F0F5F5"), colors.white]),
    ("GRID",       (0, 0), (-1, -1), 0.25, colors.HexColor("#CCCCCC")),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ("TOPPADDING",    (0, 0), (-1, -1), 5),
]))
S.append(tbl)
SP(0.2)

P("<b>Three things to point out to your faculty:</b>")
P("1. <b>Scratch CNN is not sandbagged.</b> 94.58% macro-F1 on 15 classes with 0.39M params is respectable. The transfer gain is real — you did not make the baseline weak to inflate the gap.")
P("2. <b>The CLIP numbers are honest.</b> 7.94% macro-F1 is terrible, and you say so. Academic integrity means reporting negative results.")
P("3. <b>The cost columns tell a different story than accuracy alone.</b> Most projects stop at accuracy. You added params, disk, FLOPs, throughput. That is engineering judgment.")

# ═════════════════════════════════════════════════════════════════
# PAGE 3 — RQ FINDINGS
# ═════════════════════════════════════════════════════════════════
S.append(PageBreak())
SP(0.05)

H1("5. Research Question Findings")
R()
SP()

rqs = [
    ("<b>RQ5 — Transfer Gain:</b> \"Under the same split and budget, ImageNet transfer is the dominant improvement: macro-F1 rises from 0.9458 (scratch CNN) to 0.9905 (MobileNetV2) [+0.0447].\""),
    ("<b>Key point:</b> If you could report only one finding: pretraining on ImageNet and fine-tuning on PlantVillage is worth 4.47 pp of macro-F1 compared to training from scratch with identical data, split, and budget. This is an existence proof of transfer learning for plant pathology."),
]
for label, body in rqs:
    P(f"{label} {body}")
    SP(0.05)

rqs2 = [
    ("<b>RQ1 — Scale Payoff:</b> \"Scaling from MobileNetV2 to ResNet50 changes macro-F1 from 0.9905 to 0.9921, only +0.0016, while parameters rise from 2.24M to 23.54M and throughput falls from 1179.1 to 350.9 img/s.\""),
    ("<b>Key point:</b> Bigger is not always better. On this benchmark, a 23M-param model buys one-sixth of a percentage point over a 2M-param model. In a phone app for farmers, you would choose MobileNetV2 every time."),
]
for label, body in rqs2:
    P(f"{label} {body}")
    SP(0.05)

rqs3 = [
    ("<b>RQ3 — The Frontier:</b> \"By macro-F1 alone, ResNet50 is the top supervised system at 0.9921, but it is also the slowest at 350.9 img/s. EfficientNet-B0 is within 0.0004 at 918.2 img/s. The frontier favors the lightweight transfer-learned models.\""),
    ("<b>Key point:</b> The frontier plot crystallizes the thesis. You want the model at top-left — high F1, low latency. That is EfficientNet-B0 and MobileNetV2, not ResNet50."),
]
for label, body in rqs3:
    P(f"{label} {body}")
    SP(0.05)

rqs4 = [
    ("<b>RQ2 — VLM Gap:</b> \"Zero-shot CLIP scores 0.0794 macro-F1 versus 0.9921 for the best supervised system, a gap of 0.9127.\""),
    ("<b>Key point:</b> This is not evidence VLMs are bad at plant pathology. It is evidence that frozen zero-shot evaluation with a general-purpose VLM is insufficient. The right next step is CLIP with a LoRA adapter — but that is a different paper."),
]
for label, body in rqs4:
    P(f"{label} {body}")
    SP(0.05)

rqs5 = [
    ("<b>RQ4 — Prompt Quality:</b> \"Expert text helped TYLCV (0.265 → 0.578) but killed Potato Late Blight (0.253 → 0.009). Net Δ = −0.0031 macro-F1.\""),
    ("<b>Key point:</b> This was a controlled variable-isolation experiment. Same images, same model, same 5-template averaging. Only the text payload changed. If better prompts were the answer, macro-F1 should go up. It did not. The lesson: you need to adapt the image encoder, not just write better prompts."),
]
for label, body in rqs5:
    P(f"{label} {body}")
    SP(0.05)

SP(0.3)

# ── LIMITATIONS ──────────────────────────────────────────────────
H1("6. Limitations — Preempting Criticism")
R()
SP()

P("This section is your shield. You preemptively address four critiques before anyone can raise them:")
SP()

Q("<b>1. \"These accuracy numbers are too high — 99%?\"</b> — Yes, lab backgrounds inflate them. We documented this. The relative comparisons still hold: the gap between scratch and transfer, and between transfer and zero-shot, is real regardless of absolute level.")
SP()
Q("<b>2. \"Single seed — not rigorous.\"</b> — We agree. The 0.0004 difference is within noise. We are not claiming one model is definitively better — we are describing a frontier. We are explicit about the noise floor.")
SP()
Q("<b>3. \"Unimodal benchmark.\"</b> — Only CLIP brings multimodality. We are transparent about this. We are not claiming to have solved multimodal plant-disease classification.")
SP()
Q("<b>4. \"Single dataset — no OOD test.\"</b> — PlantVillage only. No cross-dataset generalization. Hasani 2026 did OOD. We did not. We acknowledge this.")

SP(0.2)
P("<b>What to tell faculty:</b> \"We are not overselling. Every limitation is disclosed. The claims are proportional to the evidence. A good paper does not hide weaknesses — it names them.\"", quote_st)

# ═════════════════════════════════════════════════════════════════
# PAGE 4 — FACULTY Q&A + CLOSING
# ═════════════════════════════════════════════════════════════════
S.append(PageBreak())
SP(0.05)

H1("7. Faculty Q&A — Prepared Responses")
R()
SP()

qa = [
    ("<b>\"Why should I accept this? It is just running pretrained models.\"</b>",
     "<b>Your answer:</b> \"The contribution is the controlled comparison, not the models themselves. Five paradigms, one frozen split, with both quality and cost metrics — that has not been done on PlantVillage with CLIP included.\""),
    ("<b>\"The accuracy is too high — 99%?\"</b>",
     "<b>Your answer:</b> \"Lab backgrounds inflate it. We document this. The relative comparisons still hold — the gap between scratch and transfer, and between transfer and zero-shot, is real regardless of absolute level.\""),
    ("<b>\"Single seed — not rigorous.\"</b>",
     "<b>Your answer:</b> \"Agreed. We are explicit about it. The differences we claim (4.47 pp) are large relative to noise. The ones we do not claim (0.04 pp) we explicitly say are within noise.\""),
    ("<b>\"Why CLIP? It is obviously not for this.\"</b>",
     "<b>Your answer:</b> \"That is the point. RQ2 is about measuring the gap. Negative results are still results. We also showed expert text does not fix it — that is two findings from one experiment.\""),
    ("<b>\"What makes this above average?\"</b>",
     "<b>Your answer:</b> \"We did a novelty audit, tracked every number to a CSV, froze the split, measured cost, and included honest limitations. Most undergraduate projects do not do any of that.\""),
]
for label, body in qa:
    Q(f"{label}<br/><br/>{body}")
    SP(0.15)

SP(0.3)

H1("8. Closing — The 30-Second Summary")
R()
SP()

P("If your faculty says \"summarize your project in 30 seconds\":")
SP()
Q("\"We compared five paradigms — scratch CNN, MobileNetV2, EfficientNet-B0, ResNet50, and zero-shot CLIP — on a 15-class PlantVillage subset under one frozen stratified split. We found that ImageNet transfer is the dominant improvement, lifting macro-F1 by 4.47 pp over from-scratch training. We also found that scaling up to ResNet50 buys almost nothing — EfficientNet-B0 is within 0.0004 macro-F1 while running 2.6× faster and using one-sixth the disk space. And we showed that zero-shot CLIP, even with expert-written disease descriptions, is not competitive — a 91 pp gap remains.\"", answer_st)

# ── FOOTER ─────────────────────────────────────────────────────
def footer(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7)
    canv.setFillGray(0.45)
    canv.drawString(ML, 0.4 * inch, "CSE 427 Group 9 — Paper Defense Guide")
    canv.drawRightString(A4[0] - MR, 0.4 * inch, f"Page {doc.page}")
    canv.restoreState()

doc.build(S, onFirstPage=footer, onLaterPages=footer)
print(f"Saved to {OUT}")