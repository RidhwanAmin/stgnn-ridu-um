"""Raise every table font below 14 pt to 14 pt and keep each slide's layout clear.

For every table that changes:
  1. row heights are re-estimated from Arial-compatible metrics (Liberation Sans);
  2. the table's own border lines (zero-width/zero-height shapes on its edges) follow it;
  3. shapes below the table move down by the growth (the page number stays put).
If the slide then runs past the footer line, in order until it fits:
  a. tighter cell margins (top/bottom 2 pt, left/right 3 pt);
  b. table widened to the full content width;
  c. table moved up to just under the shape above it;
  d. text boxes below the table set to at most 14 pt and trimmed to their text;
  e. a picture above the table scaled down (aspect kept).
Usage: python table_fonts.py IN.pptx OUT.pptx
"""
import sys
from PIL import ImageFont
from pptx import Presentation
from pptx.util import Pt, Emu

MIN_PT, LINE, E = 14.0, 1.17, 12700
F = {b: f"/usr/share/fonts/truetype/liberation/LiberationSans-{'Bold' if b else 'Regular'}.ttf" for b in (False, True)}
_c = {}
def fnt(size, bold):
    k = (round(size * 4), bold)
    if k not in _c:
        _c[k] = ImageFont.truetype(F[bold], int(round(size * 4)))
    return _c[k]

def para_h(p, width):
    runs = [r for r in p.runs if r.text]
    if not runs:
        size = MIN_PT
        return size * LINE
    size = max((r.font.size.pt if r.font.size else 18) for r in runs)
    bold = sum(len(r.text) for r in runs if r.font.bold) * 2 > sum(len(r.text) for r in runs)
    f = fnt(size, bold); lines, cur = 1, ""
    for w in "".join(r.text for r in runs).split(" "):
        t = (cur + " " + w).strip()
        if f.getlength(t) / 4 <= width or not cur: cur = t
        else: lines += 1; cur = w
    return lines * size * LINE

def margins(cell):
    tc = cell._tc.get_or_add_tcPr()
    return [int(tc.get(k, d)) / E for k, d in (("marL", 91440), ("marR", 91440), ("marT", 45720), ("marB", 45720))]

def table_h(tb):
    ws = [c.width / E for c in tb.table.columns]; tot = 0; rows = []
    for row in tb.table.rows:
        need = 0
        for c, w in zip(row.cells, ws):
            ml, mr, mt, mb = margins(c)
            need = max(need, sum(para_h(p, w - ml - mr) for p in c.text_frame.paragraphs) + mt + mb)
        rows.append(need); tot += need
    return tot, rows

def apply_rows(tb, rows):
    for row, h in zip(tb.table.rows, rows):
        row.height = Emu(int(round(h * E)))
    tb.height = Emu(int(round(sum(rows) * E)))

def text_h(sh):
    if not sh.has_text_frame: return sh.height / E
    tf = sh.text_frame
    w = sh.width / E - (tf.margin_left + tf.margin_right) / E
    return sum(para_h(p, w) for p in tf.paragraphs) + (tf.margin_top + tf.margin_bottom) / E

def is_pn(sh, H): return sh.has_text_frame and sh.text_frame.text.strip().isdigit() and sh.top > H * 0.85
def is_line(sh): return sh.width < 2 * E or sh.height < 2 * E

def content_bottom(slide, H):
    b = 0
    for sh in slide.shapes:
        if is_pn(sh, H): continue
        h = text_h(sh) if sh.has_text_frame and sh.text_frame.text.strip() else sh.height / E
        b = max(b, sh.top / E + h)
    return b

