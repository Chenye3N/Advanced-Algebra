# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
for variant in range(1, 7):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(10)
    r = p.add_run(f"{variant}.  ")
    r.font.size = Pt(12)
    if variant == 1:
        r = p.add_run("f"); r.font.size = Pt(12)
        r = p.add_run("-1"); r.font.size = Pt(12); r.font.superscript = True
        r = p.add_run(" 与 T"); r.font.size = Pt(12)
        r = p.add_run("-1"); r.font.size = Pt(12); r.font.superscript = True
    elif variant == 2:
        r = p.add_run("f"); r.font.size = Pt(12)
        r = p.add_run("\u22121"); r.font.size = Pt(12); r.font.superscript = True
        r = p.add_run(" 与 T"); r.font.size = Pt(12)
        r = p.add_run("\u22121"); r.font.size = Pt(12); r.font.superscript = True
    elif variant == 3:
        r = p.add_run("f\u207b\u00b9 与 T\u207b\u00b9 与 (g\u2218f)\u207b\u00b9"); r.font.size = Pt(12)
    elif variant == 4:
        r = p.add_run("f\u207b\u00b9 与 T\u207b\u00b9"); r.font.size = Pt(12); r.font.name = "Cambria Math"
    elif variant == 5:
        r = p.add_run("f^(-1) 与 T^(-1)"); r.font.size = Pt(12)
    else:
        r = p.add_run("f"); r.font.size = Pt(12)
        r = p.add_run("\u207b\u00b9"); r.font.size = Pt(12)
        r = p.add_run(" 与 T"); r.font.size = Pt(12)
        r = p.add_run("\u207b\u00b9"); r.font.size = Pt(12)

doc.save(r"C:\Users\SuperCowHorse\Documents\高代\test_sup.docx")
print("saved")
