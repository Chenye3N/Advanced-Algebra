# -*- coding: utf-8 -*-
"""Generate a Chinese lecture handout on mappings (injective/surjective/bijective)."""
import re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_BREAK

OUT = r"C:\Users\SuperCowHorse\Documents\高代\映射讲义_单射满射与一一映射.docx"

ACCENT = "1F4E79"
ACCENT_LIGHT = "2E74B5"
INK = "1A1A1A"
GRAY = "595959"
BOX_FILL = "EEF3F9"
BOX_BORDER = "9DC3E6"

TITLE = "映射的三种“身份”"
SUBTITLE = "单射、满射与一一映射——兼谈数学分析与高等代数中的例子"

BLOCKS = [
    ("h1", "一、开场：集合是名词，映射是动词"),
    ("p", "数学分析研究函数 f: ℝ→ℝ，高等代数研究线性映射 T: V→W。剥去外衣，它们都是映射。方程 f(x)=b 有没有解，是满射问题；解是否唯一，是单射问题；既有解又唯一，才能定义逆映射。把这三件事分清，许多定理就不再是孤立的技巧。"),

    ("h1", "二、定义：先把话说完整"),
    ("p", "设 X、Y 为非空集合。若对每个 x∈X，按规则 f，在 Y 中存在唯一确定的 y 与之对应，则称 f 为 X 到 Y 的映射，记作 f: X→Y，y=f(x)。X 叫定义域，Y 叫陪域，f(X)={f(x) | x∈X} 叫值域（像集）。对 y∈Y，集合 f^{-1}(y)={x∈X | f(x)=y} 叫 y 的原像集（纤维），它可能为空，也可能含多个元素。"),
    ("p", "最容易被忽略的是：陪域不是值域。f: X→Y 与 f: X→f(X) 的法则相同，却是两个不同的映射；是否满射取决于陪域，而不是法则本身。"),

    ("h1", "三、单射、满射、一一映射"),
    ("defbox", [
        ("定义 1（单射）", "若 f(x_{1})=f(x_{2}) 必有 x_{1}=x_{2}，则称 f 为单射。等价地：不同元素有不同像；每个 y 的原像至多一个。"),
        ("定义 2（满射）", "若对任意 y∈Y，都存在 x∈X 使 f(x)=y，即 f(X)=Y，则称 f 为满射。等价地：每个 y 的原像至少一个。"),
        ("定义 3（一一映射，也称双射）", "既单又满的映射。此时每个 y 恰有一个原像，于是可定义逆映射 f^{-1}: Y→X，f^{-1}(y) 就是那个唯一的 x，并且 f^{-1}∘f=id_{X}，f∘f^{-1}=id_{Y}。"),
    ]),
    ("tagline", "单射管“唯一”，满射管“存在”，双射管“可逆”。"),

    ("h1", "四、数学分析里的例子"),
    ("example", "例 1（同一法则，三种身份）", "f(x)=x^{2}。作为 ℝ→ℝ，它不单（f(1)=f(-1)），也不满（-1 无原像）；作为 ℝ→[0,∞)，它满但不单；作为 [0,∞)→[0,∞)，它是双射，逆为 √x。可见单、满不是法则的属性，而是整个映射的属性。"),
    ("example", "例 2（指数与对数）", "e^{x}: ℝ→ℝ 是单射但不满，值域为 (0,∞)；改成 e^{x}: ℝ→(0,∞) 就是双射，逆为 ln x。反之 ln x: (0,∞)→ℝ 也是双射，二者互逆。"),
    ("example", "例 3（三角函数）", "sin x: ℝ→[-1,1] 满而不单（周期 2π）；限制在 [-π/2,π/2] 上，sin: [-π/2,π/2]→[-1,1] 是双射，逆为 arcsin。tan 与 arctan 也分别是 (-π/2,π/2) 与 ℝ 之间的双射。"),
    ("example", "例 4（多项式型函数）", "x^{3}: ℝ→ℝ 是双射。x^{3}-x: ℝ→ℝ 满而不单，因为 f(-1)=f(0)=f(1)=0，而三次多项式取遍全体实数。x+sin x: ℝ→ℝ 是双射：导数 1+cos x≥0 且只在孤立点为零，故严格递增，两端又分别趋于 ±∞。"),
    ("example", "例 5（数列与子列）", "数列 a_{1},a_{2},… 就是映射 a: ℕ→ℝ，n↦a_{n}。取子列相当于取严格递增的指标映射 σ: ℕ→ℕ，再复合 a∘σ。σ 单而不满，所以子列只是原数列的一部分。"),
    ("example", "例 6（连续单射）", "若 f 在区间 I 上连续且单射，则 f 在 I 上严格单调，从而 f: I→f(I) 是双射，且逆函数连续。“区间”不能丢：f(x)=1/x 在 (-∞,0)∪(0,∞) 上连续且单射，却不单调。"),
    ("example", "例 7（求导与积分）", "D: C^{1}[0,1]→C[0,1]，f↦f′ 是满射（微积分基本定理），但不单（常数的导数为 0）。反向的 T: C[0,1]→C[0,1]，(Tf)(x)=∫_{0}^{x}f(t)dt，是单射（Tf=0 推出 f=0），但不满（像中函数都满足 g(0)=0，常函数 1 不在像中）。这是无限维空间里“单而不满”的典型。"),

    ("h1", "五、高等代数里的例子"),
    ("example", "例 8（线性映射的核）", "设 T: V→W 线性。T 单 ⇔ ker T={0}，因为 Tx=Ty ⇔ T(x-y)=0。T 满 ⇔ im T=W。若 dim V=dim W<∞，则由 dim V=dim ker T+dim im T 得：单 ⇔ 满 ⇔ 双。这是有限维线性映射的核心结论。"),
    ("example", "例 9（矩阵）", "设 A∈M_{m×n}(F)，T_{A}: F^{n}→F^{m}，x↦Ax。T_{A} 单 ⇔ Ax=0 只有零解 ⇔ A 的 n 个列向量线性无关（此时 n≤m）；T_{A} 满 ⇔ 列空间等于 F^{m} ⇔ 列向量张成 F^{m}（此时 n≥m）。当 m=n 时，以上都等价于 det A≠0。例如以 e_{1},e_{2} 为列的 3×2 矩阵给出 ℝ^{2}→ℝ^{3} 的单射，但不满；以 e_{1},e_{2},e_{1}+e_{2} 为列的 2×3 矩阵给出 ℝ^{3}→ℝ^{2} 的满射，但不单。"),
    ("example", "例 10（求值映射）", "固定 a∈F，ev_{a}: F[x]→F，f↦f(a)。它满（常数多项式可取任意值），但不单（核为理想 (x-a)）。限制在次数不超过 n 的多项式空间 P_{n} 上，n≥1 时仍满而不单；限制到常数多项式 P_{0} 上才是双射。"),
    ("example", "例 11（多项式上的求导与积分）", "D: P_{n}→P_{n}，f↦f′，既不单（常数核非零），也不满（x^{n} 不是任何次数≤n 的多项式的导数）。若改为 D: P_{n}→P_{n-1}，则满而不单。反向的 I: P_{n-1}→P_{n}，f↦∫_{0}^{x}f(t)dt，则单而不满，像由常数项为 0 的多项式组成。"),
    ("example", "例 12（转置）", "T: M_{n}(F)→M_{n}(F)，A↦A^{T}，是双射，且 T^{-1}=T。这样的映射叫对合：做两次回到原处。"),
    ("example", "例 13（迹与行列式）", "tr: M_{n}(F)→F 当 n≥2 时满而不单（核由迹零矩阵组成，维数 n^{2}-1）。det: M_{n}(F)→F 当 n≥2 时也满而不单：diag(c,1,…,1) 的行列式为 c，而 diag(1,…,1) 与 diag(2,1/2,1,…,1) 的行列式相同；n=1 时二者都是双射。"),
    ("example", "例 14（相似变换）", "固定可逆矩阵 P，φ_{P}: M_{n}(F)→M_{n}(F)，A↦P^{-1}AP，是双射，逆为 φ_{P}^{-1}。相似是等价关系，φ_{P} 正是“换一组基”在矩阵集合上实现的变换。"),
    ("example", "例 15（坐标映射）", "固定 V 的一组基 α_{1},…,α_{n}，v↦(x_{1},…,x_{n})^{T}（v 的坐标）是 V→F^{n} 的双射。固定两组基后，L(V,W)→M_{m×n}(F)，T↦T 的矩阵，也是双射。高代里许多“算两次”的合法性都来自这里。"),
    ("example", "例 16（群同态）", "exp: (ℝ,+)→(ℝ_{>0},×) 是群同构，因而是双射；n≥2 时，det: GL_{n}(ℝ)→ℝ^{*} 满而不单，核为 SL_{n}(ℝ)；sgn: S_{n}→{±1}（n≥3）满而不单，核为 A_{n}；ℤ→ℤ/nℤ 满而不单，核为 nℤ。可见“同态单 ⇔ 核平凡”与线性映射完全平行。"),

    ("h1", "六、复合、逆与基数"),
    ("p", "设 f: X→Y，g: Y→Z。若 g∘f 单，则 f 必单；若 g∘f 满，则 g 必满。若 f、g 都单，则 g∘f 单；都满，则 g∘f 满；都双，则 g∘f 双，且 (g∘f)^{-1}=f^{-1}∘g^{-1}。"),
    ("p", "反过来不成立。取 f: ℝ→ℝ，f(x)=e^{x}；再定义 g: ℝ→ℝ，g(y)=ln y（y>0），g(y)=0（y≤0）。则 g∘f=id_{ℝ} 是双射，但 f 不满、g 不单。可见“复合可逆”推不出“每个因子都可逆”。"),
    ("p", "对有限集，若 |X|=|Y|，则单、满、双三者等价。无限集则不然：n↦n+1 是 ℕ→ℕ 的单射但不满；n↦⌈n/2⌉ 是 ℕ→ℕ 的满射但不单。正因如此，比较无限集要用单射：若存在 X→Y 的单射，就记 |X|≤|Y|；若两个方向都有单射，Cantor–Bernstein 定理保证存在双射。"),

    ("h1", "七、几个常见误区"),
    ("p", "(1) 只写法则不写集合。“f(x)=x^{2}”还不是映射，必须交代定义域与陪域。"),
    ("p", "(2) 把值域当陪域，于是把“不满”误判为“满”。"),
    ("p", "(3) 把“一一对应”只理解为元素个数相等；对无限集，真子集也可以与全集等势。"),
    ("p", "(4) 复合方向记反：g∘f 单推的是 f 单，不是 g 单。"),
    ("p", "(5) 无限维空间里“单 ⇔ 满”不成立：P_{n} 上的求导、积分都是反例。"),

    ("h1", "八、小结"),
    ("p", "单射把“唯一性”说清楚，满射把“存在性”说清楚，双射把两者合在一起，换来一个逆映射。数分里，连续单射把区间双射到区间，反函数连续；高代里，线性映射的单射由核刻画，方阵的双射由行列式刻画。遇到一个新映射，先问定义域与陪域，再问单与满，最后才谈逆——这个顺序几乎不会错。"),
    ("questions", "思考题：(1) 举一个 ℝ→ℝ 的连续满射但不单射的函数。(2) 若 ST 是双射，T、S 各能推出什么？(3) 为什么无限维线性空间中“单 ⇔ 满”会失效？"),
]

