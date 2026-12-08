const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, AlignmentType, Footer, PageNumber,
  BorderStyle, TabStopType, PageBreak, ShadingType,
} = require("docx");

const FONT = "Arial";
const pt = (n) => n * 2; // docx sizes are half-points
const IN = process.argv[2] || "script.txt";
const OUT = process.argv[3] || "../Proposal_Defence_Script_20min.docx";
const TITLE = process.argv[4] || "Proposal Defence: Presentation Script";
const SUB = process.argv[5] || "about 20 minutes";
const src = fs.readFileSync(IN, "utf8");

function runs(text, base = {}) {
  const out = [];
  const re = /(\*\*[^*]+\*\*|\[\[[^\]]+\]\])/g;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), font: FONT, ...base }));
    if (m[0].startsWith("[[")) out.push(new TextRun({ text: m[0].slice(2, -2), font: FONT, ...base, color: "666666" }));
    else out.push(new TextRun({ text: m[0].slice(2, -2), bold: true, font: FONT, ...base }));
    last = m.index + m[0].length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), font: FONT, ...base }));
  return out;
}

const children = [];
// Cover
children.push(new Paragraph({ spacing: { after: 240 }, children: [new TextRun({ text: TITLE, bold: true, size: pt(24), font: FONT })] }));
children.push(new Paragraph({ spacing: { after: 120 }, children: [new TextRun({ text: "Estimating Atrial Ectopy Burden from Smartwatch Beat Intervals", size: pt(16), font: FONT })] }));
children.push(new Paragraph({ spacing: { after: 360 }, children: [new TextRun({ text: `Ridhwan Amin Azhari Bin Zabidi · ${SUB} · 24 slides`, size: pt(14), color: "555555", font: FONT })] }));
children.push(new Paragraph({ spacing: { after: 120 }, children: [new TextRun({ text: "How to use", bold: true, size: pt(16), font: FONT })] }));
for (const l of [
  "Read the normal text aloud. Bold marks the number or message to stress.",
  "Yellow lines (Point to: ...) name the highlighted part of the slide to gesture at before you say the next paragraph. Do not read them out.",
  "Grey words explain a clinical or technical term the first time it is used. Say them for a general panel; drop them if the panel is clinical.",
  "Grey italic lines starting \"If asked\" are for questions only. Do not read them out.",
  "The clock lines show where you should be. If you are behind, shorten the literature slides (7 to 10).",
]) children.push(new Paragraph({ bullet: { level: 0 }, spacing: { after: 120, line: 360 }, children: runs(l, { size: pt(14) }) }));

const blocks = src.split(/\n(?=## )/);
for (const b of blocks) {
  const lines = b.split("\n");
  const [num, title, time] = lines[0].replace(/^## /, "").split("|").map((s) => s.trim());
  children.push(new Paragraph({
    pageBreakBefore: num === "1",
    keepNext: true, keepLines: true,
    spacing: { before: 360, after: 160 },
    border: { top: { style: BorderStyle.SINGLE, size: 6, color: "BBBBBB", space: 8 } },
    tabStops: [{ type: TabStopType.RIGHT, position: 9026 }],
    children: [
      new TextRun({ text: `Slide ${num}: ${title}`, bold: true, size: pt(18), font: FONT }),
      new TextRun({ text: `\t${time}`, size: pt(14), color: "777777", font: FONT }),
    ],
  }));
  const body = lines.slice(1).filter((l) => l.trim() !== "");
  body.forEach((l, i) => {
    const lastLine = i === body.length - 1;
    if (l.startsWith("@ ")) {
      children.push(new Paragraph({ keepNext: true, keepLines: true, spacing: { before: 60, after: 100 },
        shading: { type: ShadingType.CLEAR, color: "auto", fill: "FFF59D" },
        children: [new TextRun({ text: l.slice(2), bold: true, size: pt(13), font: FONT, color: "333333" })] }));
    } else if (l.startsWith("? ")) {
      children.push(new Paragraph({ keepLines: true, spacing: { after: 200, line: 300 }, indent: { left: 360 },
        children: runs(l.slice(2), { size: pt(13), italics: true, color: "777777" }) }));
    } else if (l.startsWith("CLOCK |")) {
      children.push(new Paragraph({ keepLines: true, alignment: AlignmentType.RIGHT, spacing: { before: 120, after: 200 },
        children: [new TextRun({ text: l.split("|")[1].trim(), bold: true, size: pt(14), color: "9B1C1C", font: FONT })] }));
    } else {
      children.push(new Paragraph({ keepLines: true, keepNext: !lastLine, spacing: { after: 200, line: 360 },
        children: runs(l, { size: pt(16) }) }));
    }
  });
}

const doc = new Document({
  styles: { default: { document: { run: { font: FONT } } } },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1418, bottom: 1418, left: 1418, right: 1418 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.RIGHT,
      children: [new TextRun({ children: ["Page ", PageNumber.CURRENT], size: pt(11), color: "777777", font: FONT })] })] }) },
    children,
  }],
});
Packer.toBuffer(doc).then((b) => { fs.writeFileSync(OUT, b); console.log("written"); });
