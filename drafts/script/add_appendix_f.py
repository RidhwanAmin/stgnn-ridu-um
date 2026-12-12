"""Add Appendix F1 to F3: plain-language explanations of Preliminary
Findings (1) to (3), each with a chart or diagram, at the end of the deck,
and list section F on the appendix divider.

Usage: python add_appendix_f.py IN.pptx OUT.pptx
"""
import sys
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Pt, Emu
from table_fonts import text_h

E = 12700
INK, GREY, RED, LIGHT = RGBColor(0x1A, 0x1A, 0x1A), RGBColor(0x8A, 0x8A, 0x8A), RGBColor(0x9B, 0x1C, 0x1C), RGBColor(0xF2, 0xF2, 0xF2)
FONT = "Arial"

def P(v): return Emu(int(v * E))

def new_slide(prs, layout, title):
    s = prs.slides.add_slide(layout)
    for ph in list(s.placeholders): ph._element.getparent().remove(ph._element)
    tb = s.shapes.add_textbox(P(56), P(40), P(873), P(30)); tf = tb.text_frame; tf.word_wrap = True
    r = tf.paragraphs[0].add_run(); r.text = title
    r.font.size, r.font.bold, r.font.name, r.font.color.rgb = Pt(22), True, FONT, INK
    return s

def sections(s, items, left, top, width, size=13, max_bottom=492):
    """Stack (label, text) blocks; shrink to 12 pt if they would pass max_bottom."""
    for sz in (size, 12.5, 12):
        boxes, y = [], top
        for label, text in items:
            tb = s.shapes.add_textbox(P(left), P(y), P(width), P(20)); tf = tb.text_frame; tf.word_wrap = True
            tf.margin_left = tf.margin_right = 0; tf.margin_top = tf.margin_bottom = Pt(1)
            p = tf.paragraphs[0]
            if label:
                a = p.add_run(); a.text = label + " "; a.font.bold = True
                a.font.size, a.font.name, a.font.color.rgb = Pt(sz), FONT, RED if label.startswith("Caveat") else INK
            b = p.add_run(); b.text = text; b.font.size, b.font.name, b.font.color.rgb = Pt(sz), FONT, INK
            h = text_h(tb); tb.height = P(h); boxes.append(tb); y += h + 6
        if y <= max_bottom or sz == 12: return y
        for b in boxes: b._element.getparent().remove(b._element)

def style_chart(ch, colours, maxv=100, legend=True, labels_fmt='0'):
    ch.font.size, ch.font.name = Pt(12), FONT
    ch.has_title = False
    ch.has_legend = legend
    if legend:
        ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(12)
    va = ch.value_axis; va.maximum_scale, va.minimum_scale = maxv, 0; va.has_major_gridlines = False
    va.tick_labels.font.size = Pt(12); ch.category_axis.tick_labels.font.size = Pt(12)
    for ser, col in zip(ch.plots[0].series, colours):
        ser.format.fill.solid(); ser.format.fill.fore_color.rgb = col
    pl = ch.plots[0]; pl.has_data_labels = True; dl = pl.data_labels
    dl.font.size = Pt(12); dl.number_format = labels_fmt; dl.number_format_is_linked = False; dl.position = XL_LABEL_POSITION.OUTSIDE_END
    pl.gap_width = 60

def caption(s, text, left, top, width, size=12, colour=INK, bold=False, align=PP_ALIGN.LEFT):
    tb = s.shapes.add_textbox(P(left), P(top), P(width), P(18)); tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = 0
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text; r.font.size, r.font.name, r.font.color.rgb, r.font.bold = Pt(size), FONT, colour, bold
    tb.height = P(text_h(tb)); return tb

import copy
NOTES_SRC = None
def notes(s, text):
    """Give the new slide a notes page shaped like an existing one, then fill it."""
    tree = s.notes_slide.shapes._spTree
    if s.notes_slide.notes_text_frame is None and NOTES_SRC is not None:
        for el in list(tree):
            if not el.tag.endswith(("}nvGrpSpPr", "}grpSpPr")): tree.remove(el)
        for el in NOTES_SRC.notes_slide.shapes._spTree:
            if not el.tag.endswith(("}nvGrpSpPr", "}grpSpPr")): tree.append(copy.deepcopy(el))
    s.notes_slide.notes_text_frame.text = text