CJK_RE = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf]")

def plain_text():
    parts = [TITLE, SUBTITLE]
    for kind, *rest in BLOCKS:
        if kind == "defbox":
            for label, text in rest[0]:
                parts.append(label + text)
        elif kind == "example":
            parts.append(rest[0] + rest[1])
        else:
            parts.append(rest[0])
    return "\n".join(parts)

def add_field(paragraph, instr):
    run = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    run._r.append(fld_begin)

    run2 = paragraph.add_run()
    instr_el = OxmlElement("w:instrText")
    instr_el.set(qn("xml:space"), "preserve")
    instr_el.text = instr
    run2._r.append(instr_el)

    run3 = paragraph.add_run()
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    run3._r.append(fld_sep)

    run4 = paragraph.add_run("1")
    set_run_fonts(run4, size=9, color=GRAY)

    run5 = paragraph.add_run()
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run5._r.append(fld_end)

def set_char_spacing(run, twips=0):
    rpr = run._element.get_or_add_rPr()
    spacing = OxmlElement("w:spacing")
    spacing.set(qn("w:val"), str(int(twips)))
    rpr.insert_element_before(
        spacing,
        "w:w", "w:kern", "w:position", "w:sz", "w:szCs", "w:highlight",
        "w:u", "w:effect", "w:bdr", "w:shd", "w:fitText", "w:vertAlign",
        "w:rtl", "w:cs", "w:em", "w:lang", "w:eastAsianLayout",
        "w:specVanish", "w:oMath",
    )

