# -*- coding: utf-8 -*-
import re, sys, io
from docx import Document

path = r"C:\Users\SuperCowHorse\Documents\高代\映射讲义_单射满射与一一映射.docx"
doc = Document(path)
out = io.StringIO()

def emit(*args):
    print(*args, file=out)

emit("paragraphs:", len(doc.paragraphs))
emit("tables:", len(doc.tables))
emit("sections:", len(doc.sections))
for i, p in enumerate(doc.paragraphs):
    txt = p.text
    if txt.strip():
        emit(f"{i:03d} [{p.style.name}] {txt}")

emit("\n--- table texts ---")
for ti, t in enumerate(doc.tables):
    emit(f"TABLE {ti}: rows={len(t.rows)} cols={len(t.columns)} width={t.columns[0].width}")
    for r in t.rows:
        for c in r.cells:
            for p in c.paragraphs:
                if p.text.strip():
                    emit("   ", p.text)

alltext = "\n".join(p.text for p in doc.paragraphs)
for t in doc.tables:
    for r in t.rows:
        for c in r.cells:
            alltext += "\n" + c.text

emit("\n--- checks ---")
for bad in ["不満", "**", "_{", "^{", "$", "\\", "�"]:
    emit(repr(bad), alltext.count(bad))
cjk = len(re.findall(r"[\u4e00-\u9fff]", alltext))
emit("CJK in document:", cjk)
emit("total chars no whitespace:", len(re.sub(r"\s", "", alltext)))
emit("core title:", doc.core_properties.title)
emit("core subject:", doc.core_properties.subject)

with open(r"C:\Users\SuperCowHorse\Documents\高代\qa_report.txt", "w", encoding="utf-8") as f:
    f.write(out.getvalue())
print("wrote qa_report.txt")

