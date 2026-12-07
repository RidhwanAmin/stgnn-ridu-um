"""Bold and yellow-highlight given phrases on given slides of a .pptx.

Usage: python highlight_pptx.py IN.pptx OUT.pptx phrases.json
Runs are split at phrase boundaries; each piece keeps its original formatting.
Fails if any phrase is not found on its slide.
"""
import copy, json, sys
from lxml import etree
from pptx import Presentation

A = "http://schemas.openxmlformats.org/drawingml/2006/main"
q = lambda t: f"{{{A}}}{t}"

def text_frames(shapes):
    for sh in shapes:
        if sh.shape_type == 6:
            yield from text_frames(sh.shapes)
        if sh.has_text_frame:
            yield sh.text_frame
        if getattr(sh, "has_table", False) and sh.has_table:
            for r in sh.table.rows:
                for c in r.cells:
                    yield c.text_frame

def mark(rpr):
    rpr.set("b", "1")
    for h in rpr.findall(q("highlight")):
        rpr.remove(h)
    hl = etree.SubElement(rpr, q("highlight"))
    etree.SubElement(hl, q("srgbClr")).set("val", "FFFF00")
    # schema order: highlight must come after fill elements and before latin/ea/cs etc.
    order = ["ln", "noFill", "solidFill", "gradFill", "blipFill", "pattFill", "grpFill",
             "effectLst", "effectDag", "highlight", "uLnTx", "uLn", "uFillTx", "uFill",
             "latin", "ea", "cs", "sym", "hlinkClick", "hlinkMouseOver", "rtl", "extLst"]
    kids = sorted(list(rpr), key=lambda e: order.index(etree.QName(e).localname) if etree.QName(e).localname in order else 99)
    for k in kids:
        rpr.remove(k)
    for k in kids:
        rpr.append(k)

def highlight_paragraph(p_el, phrase):
    runs = p_el.findall(q("r"))
    texts = [r.find(q("t")).text or "" for r in runs]
    full = "".join(texts)
    start = full.find(phrase)
    if start < 0:
        return 0
    end = start + len(phrase)
    pos = 0
    for r, t in zip(runs, texts):
        a, b = pos, pos + len(t)
        pos = b
        if b <= start or a >= end or not t:
            continue
        cuts = sorted({a, max(a, start), min(b, end), b})
        pieces = [(cuts[i], cuts[i + 1]) for i in range(len(cuts) - 1) if cuts[i] < cuts[i + 1]]
        parent = r.getparent()
        idx = parent.index(r)
        new = []
        for s, e in pieces:
            nr = copy.deepcopy(r)
            nr.find(q("t")).text = t[s - a:e - a]
            rpr = nr.find(q("rPr"))
            if rpr is None:
                rpr = etree.Element(q("rPr"))
                nr.insert(0, rpr)
            if s >= start and e <= end:
                mark(rpr)
            new.append(nr)
        parent.remove(r)
        for k, nr in enumerate(new):
            parent.insert(idx + k, nr)
    return 1

def main(src, dst, jpath):
    prs = Presentation(src)
    spec = json.load(open(jpath, encoding="utf8"))
    before = [[tf.text for tf in text_frames(s.shapes)] for s in prs.slides]
    missing = []
    for num, phrases in spec.items():
        slide = prs.slides[int(num) - 1]
        for ph in phrases:
            hits = 0
            for tf in text_frames(slide.shapes):
                for p in tf.paragraphs:
                    if hits == 0:
                        hits += highlight_paragraph(p._p, ph)
            print(f"slide {num:>2}  {'ok ' if hits else 'MISSING'}  {ph}")
            if not hits:
                missing.append((num, ph))
    after = [[tf.text for tf in text_frames(s.shapes)] for s in prs.slides]
    assert before == after, "slide text changed"
    if missing:
        sys.exit(f"{len(missing)} phrase(s) not found")
    prs.save(dst)
    print("saved", dst)

if __name__ == "__main__":
    main(*sys.argv[1:4])