def set_run_fonts(run, latin="Times New Roman", east="宋体", size=None, color=None, bold=None, italic=None):
    run.font.name = latin
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:ascii"), latin)
    rfonts.set(qn("w:hAnsi"), latin)
    rfonts.set(qn("w:eastAsia"), east)
    rfonts.set(qn("w:cs"), latin)
    if size is not None:
        run.font.size = Pt(size)
    if color is not None:
        run.font.color.rgb = RGBColor.from_string(color)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic

TOKEN_RE = re.compile(r"(\*\*.+?\*\*|_\{[^{}]*\}|\^\{[^{}]*\})")

def add_text_run(paragraph, text, size, color, bold=False):
    """Add text, using Cambria Math for the Unicode superscript minus (U+207B)."""
    if "⁻¹" not in text:
        run = paragraph.add_run(text)
        set_run_fonts(run, size=size, color=color, bold=bold)
        return
    parts = text.split("⁻¹")
    for i, part in enumerate(parts):
        if part:
            run = paragraph.add_run(part)
            set_run_fonts(run, size=size, color=color, bold=bold)
        if i < len(parts) - 1:
            run = paragraph.add_run("⁻¹")
            set_run_fonts(run, latin="Cambria Math", size=size, color=color, bold=bold)

def add_rich(paragraph, text, size=11, color=INK, base_bold=False):
    # Use a true superscript glyph for inverses (a superscript hyphen is nearly
    # invisible at body size), and a real minus sign everywhere else.
    text = text.replace("^{-1}", "⁻¹")
    text = text.replace("-", "−")
    pos = 0
    for m in TOKEN_RE.finditer(text):
        if m.start() > pos:
            add_text_run(paragraph, text[pos:m.start()], size, color, base_bold)
        token = m.group(0)
        if token.startswith("**"):
            inner = token[2:-2]
            for sub in re.split(r"(_\{[^{}]*\}|\^\{[^{}]*\})", inner):
                if not sub:
                    continue
                if sub.startswith("_{") or sub.startswith("^{"):
                    run = paragraph.add_run(sub[2:-1])
                    set_run_fonts(run, size=size, color=color, bold=True)
                    if sub.startswith("_{"):
                        run.font.subscript = True
                    else:
                        run.font.superscript = True
                else:
                    add_text_run(paragraph, sub, size, color, True)
        elif token.startswith("_{"):
            run = paragraph.add_run(token[2:-1])
            set_run_fonts(run, size=size, color=color, bold=base_bold)
            run.font.subscript = True
        elif token.startswith("^{"):
            run = paragraph.add_run(token[2:-1])
            set_run_fonts(run, size=size, color=color, bold=base_bold)
            run.font.superscript = True
        pos = m.end()
    if pos < len(text):
        add_text_run(paragraph, text[pos:], size, color, base_bold)

