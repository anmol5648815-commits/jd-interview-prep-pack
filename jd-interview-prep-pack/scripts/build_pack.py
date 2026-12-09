"""Build a 24-Hour Interview Prep Pack (DOCX + PDF) from a content JSON file.

Usage:
    python build_pack.py content.json [--out OUTPUT_FOLDER] [--no-pdf]

Install:
    pip install python-docx reportlab
    (optional, better PDF) LibreOffice on PATH as `soffice`, or `pip install docx2pdf`

The content JSON format is shown in ../examples/telus-digital-senior-rater-content.json
"""

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

from docx import Document
from docx.enum.section import WD_ORIENT  # noqa: F401  (kept for users who want landscape tables)
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

NAVY = RGBColor(0x1F, 0x3A, 0x5F)
GREY = RGBColor(0x55, 0x55, 0x55)
RATING_FILL = {"strong": "C6EFCE", "partial": "FFEB9C", "missing": "FFC7CE"}
HEADER_FILL = "DCE6F1"
RATING_POINTS = {"strong": 1.0, "partial": 0.5, "missing": 0.0}
SECTIONS = [
    "Snapshot",
    "JD-to-CV match table",
    "Likely interview questions with answer drafts",
    "Short revision notes",
    "Gap plan",
    "Company and role angle",
    "24-hour schedule",
]
QUESTION_GROUPS = ["Technical", "Role-specific", "Behavioural"]


# ---------------------------------------------------------------- helpers
def slug(text):
    text = re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")
    return re.sub(r"-{2,}", "-", text) or "unknown"


def compute_score(rows):
    must = [r for r in rows if r.get("type", "Must").lower().startswith("must")]
    pref = [r for r in rows if not r.get("type", "Must").lower().startswith("must")]

    def ratio(items):
        if not items:
            return None
        return sum(RATING_POINTS.get(r["rating"].lower(), 0) for r in items) / len(items)

    def half_up(x):  # 52.5 -> 53 (Python's round() would give 52)
        return int(math.floor(x + 0.5 + 1e-9))

    if len(pref) < 2:  # too few Preferred rows to carry 30%: score all rows as Must
        return half_up(100 * ratio(rows))
    m, p = ratio(must), ratio(pref)
    return half_up(70 * m + 30 * p)


def all_text(obj):
    if isinstance(obj, dict):
        return " ".join(all_text(v) for v in obj.values())
    if isinstance(obj, list):
        return " ".join(all_text(v) for v in obj)
    return str(obj)


def quality_checks(c):
    problems = []
    snap = c.get("snapshot", {})
    if len(snap.get("selling_points", [])) != 3:
        problems.append("Snapshot needs exactly 3 selling points.")
    if len(snap.get("gaps", [])) != 3:
        problems.append("Snapshot needs exactly 3 gaps.")
    rows = c.get("match_table", [])
    if not rows:
        problems.append("Match table is empty.")
    for r in rows:
        if r.get("rating", "").lower() not in RATING_POINTS:
            problems.append(f"Bad rating '{r.get('rating')}' for: {r.get('requirement')}")
    qs = c.get("questions", [])
    if not 13 <= len(qs) <= 17:
        problems.append(f"Expected 13-17 interview questions, found {len(qs)}.")
    groups = {q.get("category") for q in qs}
    for g in QUESTION_GROUPS:
        if g not in groups:
            problems.append(f"No questions in group '{g}'.")
    for q in qs:
        if not q.get("cv_source", "").strip():
            problems.append(f"Question has no CV source: {q.get('question')}")
    if len(c.get("company_angle", {}).get("questions_to_ask", [])) != 5:
        problems.append("Company angle needs exactly 5 questions to ask.")
    gap_reqs = {g.get("requirement", "").strip().lower() for g in c.get("gap_plan", [])}
    for r in rows:
        if r.get("rating", "").lower() in ("partial", "missing"):
            if r["requirement"].strip().lower() not in gap_reqs:
                problems.append(f"Partial/Missing item has no gap plan row (match 'requirement' exactly): {r['requirement']}")
    if not c.get("schedule"):
        problems.append("Schedule is empty.")
    if not 8 <= len(c.get("final_checklist", [])) <= 12:
        problems.append("Final review checklist should have 8-12 items.")
    text = all_text(c)
    if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text):
        problems.append("Pack contains an email address. Remove contact details.")
    if re.search(r"(\+\d{1,3}[\s-]?)?\b\d{5}[\s-]?\d{5}\b|\+\d{1,3}[\s-]?\d{3,4}[\s-]?\d{3,4}[\s-]?\d{3,4}", text):
        problems.append("Pack appears to contain a phone number. Remove contact details.")
    if re.search(r"linkedin\.com/in/|instagram\.com/|x\.com/|twitter\.com/", text, re.I):
        problems.append("Pack contains a profile URL. Remove it.")
    return problems


