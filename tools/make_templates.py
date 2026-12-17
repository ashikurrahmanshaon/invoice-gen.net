#!/usr/bin/env python3
"""Makes the free downloadable invoice templates (Word, Excel, PDF) in assets/templates/.
Run from the repo root:  python3 tools/make_templates.py .
"""
import os, sys, subprocess
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.page import PageMargins

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
OUT = os.path.join(ROOT, "assets", "templates")
os.makedirs(OUT, exist_ok=True)
GREEN = "059669"
INK = "0F172A"
GREY = "64748B"
ROWS = 10


def shade(cell, hex_):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hex_)
    tcPr.append(sh)


def borders(table, color="D9E2DC"):
    tbl = table._tbl
    tblPr = tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single" if edge in ("top", "bottom", "insideH") else "nil")
        e.set(qn("w:sz"), "4"); e.set(qn("w:color"), color)
        b.append(e)
    tblPr.append(b)


def fix_widths(table, widths):
    table.autofit = False
    grid = table._tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(int(widths[i].twips)))
    for row in table.rows:
        for i, c in enumerate(row.cells):
            c.width = widths[i]
    tblPr = table._tbl.tblPr
    w = OxmlElement("w:tblW"); w.set(qn("w:w"), str(int(sum(x.twips for x in widths)))); w.set(qn("w:type"), "dxa")
    for old in tblPr.findall(qn("w:tblW")):
        tblPr.remove(old)
    tblPr.append(w)


def run(p, text, size=10, bold=False, color=INK):
    r = p.add_run(text); r.font.size = Pt(size); r.bold = bold; r.font.color.rgb = RGBColor.from_string(color); r.font.name = "Arial"
    return r


def word():
    d = Document()
    sec = d.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    for side in ("left_margin", "right_margin"):
        setattr(sec, side, Cm(2))
    sec.top_margin = sec.bottom_margin = Cm(1.8)
    st = d.styles["Normal"]; st.font.name = "Arial"; st.font.size = Pt(10)
    st.paragraph_format.space_after = Pt(1); st.paragraph_format.space_before = Pt(0); st.paragraph_format.line_spacing = 1.1

    top = d.add_table(rows=1, cols=2); top.alignment = WD_TABLE_ALIGNMENT.CENTER; fix_widths(top, (Cm(9), Cm(8)))
    l, r = top.rows[0].cells
    p = l.paragraphs[0]; run(p, "[Your business name]", 14, True)
    for line in ("[Street address]", "[City, postcode, country]", "[Email]  ·  [Phone]", "[Tax / VAT number, if registered]"):
        run(l.add_paragraph(), line, 9, color=GREY)
    p = r.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.RIGHT; run(p, "INVOICE", 22, True, GREEN)
    for lab, val in (("Invoice no.", "INV-0001"), ("Issue date", "[DD/MM/YYYY]"), ("Due date", "[DD/MM/YYYY]"), ("PO / ref.", "[optional]")):
        q = r.add_paragraph(); q.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        run(q, lab + ":  ", 9, color=GREY); run(q, val, 9, True)

    d.add_paragraph()
    p = d.add_paragraph(); run(p, "BILL TO", 8, True, GREY)
    for line in ("[Client or company name]", "[Client address]", "[Client email]"):
        run(d.add_paragraph(), line, 10, line.startswith("[Client or"))

    d.add_paragraph()
    t = d.add_table(rows=1 + ROWS, cols=4); borders(t)
    widths = (Cm(9.5), Cm(2), Cm(2.6), Cm(2.9)); fix_widths(t, widths)
    for i, h in enumerate(("Description", "Qty", "Rate", "Amount")):
        c = t.rows[0].cells[i]; shade(c, GREEN); c.width = widths[i]
        q = c.paragraphs[0]; q.alignment = WD_ALIGN_PARAGRAPH.LEFT if i == 0 else WD_ALIGN_PARAGRAPH.RIGHT
        run(q, h, 9, True, "FFFFFF")
    for row in t.rows[1:]:
        for i, c in enumerate(row.cells):
            c.width = widths[i]
            q = c.paragraphs[0]; q.alignment = WD_ALIGN_PARAGRAPH.LEFT if i == 0 else WD_ALIGN_PARAGRAPH.RIGHT
            run(q, " ", 10)
        row.height = Cm(0.75)

    d.add_paragraph()
    tot = d.add_table(rows=5, cols=2); tot.alignment = WD_TABLE_ALIGNMENT.RIGHT; fix_widths(tot, (Cm(4), Cm(3.5)))
    for i, (lab, bold) in enumerate((("Subtotal", False), ("Discount", False), ("Tax (__%)", False), ("Shipping", False), ("TOTAL DUE", True))):
        a, b = tot.rows[i].cells; a.width = Cm(4); b.width = Cm(3.5)
        run(a.paragraphs[0], lab, 10 if not bold else 11, bold, INK if bold else GREY)
        q = b.paragraphs[0]; q.alignment = WD_ALIGN_PARAGRAPH.RIGHT; run(q, "0.00", 10 if not bold else 11, bold)
        if bold:
            shade(a, "ECFDF5"); shade(b, "ECFDF5")

    d.add_paragraph()
    p = d.add_paragraph(); run(p, "HOW TO PAY", 8, True, GREY)
    run(d.add_paragraph(), "[Bank name, account name, account number / IBAN, sort code / SWIFT, or a payment link]", 9)
    p = d.add_paragraph(); run(p, "NOTES", 8, True, GREY)
    run(d.add_paragraph(), "Payment is due by the due date above. Please use the invoice number as the payment reference. Thank you for your business.", 9)
    d.add_paragraph()
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run(p, "Free template from invoice-gen.net. Make and download invoices online at https://invoice-gen.net", 7, color="94A3B8")
    f = os.path.join(OUT, "invoice-template.docx"); d.save(f); return f