F1 = [
 ("Context.", "The model learns on Icentia11k and Pulsewatch but must work on a Garmin watch, where no ECG is worn to check it. Two risks: are beat intervals enough, and does a model built on one device still work on another?"),
 ("Aim.", "Test both risks early, on an easier task (AF in 30-second windows), in 33 people the model never saw, from four device types."),
 ("Measured.", "Ranking (AUROC): do AF windows score higher than other windows? Decision (recall): with a cut-off fixed in advance, how many real AF windows are caught?"),
 ("Found.", "Ranking held on every device (AUROC 0.995 or higher), so beat intervals carry the rhythm. The fixed cut-off did not: it caught 95 to 100% of AF on the watches, but only 45% on MIMIC-III, where AF windows still scored highest but all scores ran lower."),
 ("Why it matters.", "Our daily count adds up per-beat probabilities. A device that shifts the scores shifts the count: this is the Garmin risk."),
 ("Design change.", "Calibrate scores before counting; test device-like losses in RO4a; state the Garmin assumption openly."),
 ("Caveat.", "AF in windows, not daily ectopy counts; most groups had one person with AF."),
]
F2 = [
 ("Context.", "Watches and software usually clean beat intervals with a percent-deviation filter, which deletes any interval far from the recent typical one. Our count needs the early beats: does cleaning delete them?"),
 ("Aim.", "Measure how much of each interval type the filter deletes in 298 Icentia11k patients (about 57.5 h each, every beat labelled), at three strictness levels, and compare patients with and without ESVEA."),
 ("Found.", "At the usual 20% setting it deletes 60.9% of PAC intervals against 8.8% of normal ones, about seven times more. Even the loosest setting (30%) deletes 37.4% against 6.2%. The loss depends on the patient: 78.5% without ESVEA, 60.0% with ESVEA."),
 ("Why it matters.", "Filtering first erases the beats we count, and unevenly, so no single correction restores the count (hypothesis H1)."),
 ("Design change.", "Keep uncertain beats and let the model use the quality flag; test H1 on new patients. 67 of 298 patients reach the ESVEA cut-off, enough for RO4a."),
 ("Caveat.", "ECG intervals, not watch intervals; the normal row includes some AF intervals."),
]
F3_ROWS = [
 ("Filtering loss, 298 Icentia11k patients (F2)", "Keep uncertain beats; the loss rates set up the training simulator", "Test H1 on new patients (set P1); RO1 in full", False),
 ("Cross-device pilot, 33 people (F1)", "Beat intervals carry the rhythm, but a fixed cut-off does not transfer: scores are calibrated and device losses tested", "Develop RO2 on the Icentia11k development set (P2)", False),
 ("Pulsewatch check of beats kept during movement, 8 people", "Not passed: movement loses beats, but how many depends on the beat-detection method; no value is claimed", "RO2 estimates it with several detection methods, before the model is fixed", True),
 ("Icentia11k time-of-day check", "Recordings have no time of day: training uses artificial days; the reference is the hourly rate times 24", "Built into RO2 training", False),
]

