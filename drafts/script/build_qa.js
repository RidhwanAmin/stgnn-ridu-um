const fs = require("fs");
const { Document, Packer, Paragraph, TextRun, AlignmentType, Footer, PageNumber, BorderStyle } = require("docx");
const FONT = "Arial", pt = (n) => n * 2;
function runs(text, base = {}) {
  const out = []; const re = /(\*\*[^*]+\*\*)/g; let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), font: FONT, ...base }));
    out.push(new TextRun({ text: m[0].slice(2, -2), bold: true, font: FONT, ...base }));
    last = m.index + m[0].length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), font: FONT, ...base }));
  return out;
}
const lines = fs.readFileSync("qa.txt", "utf8").split("\n");
const c = [];
c.push(new Paragraph({ spacing: { after: 240 }, children: [new TextRun({ text: "Proposal Defence: Likely Questions and Answers", bold: true, size: pt(24), font: FONT })] }));
c.push(new Paragraph({ spacing: { after: 360 }, children: [new TextRun({ text: "About 10 minutes of questions · 21 questions in four tiers · answers 30 to 50 seconds", size: pt(14), color: "555555", font: FONT })] }));
c.push(new Paragraph({ spacing: { after: 200, line: 360 }, children: runs("Prepare **Tier 1** first: these five are almost certain. Bold marks the sentence to say first. Grey lines name the slide to open; they are not read aloud.", { size: pt(14) }) }));
let firstTier = true, inItem = false;
lines.forEach((l, i) => {
  if (!l.trim()) return;
  const next = (lines.slice(i + 1).find((x) => x.trim()) || "");
  if (l.startsWith("# ")) {
    c.push(new Paragraph({ pageBreakBefore: true, spacing: { after: 240 },
      children: [new TextRun({ text: l.slice(2), bold: true, size: pt(22), color: "9B1C1C", font: FONT })] }));
  } else if (l.startsWith("## ")) {
    const t = l.slice(3).replace(/^(\d+) \| /, "Q$1. ");
    c.push(new Paragraph({ keepNext: true, keepLines: true, spacing: { before: 320, after: 160 },
      border: { top: { style: BorderStyle.SINGLE, size: 6, color: "BBBBBB", space: 8 } },
      children: [new TextRun({ text: t, bold: true, size: pt(18), font: FONT })] }));
  } else if (l.startsWith("> ")) {
    c.push(new Paragraph({ keepLines: true, keepNext: next.startsWith("> "), spacing: { after: 160, line: 300 }, indent: { left: 360 },
      children: runs(l.slice(2), { size: pt(13), italics: true, color: "777777" }) }));
  } else {
    c.push(new Paragraph({ keepLines: true, keepNext: next.startsWith("> "), spacing: { after: 200, line: 360 }, children: runs(l, { size: pt(16) }) }));
  }
});
const doc = new Document({ styles: { default: { document: { run: { font: FONT } } } },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1418, bottom: 1418, left: 1418, right: 1418 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.RIGHT,
      children: [new TextRun({ children: ["Page ", PageNumber.CURRENT], size: pt(11), color: "777777", font: FONT })] })] }) },
    children: c }] });
Packer.toBuffer(doc).then((b) => { fs.writeFileSync("../Proposal_Defence_QA_10min.docx", b); console.log("written"); });