def shade_cell(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    for old in tc_pr.findall(qn("w:shd")):
        tc_pr.remove(old)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tc_pr.insert_element_before(
        shd,
        "w:noWrap", "w:tcMar", "w:textDirection", "w:tcFitText", "w:vAlign",
        "w:hideMark", "w:headers", "w:cellIns", "w:cellDel", "w:cellMerge",
        "w:tcPrChange",
    )

def set_cell_borders(cell, color=BOX_BORDER, size=8, left_size=28):
    tc_pr = cell._tc.get_or_add_tcPr()
    for old in tc_pr.findall(qn("w:tcBorders")):
        tc_pr.remove(old)
    borders = OxmlElement("w:tcBorders")
    for edge, sz in (("top", 6), ("left", left_size), ("bottom", 6), ("right", 6)):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        borders.append(el)
    tc_pr.insert_element_before(
        borders,
        "w:shd", "w:noWrap", "w:tcMar", "w:textDirection", "w:tcFitText",
        "w:vAlign", "w:hideMark", "w:headers", "w:cellIns", "w:cellDel",
        "w:cellMerge", "w:tcPrChange",
    )

def set_cell_margins(cell, top=170, start=220, bottom=170, end=220):
    tc_pr = cell._tc.get_or_add_tcPr()
    for old in tc_pr.findall(qn("w:tcMar")):
        tc_pr.remove(old)
    mar = OxmlElement("w:tcMar")
    for tag, val in (("top", top), ("left", start), ("bottom", bottom), ("right", end)):
        el = OxmlElement(f"w:{tag}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tc_pr.insert_element_before(
        mar,
        "w:textDirection", "w:tcFitText", "w:vAlign", "w:hideMark",
        "w:headers", "w:cellIns", "w:cellDel", "w:cellMerge", "w:tcPrChange",
    )

def keep_row_together(row):
    tr_pr = row._tr.get_or_add_trPr()
    cant = OxmlElement("w:cantSplit")
    tr_pr.insert_element_before(
        cant,
        "w:trHeight", "w:tblHeader", "w:tblCellSpacing", "w:jc",
        "w:hidden", "w:ins", "w:del", "w:trPrChange",
    )

def add_bottom_border(paragraph, color=ACCENT, size=8, space=4):
    p_pr = paragraph._p.get_or_add_pPr()
    for old in p_pr.findall(qn("w:pBdr")):
        p_pr.remove(old)
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), str(space))
    bottom.set(qn("w:color"), color)
    pbdr.append(bottom)
    p_pr.insert_element_before(
        pbdr,
        "w:shd", "w:tabs", "w:suppressAutoHyphens", "w:kinsoku",
        "w:wordWrap", "w:overflowPunct", "w:topLinePunct", "w:autoSpaceDE",
        "w:autoSpaceDN", "w:bidi", "w:adjustRightInd", "w:snapToGrid",
        "w:spacing", "w:ind", "w:contextualSpacing", "w:mirrorIndents",
        "w:suppressOverlap", "w:jc", "w:textDirection", "w:textAlignment",
        "w:textboxTightWrap", "w:outlineLvl", "w:divId", "w:cnfStyle",
        "w:rPr", "w:sectPr", "w:pPrChange",
    )

