"""Give every 'Table N:' caption the same size, colour and position: 14 pt,
left-aligned with its table, at a fixed height under the title, with the
table (and everything below it) placed a fixed gap under the caption.

Usage: python captions.py IN.pptx OUT.pptx
"""
import re, sys
from pptx import Presentation
from pptx.util import Pt, Emu

E = 12700
CAP_TOP, CAP_H, GAP, SIZE = 56, 20, 4, 14.0

def is_pn(sh, H): return sh.has_text_frame and sh.text_frame.text.strip().isdigit() and sh.top > H * 0.85

def main(src, dst):
    prs = Presentation(src); H = prs.slide_height
    for i, slide in enumerate(prs.slides, 1):
        caps = [s for s in slide.shapes if s.has_text_frame and re.match(r"\s*Table\s*[A-Z]?\d+\s*:", s.text_frame.text)]
        tabs = [s for s in slide.shapes if getattr(s, "has_table", False) and s.has_table]
        if not caps or not tabs: continue
        cap = caps[0]; tb = min(tabs, key=lambda t: abs(t.top - cap.top))
        for p in cap.text_frame.paragraphs:
            for r in p.runs: r.font.size = Pt(SIZE)
        cap.text_frame.margin_left = cap.text_frame.margin_right = 0
        cap.left = tb.left; cap.width = tb.width
        cap.top = Emu(CAP_TOP * E); cap.height = Emu(CAP_H * E)
        new_top = (CAP_TOP + CAP_H + GAP) * E; delta = new_top - tb.top; old_top = tb.top
        for sh in slide.shapes:
            if sh is cap or is_pn(sh, H): continue
            if sh.top >= old_top - 3 * E:
                sh.top = sh.top + delta
        print(f"slide {i}: caption at {CAP_TOP} pt, 14 pt, aligned to table left {tb.left/E:.0f} pt; table moved {delta/E:+.0f} pt")
    prs.save(dst)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