# ---------------------------------------------------------------- docx building
def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def repeat_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    tr_pr.append(el)


def add_page_number(paragraph):
    run = paragraph.add_run()
    for tag, text in (("begin", None), (None, "PAGE"), ("end", None)):
        if tag:
            fld = OxmlElement("w:fldChar")
            fld.set(qn("w:fldCharType"), tag)
            run._r.append(fld)
        else:
            instr = OxmlElement("w:instrText")
            instr.set(qn("xml:space"), "preserve")
            instr.text = text
            run._r.append(instr)


def setup(doc, footer_text):
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    for side in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(sec, side, Cm(2))
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    normal.font.size = Pt(10.5)
    normal.paragraph_format.space_after = Pt(4)
    for name, size in (("Heading 1", 18), ("Heading 2", 13), ("Heading 3", 11)):
        st = doc.styles[name]
        st.font.name = "Calibri"
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.color.rgb = NAVY
        st.element.rPr.rFonts.set(qn("w:asciiTheme"), "")
        st.paragraph_format.space_before = Pt(10 if size < 18 else 0)
        st.paragraph_format.space_after = Pt(4)
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run(footer_text + "   |   Page ")
    r.font.size, r.font.color.rgb = Pt(8), GREY
    add_page_number(fp)


def para(doc, text="", bold=False, italic=False, size=None, color=None, style=None, align=None):
    p = doc.add_paragraph(style=style)
    if text:
        r = p.add_run(text)
        r.bold, r.italic = bold, italic
        if size:
            r.font.size = Pt(size)
        if color:
            r.font.color.rgb = color
    if align is not None:
        p.alignment = align
    return p


def label_line(doc, label, text):
    p = doc.add_paragraph()
    r = p.add_run(label + " ")
    r.bold = True
    p.add_run(text)
    return p


def bullets(doc, items, style="List Bullet"):
    for it in items:
        doc.add_paragraph(str(it), style=style)


def numbered(doc, items):
    """Manual numbering, so every list restarts at 1 in Word and LibreOffice."""
    for i, it in enumerate(items, 1):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.6)
        p.paragraph_format.first_line_indent = Cm(-0.6)
        p.add_run(f"{i}.	")
        if isinstance(it, (list, tuple)):
            p.add_run(it[0]).bold = True
            p.add_run(it[1]).italic = True
        else:
            p.add_run(str(it))