def style_document(doc):
    sec = doc.sections[0]
    sec.page_height = Cm(29.7)
    sec.page_width = Cm(21.0)
    sec.top_margin = Cm(2.3)
    sec.bottom_margin = Cm(2.2)
    sec.left_margin = Cm(2.4)
    sec.right_margin = Cm(2.4)
    sec.header_distance = Cm(1.2)
    sec.footer_distance = Cm(1.1)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(11)
    normal.font.color.rgb = RGBColor.from_string(INK)
    rpr = normal.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:ascii"), "Times New Roman")
    rfonts.set(qn("w:hAnsi"), "Times New Roman")
    rfonts.set(qn("w:eastAsia"), "宋体")
    rfonts.set(qn("w:cs"), "Times New Roman")
    pf = normal.paragraph_format
    pf.line_spacing = 1.5
    pf.space_before = Pt(0)
    pf.space_after = Pt(4)

    h1 = doc.styles["Heading 1"]
    h1.font.name = "黑体"
    h1.font.size = Pt(14)
    h1.font.bold = True
    h1.font.color.rgb = RGBColor.from_string(ACCENT)
    h1_rpr = h1.element.get_or_add_rPr()
    h1_fonts = h1_rpr.find(qn("w:rFonts"))
    if h1_fonts is None:
        h1_fonts = OxmlElement("w:rFonts")
        h1_rpr.append(h1_fonts)
    h1_fonts.set(qn("w:ascii"), "Times New Roman")
    h1_fonts.set(qn("w:hAnsi"), "Times New Roman")
    h1_fonts.set(qn("w:eastAsia"), "黑体")
    h1.paragraph_format.space_before = Pt(14)
    h1.paragraph_format.space_after = Pt(6)
    h1.paragraph_format.keep_with_next = True
    h1.paragraph_format.line_spacing = 1.2

def add_header_footer(doc):
    sec = doc.sections[0]
    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = hp.add_run("高等代数 · 专题讲义")
    set_run_fonts(run, size=8.5, color=GRAY)
    set_char_spacing(run, 18)
    add_bottom_border(hp, color="BFBFBF", size=4, space=2)

    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run("—  ")
    set_run_fonts(r, size=9, color=GRAY)
    add_field(fp, " PAGE ")
    r = fp.add_run("  —")
    set_run_fonts(r, size=9, color=GRAY)