def main(src, dst):
    prs = Presentation(src); H = prs.slide_height; W = prs.slide_width / E
    LIMIT = H / E - 50
    for i, slide in enumerate(prs.slides, 1):
        tables = [s for s in slide.shapes if getattr(s, "has_table", False) and s.has_table]
        touched = []
        orig_bottom = content_bottom(slide, H)
        for tb in sorted(tables, key=lambda s: s.top):
            small = [r for row in tb.table.rows for c in row.cells for p in c.text_frame.paragraphs for r in p.runs
                     if r.font.size is None or r.font.size.pt < MIN_PT - 0.01]
            if not small: continue
            for r in small: r.font.size = Pt(MIN_PT)
            touched.append(tb)
        if not touched: continue
        limit = max(LIMIT, orig_bottom)
        def relayout(tb, old_top, old_bottom, old_left, old_w):
            _, rows = table_h(tb); apply_rows(tb, rows)
            nb = tb.top + tb.height; delta = nb - old_bottom
            for sh in slide.shapes:
                if sh is tb or is_pn(sh, H): continue
                if is_line(sh) and sh.height < 2 * E and sh.width > 0.8 * old_w and abs(sh.left - old_left) < 4 * E \
                        and old_top < sh.top <= old_bottom + 5 * E:                              # bottom border
                    sh.top = tb.top + tb.height; sh.left = tb.left; sh.width = tb.width
                elif is_line(sh) and abs(sh.top - old_top) < 3 * E and sh.height > 2 * E:   # vertical border
                    sh.top = tb.top; sh.height = tb.height
                    if abs(sh.left - (old_left + old_w)) < 3 * E: sh.left = tb.left + tb.width
                    elif abs(sh.left - old_left) < 3 * E: sh.left = tb.left
                elif sh.top >= old_bottom - 5 * E:
                    sh.top = sh.top + delta
                    if is_line(sh) and sh.width > 2 * E and abs(sh.left - old_left) < 3 * E:
                        sh.left = tb.left; sh.width = tb.width
        steps = []
        for tb in touched:
            ot, ob, ol, ow = tb.top, tb.top + tb.height, tb.left, tb.width
            relayout(tb, ot, ob, ol, ow)
        bottom = content_bottom(slide, H)
        tb = touched[-1]
        def fits(): return content_bottom(slide, H) <= limit + 0.5
        if not fits():
            ot, ob, ol, ow = tb.top, tb.top + tb.height, tb.left, tb.width
            for row in tb.table.rows:
                for c in row.cells:
                    tc = c._tc.get_or_add_tcPr()
                    tc.set("marT", str(2 * E)); tc.set("marB", str(2 * E)); tc.set("marL", str(3 * E)); tc.set("marR", str(3 * E))
            relayout(tb, ot, ob, ol, ow); steps.append("margins")
        if not fits() and tb.width / E < W - 80 and len(touched) == 1 and tb.width / E > W * 0.7:
            ot, ob, ol, ow = tb.top, tb.top + tb.height, tb.left, tb.width
            new_w = W - 72; scale = new_w / (tb.width / E)
            for col in tb.table.columns: col.width = Emu(int(col.width * scale))
            tb.left = Emu(36 * E); tb.width = Emu(int(new_w * E))
            relayout(tb, ot, ob, ol, ow); steps.append("wider")
        if not fits():
            above = [s for s in slide.shapes if s is not tb and not is_line(s) and s.top + s.height <= tb.top + 2 * E]
            if above:
                target = max(s.top / E + (text_h(s) if s.has_text_frame and s.text_frame.text.strip() else s.height / E) for s in above) + 6
                if target * E < tb.top - 2 * E:
                    ot, ob, ol, ow = tb.top, tb.top + tb.height, tb.left, tb.width
                    shift = tb.top - int(target * E)
                    tb.top = Emu(int(target * E))
                    for sh in slide.shapes:
                        if sh is tb or is_pn(sh, H): continue
                        if is_line(sh) and abs(sh.top - ot) < 3 * E and sh.height > 2 * E: sh.top = tb.top
                        elif sh.top >= ob - 5 * E: sh.top = sh.top - shift
                    steps.append("moved up")
        if not fits():
            below = [s for s in slide.shapes if s.top >= tb.top + tb.height - 2 * E and s.has_text_frame and not is_pn(s, H) and s.text_frame.text.strip()]
            y = tb.top / E + tb.height / E + 8
            for s in sorted(below, key=lambda s: s.top):
                for p in s.text_frame.paragraphs:
                    for r in p.runs:
                        if r.font.size and r.font.size.pt > MIN_PT: r.font.size = Pt(MIN_PT)
                h = text_h(s); s.top = Emu(int(y * E)); s.height = Emu(int(h * E)); y += h + 4
            steps.append("text below 14 pt")
        if not fits():
            pics = [s for s in slide.shapes if s.shape_type == 13 and s.top + s.height <= tb.top + 2 * E]
            if pics:
                pic = pics[0]; over = content_bottom(slide, H) - limit
                newh = pic.height / E - over - 2; ratio = newh / (pic.height / E)
                oldw = pic.width; pic.height = Emu(int(newh * E)); pic.width = Emu(int(oldw * ratio))
                pic.left = Emu(int((prs.slide_width - pic.width) / 2))
                for sh in slide.shapes:
                    if sh is pic or is_pn(sh, H): continue
                    if sh.top >= pic.top + pic.height - 2 * E or sh.top > pic.top + 5 * E:
                        sh.top = sh.top - Emu(int((over + 2) * E))
                steps.append("picture scaled")
        if content_bottom(slide, H) > max(LIMIT, orig_bottom) - 0.5 and content_bottom(slide, H) > LIMIT + 0.5:
            pn = [s for s in slide.shapes if is_pn(s, H)]
            if pn:
                pnl = min(s.left for s in pn)
                for s in slide.shapes:
                    if s is tb or is_pn(s, H) or not s.has_text_frame or not s.text_frame.text.strip(): continue
                    if s.top >= tb.top + tb.height - 2 * E and s.left + s.width > pnl:
                        s.width = Emu(int(pnl - s.left - 6 * E)); s.height = Emu(int(text_h(s) * E))
            over = content_bottom(slide, H) - LIMIT
            if over > 0.5:
                top_min = min(s.top for s in slide.shapes if not is_pn(s, H)) / E
                up = min(over, max(0, top_min - 22))
                for s in slide.shapes:
                    if not is_pn(s, H): s.top = Emu(int(s.top - up * E))
                steps.append(f"narrowed text by page number; content up {up:.0f} pt")
        final = content_bottom(slide, H)
        print(f"slide {i:>2}: bottom {orig_bottom:5.0f} -> {final:5.0f} pt (limit {limit:.0f}) {'OK ' if final <= LIMIT + 0.5 else ('within original' if final <= limit + 0.5 else 'STILL OVER')} {', '.join(steps)}")
    prs.save(dst)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