def table(doc, headers, rows, widths, rating_col=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        cell = t.rows[0].cells[i]
        cell.text = ""
        run = cell.paragraphs[0].add_run(h)
        run.bold = True
        run.font.size = Pt(9.5)
        shade(cell, HEADER_FILL)
    repeat_header(t.rows[0])
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""
            run = cells[i].paragraphs[0].add_run(str(val))
            run.font.size = Pt(9.5)
            if rating_col is not None and i == rating_col:
                run.bold = True
                shade(cells[i], RATING_FILL.get(str(val).lower(), "FFFFFF"))
    t.autofit = False
    for i, w in enumerate(widths):
        t.columns[i].width = Cm(w)
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Cm(w)
    doc.add_paragraph()
    return t


def section_heading(doc, n, first=False):
    if not first:
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    doc.add_heading(f"{n}. {SECTIONS[n - 1]}", level=1)


def build_docx(c, path):
    doc = Document()
    candidate, company, role = c["candidate"], c["company"], c["role"]
    setup(doc, f"{candidate} | {company} {role} prep pack")

    # Cover + 1. Snapshot
    para(doc, "24-HOUR INTERVIEW PREP PACK", bold=True, size=11, color=GREY)
    para(doc, role, bold=True, size=22, color=NAVY)
    para(doc, f"{company}   |   Prepared for {candidate}   |   {c.get('prepared_on', '')}", size=10, color=GREY)
    s = c["snapshot"]
    box = doc.add_table(rows=1, cols=2)
    box.style = "Table Grid"
    left, right = box.rows[0].cells
    shade(left, "1F3A5F")
    left.text = ""
    lp = left.paragraphs[0]
    lp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = lp.add_run(f"{c['match_score']}")
    r.bold, r.font.size, r.font.color.rgb = True, Pt(34), RGBColor(0xFF, 0xFF, 0xFF)
    lp2 = left.add_paragraph()
    lp2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = lp2.add_run("MATCH SCORE / 100")
    r.font.size, r.font.color.rgb, r.bold = Pt(8), RGBColor(0xFF, 0xFF, 0xFF), True
    right.text = ""
    rp = right.paragraphs[0]
    rr = rp.add_run("Why this score: ")
    rr.bold = True
    rp.add_run(s["score_reason"])
    right.add_paragraph().add_run(
        ("Formula: 70 x (Must points / Must count) + 30 x (Preferred points / Preferred count); "
         if sum(1 for r in c["match_table"] if not r.get("type", "Must").lower().startswith("must")) >= 2
         else "Formula: 100 x (points / rows), all rows weighted equally; ")
        + "Strong = 1, Partial = 0.5, Missing = 0."
    ).font.size = Pt(8)
    box.autofit = False
    box.columns[0].width, box.columns[1].width = Cm(4), Cm(13)
    left.width, right.width = Cm(4), Cm(13)
    doc.add_paragraph()

    doc.add_heading("1. Snapshot", level=1)
    label_line(doc, "The role in plain words:", s["role_plain"])
    label_line(doc, "Seniority:", s["seniority"])
    if s.get("selection_process"):
        label_line(doc, "How selection works:", s["selection_process"])
    doc.add_heading("Top 3 selling points", level=2)
    numbered(doc, s["selling_points"])
    doc.add_heading("Top 3 gaps", level=2)
    numbered(doc, s["gaps"])

    # 2. Match table
    section_heading(doc, 2)
    para(doc, "Every key requirement in the JD, mapped to what the CV actually shows.", italic=True, color=GREY)
    table(
        doc,
        ["Requirement", "Must / Pref.", "CV evidence", "Rating"],
        [[r["requirement"], r["type"], r["evidence"], r["rating"]] for r in c["match_table"]],
        [5.2, 1.8, 8.0, 2.0],
        rating_col=3,
    )
    if c.get("eligibility"):
        doc.add_heading("Eligibility checks (not scored)", level=2)
        para(doc, "A CV does not normally show these. Confirm each one yourself before you apply or interview.", italic=True, color=GREY)
        table(doc, ["Item", "What to confirm"], [[e["item"], e["note"]] for e in c["eligibility"]], [6, 11])

    # 3. Questions
    section_heading(doc, 3)
    para(doc, "Answers use only facts from the CV. Each one names the CV line it relies on. Say them out loud; do not memorise word for word.", italic=True, color=GREY)
    n = 0
    for group in QUESTION_GROUPS:
        qs = [q for q in c["questions"] if q["category"] == group]
        if not qs:
            continue
        doc.add_heading(group, level=2)
        for q in qs:
            n += 1
            doc.add_heading(f"Q{n}. {q['question']}", level=3)
            p = para(doc, f"Why they ask: {q['why_asked']}", italic=True, size=9.5, color=GREY)
            ans = q["answer"]
            if isinstance(ans, dict):
                for k, lab in (("S", "Situation"), ("T", "Task"), ("A", "Action"), ("R", "Result")):
                    if ans.get(k):
                        label_line(doc, f"{lab}:", ans[k])
            else:
                para(doc, ans)
            if q.get("flag"):
                p = para(doc, f"Flag: {q['flag']}", bold=True, size=9.5, color=RGBColor(0x9C, 0x00, 0x06))
            para(doc, f"CV source: {q['cv_source']}", italic=True, size=9.5, color=NAVY)

    # 4. Revision notes
    section_heading(doc, 4)
    for note in c["revision_notes"]:
        doc.add_heading(note["topic"], level=2)
        para(doc, note["summary"])
        para(doc, "What they ask or test:", bold=True)
        bullets(doc, note["bullets"])
        para(doc, f"Your link: {note['cv_link']}", italic=True, color=NAVY)

    # 5. Gap plan
    section_heading(doc, 5)
    table(
        doc,
        ["Gap", "Rating", "What to say in the interview", "Tonight (under 1 hour)"],
        [[g["item"], g["rating"], g["say"], g["tonight"]] for g in c["gap_plan"]],
        [3.6, 1.7, 6.2, 5.5],
        rating_col=1,
    )

    # 6. Company angle
    section_heading(doc, 6)
    ca = c["company_angle"]
    doc.add_heading("What to research (from the JD's own clues)", level=2)
    table(doc, ["Clue in the JD", "What to look up and why"], [[x["clue"], x["research"]] for x in ca["research"]], [6, 11])
    doc.add_heading(ca.get("questions_heading") or "5 questions to ask the interviewer", level=2)
    if ca.get("questions_note"):
        para(doc, ca["questions_note"], italic=True, color=GREY)
    numbered(doc, [(q["question"], f"  ({q['why']})") for q in ca["questions_to_ask"]])

    # 7. Schedule
    section_heading(doc, 7)
    para(doc, "Hour 0 is when you open this pack; Hour 24 is the interview. Keep the order.", italic=True, color=GREY)
    table(doc, ["Hours", "Block", "What to do"], [[x["time"], x["block"], x["tasks"]] for x in c["schedule"]], [2.4, 3.6, 11])
    doc.add_heading("30-minute final review checklist", level=2)
    for item in c["final_checklist"]:
        para(doc, f"\u2610  {item}")

    doc.save(path)


# ---------------------------------------------------------------- pdf
def to_pdf(docx_path, content):
    out_dir = os.path.dirname(os.path.abspath(docx_path))
    pdf_path = os.path.splitext(docx_path)[0] + ".pdf"
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        for cand in (r"C:\Program Files\LibreOffice\program\soffice.exe",
                     "/Applications/LibreOffice.app/Contents/MacOS/soffice"):
            if os.path.exists(cand):
                soffice = cand
    if soffice:
        try:
            with tempfile.TemporaryDirectory() as profile:
                subprocess.run(
                    [soffice, f"-env:UserInstallation=file:///{profile.replace(os.sep, '/')}",
                     "--headless", "--convert-to", "pdf", "--outdir", out_dir, docx_path],
                    check=True, capture_output=True, timeout=180)
            if os.path.exists(pdf_path):
                return pdf_path, "LibreOffice"
        except Exception as e:  # fall through
            print(f"LibreOffice conversion failed: {e}", file=sys.stderr)
    try:
        from docx2pdf import convert
        convert(docx_path, pdf_path)
        if os.path.exists(pdf_path):
            return pdf_path, "docx2pdf"
    except Exception as e:
        print(f"docx2pdf not available or failed: {e}", file=sys.stderr)
    reportlab_pdf(content, pdf_path)
    return pdf_path, "reportlab fallback"


def reportlab_pdf(c, pdf_path):
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib.units import cm
    from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
    from xml.sax.saxutils import escape as esc

    ss = getSampleStyleSheet()
    body, h1, h2 = ss["BodyText"], ss["Heading1"], ss["Heading2"]
    story = []

    def P(t, st=body):
        story.append(Paragraph(esc(str(t)), st))

    def T(headers, rows, widths, rating_col=None):
        data = [[Paragraph(f"<b>{esc(h)}</b>", body) for h in headers]]
        data += [[Paragraph(esc(str(v)), body) for v in r] for r in rows]
        t = Table(data, colWidths=[w * cm for w in widths], repeatRows=1)
        style = [("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
                 ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#" + HEADER_FILL)),
                 ("VALIGN", (0, 0), (-1, -1), "TOP")]
        if rating_col is not None:
            for i, r in enumerate(rows, start=1):
                fill = RATING_FILL.get(str(r[rating_col]).lower())
                if fill:
                    style.append(("BACKGROUND", (rating_col, i), (rating_col, i), colors.HexColor("#" + fill)))
        t.setStyle(TableStyle(style))
        story.extend([t, Spacer(1, 8)])

    s = c["snapshot"]
    P("24-Hour Interview Prep Pack", h1)
    P(f"{c['role']} | {c['company']} | Prepared for {c['candidate']} | {c.get('prepared_on', '')}")
    P(f"1. Snapshot", h1)
    P(f"Match score: {c['match_score']}/100. {s['score_reason']}")
    P(f"The role in plain words: {s['role_plain']}")
    P(f"Seniority: {s['seniority']}")
    if s.get("selection_process"):
        P(f"How selection works: {s['selection_process']}")
    P("Top 3 selling points", h2)
    for x in s["selling_points"]:
        P("- " + x)
    P("Top 3 gaps", h2)
    for x in s["gaps"]:
        P("- " + x)
    story.append(PageBreak())
    P("2. JD-to-CV match table", h1)
    T(["Requirement", "Must/Pref.", "CV evidence", "Rating"],
      [[r["requirement"], r["type"], r["evidence"], r["rating"]] for r in c["match_table"]], [4.5, 2, 7.5, 2], 3)
    if c.get("eligibility"):
        P("Eligibility checks (not scored)", h2)
        T(["Item", "What to confirm"], [[e["item"], e["note"]] for e in c["eligibility"]], [6, 10])
    story.append(PageBreak())
    P("3. Likely interview questions with answer drafts", h1)
    n = 0
    for g in QUESTION_GROUPS:
        P(g, h2)
        for q in [q for q in c["questions"] if q["category"] == g]:
            n += 1
            P(f"Q{n}. {q['question']}", ss["Heading3"])
            P(f"Why they ask: {q['why_asked']}")
            a = q["answer"]
            if isinstance(a, dict):
                for k, lab in (("S", "Situation"), ("T", "Task"), ("A", "Action"), ("R", "Result")):
                    if a.get(k):
                        P(f"{lab}: {a[k]}")
            else:
                P(a)
            if q.get("flag"):
                P(f"Flag: {q['flag']}")
            P(f"CV source: {q['cv_source']}")
    story.append(PageBreak())
    P("4. Short revision notes", h1)
    for note in c["revision_notes"]:
        P(note["topic"], h2)
        P(note["summary"])
        for b in note["bullets"]:
            P("- " + b)
        P(f"Your link: {note['cv_link']}")
    story.append(PageBreak())
    P("5. Gap plan", h1)
    T(["Gap", "Rating", "What to say", "Tonight"],
      [[g["item"], g["rating"], g["say"], g["tonight"]] for g in c["gap_plan"]], [3.5, 1.8, 5.8, 5], 1)
    story.append(PageBreak())
    ca = c["company_angle"]
    P("6. Company and role angle", h1)
    T(["Clue in the JD", "What to look up and why"], [[x["clue"], x["research"]] for x in ca["research"]], [6, 10])
    P(ca.get("questions_heading") or "5 questions to ask the interviewer", h2)
    if ca.get("questions_note"):
        P(ca["questions_note"])
    for i, q in enumerate(ca["questions_to_ask"], 1):
        P(f"{i}. {q['question']} ({q['why']})")
    story.append(PageBreak())
    P("7. 24-hour schedule", h1)
    T(["Hours", "Block", "What to do"], [[x["time"], x["block"], x["tasks"]] for x in c["schedule"]], [2.4, 3.6, 10])
    P("30-minute final review checklist", h2)
    for item in c["final_checklist"]:
        P("[ ] " + item)
    SimpleDocTemplate(pdf_path, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                      topMargin=2 * cm, bottomMargin=2 * cm).build(story)


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("content")
    ap.add_argument("--out", default=".")
    ap.add_argument("--no-pdf", action="store_true")
    args = ap.parse_args()

    with open(args.content, encoding="utf-8") as f:
        c = json.load(f)

    score = compute_score(c["match_table"])
    if c.get("match_score") not in (None, score):
        print(f"Note: match_score {c.get('match_score')} replaced by formula result {score}.")
    c["match_score"] = score

    problems = quality_checks(c)
    if problems:
        print("QUALITY CHECKS FAILED:")
        for p in problems:
            print(" - " + p)
        sys.exit(1)

    os.makedirs(args.out, exist_ok=True)
    base = f"{slug(c['company'])}-{slug(c.get('role_slug') or c['role'])}-prep-pack"
    docx_path = os.path.join(args.out, base + ".docx")
    build_docx(c, docx_path)
    print(f"DOCX: {docx_path}")
    if not args.no_pdf:
        pdf_path, how = to_pdf(docx_path, c)
        print(f"PDF:  {pdf_path} (via {how})")
    print(f"Match score: {score}/100")


if __name__ == "__main__":
    main()