def add_title_block(doc):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("MAPPING  ·  INJECTION  ·  SURJECTION  ·  BIJECTION")
    set_run_fonts(r, size=7.5, color=ACCENT_LIGHT, bold=True)
    set_char_spacing(r, 14)

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(TITLE)
    set_run_fonts(r, latin="黑体", east="黑体", size=24, color=INK, bold=True)

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run(SUBTITLE)
    set_run_fonts(r, size=11.5, color=GRAY)

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.line_spacing = 1.0
    add_bottom_border(p, color=ACCENT, size=12, space=1)

    # compact abstract line
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.left_indent = Cm(0.0)
    r = p.add_run("内容提要  ")
    set_run_fonts(r, size=9, color=ACCENT_LIGHT, bold=True)
    add_rich(p, "从“对应”出发，辨析单射、满射与一一映射；以数学分析与高等代数中的十余个例子，说明如何判断、如何构造逆，以及有限维与无限维的关键差别。", size=9.5, color=GRAY)

def add_defbox(doc, items):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.columns[0].width = Cm(16.2)
    cell = table.cell(0, 0)
    cell.width = Cm(16.2)
    shade_cell(cell, BOX_FILL)
    set_cell_borders(cell)
    set_cell_margins(cell)
    keep_row_together(table.rows[0])

    for i, (label, text) in enumerate(items):
        p = cell.paragraphs[0] if i == 0 else cell.add_paragraph()
        p.paragraph_format.first_line_indent = Pt(0)
        p.paragraph_format.left_indent = Pt(0)
        p.paragraph_format.line_spacing = 1.35
        p.paragraph_format.space_before = Pt(0 if i == 0 else 4)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(label + "  ")
        set_run_fonts(r, size=10.5, color=ACCENT, bold=True)
        add_rich(p, text, size=10.5)

def add_tagline(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("◆  ")
    set_run_fonts(r, size=8, color=ACCENT_LIGHT)
    add_rich(p, text, size=11, color=ACCENT, base_bold=True)
    r = p.add_run("  ◆")
    set_run_fonts(r, size=8, color=ACCENT_LIGHT)

def add_heading(doc, text):
    p = doc.add_heading(level=1)
    add_rich(p, text, size=14, color=ACCENT, base_bold=True)
    p.paragraph_format.first_line_indent = Pt(0)

def add_para(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Pt(22)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_rich(p, text, size=11)
    return p

def add_example(doc, label, text):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.left_indent = Cm(0.0)
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(5)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(label + "  ")
    set_run_fonts(r, size=11, color=ACCENT, bold=True)
    add_rich(p, text, size=11)

def add_questions(doc, text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.columns[0].width = Cm(16.2)
    cell = table.cell(0, 0)
    cell.width = Cm(16.2)
    shade_cell(cell, "F7F7F7")
    set_cell_borders(cell, color="D9D9D9", left_size=6)
    set_cell_margins(cell, top=120, bottom=120)
    p = cell.paragraphs[0]
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.line_spacing = 1.35
    add_rich(p, text, size=9.5, color="404040")

def build():
    doc = Document()
    style_document(doc)
    add_header_footer(doc)
    add_title_block(doc)

    for block in BLOCKS:
        kind = block[0]
        if kind == "h1":
            add_heading(doc, block[1])
        elif kind == "p":
            add_para(doc, block[1])
        elif kind == "defbox":
            add_defbox(doc, block[1])
        elif kind == "tagline":
            add_tagline(doc, block[1])
        elif kind == "example":
            add_example(doc, block[1], block[2])
        elif kind == "questions":
            add_questions(doc, block[1])

    # A document should not end on a table; keep a small trailing paragraph.
    tail = doc.add_paragraph()
    tail.paragraph_format.space_before = Pt(0)
    tail.paragraph_format.space_after = Pt(0)
    tail.paragraph_format.line_spacing = 1.0
    tail_run = tail.add_run("")
    set_run_fonts(tail_run, size=4, color=INK)

    cp = doc.core_properties
    cp.title = TITLE
    cp.subject = "单射、满射、一一映射及其在数学分析与高等代数中的例子"
    cp.keywords = "映射; 单射; 满射; 双射; 线性映射; 数学分析; 高等代数"
    cp.author = ""
    cp.comments = "专题讲义，约 2000 字。"

    doc.save(OUT)
    txt = plain_text()
    cjk = len(CJK_RE.findall(txt))
    print(f"saved: {OUT}")
    print(f"CJK chars: {cjk}")
    print(f"total chars (no whitespace): {len(re.sub(r'\\s', '', txt))}")

if __name__ == "__main__":
    build()