def excel():
    wb = Workbook(); ws = wb.active; ws.title = "Invoice"
    thin = Side(style="thin", color="D9E2DC")
    ws.column_dimensions["A"].width = 46
    for c in "BCD":
        ws.column_dimensions[c].width = 15
    big = Font(name="Arial", size=22, bold=True, color=GREEN)
    b = Font(name="Arial", size=10, bold=True, color=INK)
    n = Font(name="Arial", size=10, color=INK)
    g = Font(name="Arial", size=9, color=GREY)
    ws["A1"] = "[Your business name]"; ws["A1"].font = Font(name="Arial", size=14, bold=True, color=INK)
    for i, line in enumerate(("[Street address]", "[City, postcode, country]", "[Email] · [Phone]", "[Tax / VAT number, if registered]"), start=2):
        ws[f"A{i}"] = line; ws[f"A{i}"].font = g
    ws["D1"] = "INVOICE"; ws["D1"].font = big; ws["D1"].alignment = Alignment(horizontal="right")
    for i, (lab, val) in enumerate((("Invoice no.", "INV-0001"), ("Issue date", None), ("Due date", None), ("PO / ref.", "")), start=2):
        ws[f"C{i}"] = lab; ws[f"C{i}"].font = g; ws[f"C{i}"].alignment = Alignment(horizontal="right")
        c = ws[f"D{i}"]; c.font = b; c.alignment = Alignment(horizontal="right")
        if lab == "Issue date":
            c.value = "=TODAY()"; c.number_format = "dd mmm yyyy"
        elif lab == "Due date":
            c.value = "=D3+14"; c.number_format = "dd mmm yyyy"
        else:
            c.value = val
    ws["A8"] = "BILL TO"; ws["A8"].font = Font(name="Arial", size=8, bold=True, color=GREY)
    ws["A9"] = "[Client or company name]"; ws["A9"].font = b
    ws["A10"] = "[Client address]"; ws["A10"].font = n
    ws["A11"] = "[Client email]"; ws["A11"].font = n
    hr = 13
    for i, h in enumerate(("Description", "Qty", "Rate", "Amount")):
        c = ws.cell(row=hr, column=i + 1, value=h)
        c.font = Font(name="Arial", size=10, bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor=GREEN)
        c.alignment = Alignment(horizontal="left" if i == 0 else "right", vertical="center")
    ws.row_dimensions[hr].height = 22
    first, last = hr + 1, hr + ROWS
    for r in range(first, last + 1):
        for col in range(1, 5):
            c = ws.cell(row=r, column=col); c.border = Border(bottom=thin); c.font = n
            if col > 1:
                c.alignment = Alignment(horizontal="right")
            if col in (2,):
                c.number_format = "0.##"
            if col in (3, 4):
                c.number_format = "#,##0.00"
        ws.cell(row=r, column=4, value=f'=IF(OR(B{r}="",C{r}=""),"",B{r}*C{r})')
    ws.row_dimensions  # noqa
    t = last + 2
    rows = (("Subtotal", f"=SUM(D{first}:D{last})"), ("Discount", 0), ("Tax rate %", 0), ("Tax", f"=ROUND((D{t}-D{t+1})*D{t+2}/100,2)"), ("Shipping", 0), ("TOTAL DUE", f"=D{t}-D{t+1}+D{t+3}+D{t+4}"))
    for i, (lab, val) in enumerate(rows):
        r = t + i
        ws[f"C{r}"] = lab; ws[f"C{r}"].alignment = Alignment(horizontal="right")
        ws[f"D{r}"] = val; ws[f"D{r}"].number_format = "0.##" if lab == "Tax rate %" else "#,##0.00"; ws[f"D{r}"].alignment = Alignment(horizontal="right")
        last_row = lab == "TOTAL DUE"
        ws[f"C{r}"].font = b if last_row else g; ws[f"D{r}"].font = Font(name="Arial", size=12 if last_row else 10, bold=last_row, color=INK)
        if last_row:
            for col in "CD":
                ws[f"{col}{r}"].fill = PatternFill("solid", fgColor="ECFDF5")
    nr = t + len(rows) + 1
    ws[f"A{nr}"] = "HOW TO PAY"; ws[f"A{nr}"].font = Font(name="Arial", size=8, bold=True, color=GREY)
    ws[f"A{nr+1}"] = "[Bank name, account name, account number / IBAN, SWIFT, or a payment link]"; ws[f"A{nr+1}"].font = n
    ws[f"A{nr+3}"] = "Payment is due by the due date above. Please use the invoice number as the payment reference."; ws[f"A{nr+3}"].font = g
    ws[f"A{nr+5}"] = "Free template from invoice-gen.net. Make invoices online: https://invoice-gen.net"; ws[f"A{nr+5}"].font = Font(name="Arial", size=8, color="94A3B8")
    ws.print_area = f"A1:D{nr+5}"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4; ws.page_setup.fitToWidth = 1; ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins = PageMargins(left=0.6, right=0.6, top=0.6, bottom=0.6)
    ws.sheet_view.showGridLines = False
    f = os.path.join(OUT, "invoice-template.xlsx"); wb.save(f); return f


def pdf(docx_path):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", OUT, docx_path], check=True, capture_output=True)
    src = os.path.join(OUT, "invoice-template.pdf")
    dst = os.path.join(OUT, "blank-invoice-template.pdf")
    os.replace(src, dst)
    return dst


if __name__ == "__main__":
    w = word(); x = excel(); p = pdf(w)
    for f in (w, x, p):
        print("wrote", f, os.path.getsize(f), "bytes")
