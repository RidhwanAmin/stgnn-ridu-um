"""Raise every text run below 12 pt to 12 pt and keep the slide clear.

Text boxes that grow get a new height from font metrics; shapes below that
overlap them move down. The reference slides are re-stacked. If a slide
then runs past the footer line (or its original bottom), gaps between the
boxes below are tightened, then a picture above is scaled down.
Usage: python min_fonts.py IN.pptx OUT.pptx
"""
import sys
from pptx import Presentation
from pptx.util import Pt, Emu
from table_fonts import text_h, is_pn, content_bottom, E

MIN = 12.0
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"

def eff_size(run, para, tf):
    if run.font.size: return run.font.size.pt
    if para.font.size: return para.font.size.pt
    lst = tf._txBody.find(A + "lstStyle")
    if lst is not None:
        d = lst.find(f"{A}lvl1pPr/{A}defRPr")
        if d is not None and d.get("sz"): return int(d.get("sz")) / 100
    return 18.0

def frames(shapes):
    for sh in shapes:
        if sh.shape_type == 6: yield from frames(sh.shapes)
        if sh.has_text_frame: yield sh, sh.text_frame
        if getattr(sh, "has_table", False) and sh.has_table:
            for r in sh.table.rows:
                for c in r.cells: yield None, c.text_frame

def overlaps_x(a, b): return a.left < b.left + b.width and b.left < a.left + a.width

def main(src, dst):
    prs = Presentation(src); H = prs.slide_height; W = prs.slide_width
    LIMIT = H / E - 50
    for i, slide in enumerate(prs.slides, 1):
        orig = content_bottom(slide, H); grown = []
        for sh, tf in list(frames(slide.shapes)):
            hit = False
            for p in tf.paragraphs:
                for r in p.runs:
                    if r.text.strip() and eff_size(r, p, tf) < MIN - 0.01:
                        r.font.size = Pt(MIN); hit = True
            if hit and sh is not None: grown.append(sh)
        if not grown: continue
        steps = []
        refs = [s for s in slide.shapes if s.has_text_frame and not is_pn(s, H) and s.top > 70 * E and s.width > W * 0.8]
        is_ref = len(refs) >= 8 and all(s in grown for s in refs)
        if is_ref:
            y = min(s.top for s in refs) / E
            for s in sorted(refs, key=lambda s: s.top):
                h = text_h(s); s.top = Emu(int(y * E)); s.height = Emu(int(h * E)); y += h + 3
            steps.append("references re-stacked")
        else:
            for sh in sorted(grown, key=lambda s: s.top):
                need = text_h(sh) * E
                if need > sh.height:
                    old_bottom = sh.top + sh.height; delta = int(need - sh.height)
                    sh.height = Emu(int(need))
                    for o in slide.shapes:
                        if o is sh or is_pn(o, H): continue
                        if o.top >= old_bottom - 2 * E and overlaps_x(o, sh): o.top = o.top + delta
        limit = max(LIMIT, orig)
        if content_bottom(slide, H) > limit + 0.5:
            first = min(grown, key=lambda s: s.top)
            below = sorted([s for s in slide.shapes if s.top >= first.top and s.has_text_frame and not is_pn(s, H) and s.text_frame.text.strip()], key=lambda s: s.top)
            y = below[0].top / E
            for s in below:
                h = text_h(s); s.top = Emu(int(y * E)); s.height = Emu(int(h * E)); y += h + 4
            steps.append("gaps tightened")
        if content_bottom(slide, H) > limit + 0.5:
            pics = [s for s in slide.shapes if s.shape_type == 13]
            if pics:
                pic = max(pics, key=lambda s: s.height); over = content_bottom(slide, H) - limit + 2
                r = (pic.height / E - over) / (pic.height / E); oldb = pic.top + pic.height
                pic.width = Emu(int(pic.width * r)); pic.height = Emu(int(pic.height * r)); pic.left = Emu(int((W - pic.width) / 2))
                for o in slide.shapes:
                    if o is not pic and not is_pn(o, H) and o.top >= oldb - 2 * E: o.top = o.top - Emu(int(over * E))
                steps.append("picture scaled")
        fin = content_bottom(slide, H)
        print(f"slide {i:>2}: {len(grown)} box(es) raised to 12 pt; bottom {orig:.0f} -> {fin:.0f} pt "
              f"{'OK' if fin <= limit + 0.5 else 'STILL OVER'} {', '.join(steps)}")
    prs.save(dst)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