def main(src, dst):
    global NOTES_SRC
    prs = Presentation(src)
    layout = prs.slides[-1].slide_layout
    NOTES_SRC = next(sl for sl in prs.slides if sl.has_notes_slide and sl.notes_slide.notes_text_frame is not None)
    # F1
    s = new_slide(prs, layout, "Appendix F1: Preliminary Findings (1) Explained, the Cross-Device Pilot")
    sections(s, F1, 56, 82, 440)
    cd = CategoryChartData(); cd.categories = ["Pulsewatch watch", "Pulsewatch AF-only", "Simband wristband", "MIMIC-III fingertip"]
    cd.add_series("Cut-off 0.393", (100, 97, 100, 45)); cd.add_series("Cut-off 0.505", (95, 88, 92, 15))
    caption(s, "Share of real AF windows caught (%)", 520, 84, 384, 13, INK, True)
    ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, P(516), P(104), P(390), P(270), cd).chart
    style_chart(ch, (RED, GREY))
    caption(s, "Ranking (AUROC), same order: 1.000 · not computed (AF only) · 0.995 · 0.995. Ranking holds everywhere; the fixed cut-off fails on MIMIC-III.", 520, 382, 384, 12, INK)
    notes(s, "Held for questions: plain explanation of Preliminary Findings (1), slide 19. Key point: the model ranks AF correctly on every device, but a cut-off chosen on one device misses AF on another because the scores shift; our count adds up scores, so we calibrate before counting and test device differences in RO4a.")
    # F2
    s = new_slide(prs, layout, "Appendix F2: Preliminary Findings (2) Explained, Filtering Removes Ectopy")
    sections(s, F2, 56, 82, 440)
    caption(s, "Share deleted by the filter (%), by strictness", 520, 84, 384, 13, INK, True)
    cd = CategoryChartData(); cd.categories = ["10% (strict)", "20% (usual)", "30% (loose)"]
    cd.add_series("Interval ending at a PAC", (81.5, 60.9, 37.4)); cd.add_series("Normal to normal", (20.1, 8.8, 6.2))
    ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, P(516), P(104), P(390), P(205), cd).chart
    style_chart(ch, (RED, GREY), labels_fmt='0.0')
    caption(s, "PAC intervals deleted at 20%, by patient group (%)", 520, 318, 384, 13, INK, True)
    cd = CategoryChartData(); cd.categories = ["Without ESVEA", "With ESVEA"]; cd.add_series("PAC intervals deleted", (78.5, 60.0))
    ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, P(516), P(338), P(390), P(120), cd).chart
    style_chart(ch, (RED,), legend=False, labels_fmt='0.0')
    notes(s, "Held for questions: plain explanation of Preliminary Findings (2), slide 20. Key point: the standard filter deletes about seven times more PAC intervals than normal ones, and unevenly across patients, so the count cannot be corrected afterwards; that is why the model keeps uncertain beats.")
    # F3
    s = new_slide(prs, layout, "Appendix F3: Preliminary Findings (3) Explained, From Results to Design")
    caption(s, "Each early result changed the design. Read each row from left to right.", 56, 80, 848, 13, INK)
    xs, w, gap = (56, 346, 636), 268, 22
    for x, head in zip(xs, ("What we did", "What it decided", "What happens next")):
        caption(s, head, x, 104, w, 13, INK, True)
    y = 126
    for done, decided, nxt, fail in F3_ROWS:
        texts = (done, decided, nxt); hs = []
        boxes = []
        for x, t in zip(xs, texts):
            bx = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, P(x), P(y), P(w), P(40))
            bx.adjustments[0] = 0.12
            bx.fill.solid(); bx.fill.fore_color.rgb = LIGHT
            bx.line.color.rgb = RED if (fail and x == xs[1]) else GREY; bx.line.width = Pt(1.5 if (fail and x == xs[1]) else 0.75)
            tf = bx.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf.margin_left = tf.margin_right = Pt(6); tf.margin_top = tf.margin_bottom = Pt(4)
            p = tf.paragraphs[0]; p.alignment = PP_ALIGN.LEFT
            r = p.add_run(); r.text = t; r.font.size, r.font.name = Pt(12.5), FONT
            r.font.color.rgb = RED if (fail and x == xs[1]) else INK; r.font.bold = bool(fail and x == xs[1])
            hs.append(text_h(bx) + 2); boxes.append(bx)
        h = max(hs + [40])
        for bx in boxes: bx.height = P(h)
        for x in xs[:2]:
            ar = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, P(x + w + 3), P(y + h / 2 - 7), P(gap - 6), P(14))
            ar.fill.solid(); ar.fill.fore_color.rgb = GREY; ar.line.fill.background()
        y += h + 10
    caption(s, "Gates, to keep the final test fair: the analysis code must first reproduce Tables 4.2 and 4.3; M3, the RO1 paper is submitted; M4, the model is fixed, and only then are the kept-aside patients (P3) used for RO4a.", 56, y + 6, 848, 13, INK)
    notes(s, "Held for questions: plain explanation of Preliminary Findings (3), slide 21. Key point: every early result changed the design, and the one check that did not pass is stated openly and handled in RO2.")
    # divider
    for sl in prs.slides:
        for sh in sl.shapes:
            if sh.has_text_frame and "E · Implementation plan and readiness" in sh.text_frame.text:
                runs = [r for p in sh.text_frame.paragraphs for r in p.runs]
                runs[-1].text = runs[-1].text + "   F · Preliminary findings explained"
                sh.height = P(text_h(sh))
    prs.save(dst)
    print("slides:", len(prs.slides))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
