"""Build a stepped deck: one copy of each main slide per script step, each copy
highlighting only that step's phrases, with the step's script text as notes.
Also writes the script with '@ (click) Point to:' cues at each step.

Usage: python step_slides.py IN.pptx OUT.pptx
Reads steps.json and script.txt (without cues); rewrites script.txt with cues.
"""
import copy, json, re, sys
from pptx import Presentation
from highlight_pptx import highlight_paragraph, text_frames

RNS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"

def clean(t):
    return re.sub(r"\s+", " ", t.replace("**", "").replace("[[", "").replace("]]", "")).strip()

def split_script(script, steps):
    """Insert cues; return new script text and {slide: [notes per step]}."""
    blocks = re.split(r"\n(?=## )", script)
    out, notes = [], {}
    for b in blocks:
        head, _, body = b.partition("\n")
        n = head.split("|")[0].replace("##", "").strip()
        time = head.split("|")[2].strip()
        spoken = "\n".join(l for l in body.split("\n") if not l.startswith(("?", "CLOCK")))
        extras = [l for l in body.split("\n") if l.startswith(("?", "CLOCK"))]
        if n not in steps:
            out.append(b)
            notes[n] = [f"About {time}. " + clean(" ".join(l for l in spoken.split("\n") if l.strip()))
                        + "".join(" " + clean(l[1:]) for l in extras if l.startswith("?"))]
            continue
        text, pos, cuts = spoken.strip("\n"), 0, []
        for anchor, phrases in steps[n]:
            i = text.find(anchor, pos)
            assert i >= 0, (n, anchor)
            cuts.append(i); pos = i + len(anchor)
        assert cuts[0] == 0, (n, "first anchor must start the slide text")
        segs = [text[a:b] for a, b in zip(cuts, cuts[1:] + [len(text)])]
        lines = []
        for (anchor, phrases), seg in zip(steps[n], segs):
            lines.append("@ (click) Point to: " + " + ".join(phrases))
            lines.append(seg.strip())
        # paragraphs: keep original blank-line breaks inside segments
        new_body = "\n".join(l for l in lines)
        new_body = re.sub(r"\n{2,}", "\n\n", new_body)
        tail = "\n".join(extras)
        out.append(head + "\n" + new_body + ("\n" + tail if tail else "") + "\n")
        q = [clean(l[1:]) for l in extras if l.startswith("?")]
        ns = [clean(s) for s in segs]
        ns[0] = f"About {time} for this slide. " + ns[0]
        if q:
            ns[-1] += " (" + "; ".join(q) + ")"
        notes[n] = ns
    return "\n".join(out), notes

def duplicate_after(prs, slide):
    """Copy a slide (shapes, background, picture links) to just after itself."""
    new = prs.slides.add_slide(slide.slide_layout)
    for shp in list(new.shapes):
        shp._element.getparent().remove(shp._element)
    rmap = {}
    for rId, rel in slide.part.rels.items():
        if rel.reltype.endswith(("/notesSlide", "/slideLayout")):
            continue
        if rel.is_external:
            rmap[rId] = new.part.relate_to(rel.target_ref, rel.reltype, is_external=True)
        else:
            rmap[rId] = new.part.relate_to(rel._target, rel.reltype)
    src_csld = slide._element.cSld
    new_csld = new._element.cSld
    bg = src_csld.find("{http://schemas.openxmlformats.org/presentationml/2006/main}bg")
    if bg is not None:
        new_csld.insert(0, copy.deepcopy(bg))
    tree = new.shapes._spTree
    for el in slide.shapes._spTree:
        if el.tag.endswith(("}nvGrpSpPr", "}grpSpPr")):
            continue
        tree.append(copy.deepcopy(el))
    for el in new._element.iter():
        for attr in ("embed", "link", "id"):
            k = f"{{{RNS}}}{attr}"
            if el.get(k) in rmap:
                el.set(k, rmap[el.get(k)])
    # give the copy a notes page shaped like the source's (body placeholder included)
    if slide.has_notes_slide:
        src_tree = slide.notes_slide.shapes._spTree
        dst_tree = new.notes_slide.shapes._spTree
        for el in list(dst_tree):
            if not el.tag.endswith(("}nvGrpSpPr", "}grpSpPr")):
                dst_tree.remove(el)
        for el in src_tree:
            if not el.tag.endswith(("}nvGrpSpPr", "}grpSpPr")):
                dst_tree.append(copy.deepcopy(el))
    lst = prs.slides._sldIdLst
    ids = list(lst)
    new_id = ids[-1]
    src_idx = [s.slide_id for s in prs.slides].index(slide.slide_id)
    lst.remove(new_id)
    lst.insert(src_idx + 1, new_id)
    return new

def highlight(slide, phrases, n, k):
    for ph in phrases:
        hit = 0
        for tf in text_frames(slide.shapes):
            for p in tf.paragraphs:
                if not hit:
                    hit = highlight_paragraph(p._p, ph)
        if not hit:
            raise SystemExit(f"slide {n} step {k}: phrase not found: {ph}")

def main(src, dst):
    steps = json.load(open("steps.json", encoding="utf8"))
    script = open("script.txt", encoding="utf8").read()
    assert "@ " not in script, "script.txt already has cues; strip them first"
    new_script, notes = split_script(script, steps)
    prs = Presentation(src)
    originals = list(prs.slides)
    for n in map(str, range(1, 25)):
        base = originals[int(n) - 1]
        if n not in steps:
            base.notes_slide.notes_text_frame.text = notes[n][0]
            continue
        pristine = base
        copies = [base]
        for _ in steps[n][1:]:
            copies.append(duplicate_after(prs, copies[-1] if False else pristine))
        # duplicate_after inserts right after the pristine slide, so reverse to keep order
        copies = [base] + list(reversed(copies[1:]))
        for k, (sl, (anchor, phrases), note) in enumerate(zip(copies, steps[n], notes[n]), 1):
            highlight(sl, phrases, n, k)
            sl.notes_slide.notes_text_frame.text = f"Step {k} of {len(steps[n])}. " + note
    prs.save(dst)
    open("script.txt", "w", encoding="utf8").write(new_script)
    print("slides:", len(prs.slides), "saved", dst)

if __name__ == "__main__":
    main(*sys.argv[1:3])
