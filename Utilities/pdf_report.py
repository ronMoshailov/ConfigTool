"""
pdf_report.py
-------------
Builds a clean, printable PDF report from a junction JSON file
(phases, intergreen matrix, stages, transitions, plans, schedule, decisions, detectors).

Works on the RAW json (before JsonMananger._fix_* changes it), so it can be used:
    * from code:         build_pdf_report(json_data, "report.pdf")
    * from the terminal: python pdf_report.py junction.json [report.pdf]

Requires: pip install reportlab
"""
from datetime import datetime

from reportlab.graphics.shapes import Drawing, Line, Rect, String
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle)

# ============================== Colors ============================== #
PRIMARY = colors.HexColor("#1F3A5F") # Dark blue
ACCENT = colors.HexColor("#2E86AB") # Dark blue (less)
LIGHT = colors.HexColor("#F2F5F9") # White
TINT = colors.HexColor("#DCEBF5")
GRID = colors.HexColor("#C9D3DF")
MUTED = colors.HexColor("#6B7A8C")
GREEN = colors.HexColor("#2E9E5B")
RED = colors.HexColor("#D64545")

# ============================== Style ============================== #
_styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=_styles["Heading1"], fontSize=20, textColor=PRIMARY, spaceAfter=2)
H2 = ParagraphStyle("H2", parent=_styles["Heading2"], fontSize=13, textColor=PRIMARY, spaceBefore=12, spaceAfter=6)
H3 = ParagraphStyle("H3", parent=_styles["Heading3"], fontSize=10.5, textColor=ACCENT, spaceBefore=6, spaceAfter=4)
BODY = ParagraphStyle("Body", parent=_styles["Normal"], fontSize=9, leading=12)
NOTE = ParagraphStyle("Note", parent=BODY, textColor=MUTED, fontSize=8.5)

# ============================== Sizes ============================== #
PAGE_W, PAGE_H = A4
MARGIN = 18 * mm
CONTENT_W = PAGE_W - 2 * MARGIN

# ============================== Enum ============================== #
PHASE_TYPES = {"T": "Traffic", "P": "Pedestrian", "B": "Bus"}
DECISION_TYPES = {"abs": "Absolute", "dur": "Duration"}
DAYS = ["sunday", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday"]


# ============================== Public API ============================== #
def build_pdf_report(json_data, output_path, title="Traffic Signal Controller Report"):
    authority = json_data.get("junction", {}).get("authority", "")

    doc = SimpleDocTemplate(
        output_path, # Path of the file to save
        pagesize=A4, # The size of the page. A4 = (210*mm,297*mm)
        leftMargin=MARGIN, # Margin space from left
        rightMargin=MARGIN, # Margin space from right
        topMargin=20 * mm, # Margin space from top
        bottomMargin=18 * mm, # Margin space from bottom
        title=title, # Title of the file
        author=authority, # Author
    )

    story = [
        Paragraph(title, H1),
        Paragraph(f"Junction data – {authority}" if authority else "Junction data", NOTE),
        Spacer(1, 8),
        _junction_info(json_data),
    ]
    for section in (_phases, _intergreen, _stages, _transitions, _plans, _schedule, _decisions, _detectors):
        story.extend(section(json_data))

    # create decoration for the header and footer
    page = _decorate(title + " aaaa", authority)

    doc.build(story, onFirstPage=page, onLaterPages=page)
    return output_path

# ============================== Create ============================== #
def _junction_info(data):
    j = data.get("junction", {})

    authority_value     = j.get("authority", "-")
    planning_value      = j.get("planning", "-")
    number_of_sg        = str(len(data.get("phases", [])))
    last_update_value   = j.get("update", "-")
    number_of_stages    = str(len(data.get("stages", [])))
    number_of_plans     = str(len(data.get("plans", [])))

    rows = [
        ["Authority", authority_value  , "Planning date", planning_value],
        ["Phases"   , number_of_sg     , "Last update"  , last_update_value],
        ["Stages"   , number_of_stages , "Plans"        , number_of_plans],
    ]
    col_width = [30 * mm, CONTENT_W / 2 - 30 * mm] * 2

    t = Table(rows, colWidths=col_width, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT), # Background color for all the table
        ("BACKGROUND", (0, 0), (0, -1), TINT), # Background color for the first column
        ("BACKGROUND", (2, 0), (2, -1), TINT), # Background color for the third column
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"), # Font for the first column
        ("FONTNAME", (2, 0), (2, -1), "Helvetica-Bold"), # Font for the third column
        ("TEXTCOLOR", (0, 0), (0, -1), PRIMARY), # Set Color to the text of the first column
        ("TEXTCOLOR", (2, 0), (2, -1), PRIMARY), # Set Color to the text of the third column
        ("FONTSIZE", (0, 0), (-1, -1), 9.5), # Set the font size of all the table
        ("BOX", (0, 0), (-1, -1), 0.6, GRID), # Set frame around the area (thickness, color)
        ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.white), # Set inner lines between the cells (thickness, color)
        ("TOPPADDING", (0, 0), (-1, -1), 5), # Set padding to the top of each cell
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5), # Set padding to the bottom of each cell
    ]))
    return t

def _phases(data):
    phases = data.get("phases", [])
    if not phases:
        return _section("Phases", _empty("No phases defined."))

    # Create list that each element is a list
    # Each inner list contain the value of the cell in his row
    rows = [["Phase", "Type", "Min green (s)", "Main"]]
    for p in phases:
        rows.append([
            p.get("name", ""),
            PHASE_TYPES.get(p.get("type"), p.get("type", "")),
            p.get("min_green", ""),
            "Yes" if p.get("main") else "No",
        ])
    extra = []
    for i, p in enumerate(phases, 1):
        if p.get("main"):
            extra.append(("TEXTCOLOR", (3, i), (3, i), GREEN)) # Set Color to the tex t of the forth column if it's main

    return _section("Phases", _table(rows, [30 * mm, 45 * mm, 35 * mm, 30 * mm], True, extra))

# ============================== Helpers ============================== #
def _section(title, *flowables):
    """Keep a section title together with the first block under it."""
    small_title = flowables[:1] # tuple of the first object
    objects = flowables[1:] # tuple of the other objects

    title_pargrap = Paragraph(title, H2)
    full_object = KeepTogether([title_pargrap, *small_title])

    return [full_object, *objects]





















































# ============================== Helpers ============================== #
def _table(rows, col_widths=None, first_col_bold=False, extra_styles=None):
    """Standard styled table: dark header row, zebra rows, light grid."""
    t = Table(rows, colWidths=col_widths, repeatRows=1, hAlign="LEFT")
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), PRIMARY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("GRID", (0, 0), (-1, -1), 0.4, GRID),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]
    if first_col_bold:
        style.append(("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"))
    if extra_styles:
        style.extend(extra_styles)
    t.setStyle(TableStyle(style))
    return t




def _empty(text):
    return Paragraph(text, NOTE)


def _phase_order(data):
    """Phase names in the order they appear in 'phases' (+ any extra found in the matrix)."""
    order = [p["name"] for p in data.get("phases", [])]
    for frm, to, _ in data.get("intergreen_matrix", []):
        for name in (frm, to):
            if name not in order:
                order.append(name)
    return order


# ============================== Sections ============================== #




def _intergreen(data):
    matrix = data.get("intergreen_matrix", [])
    if not matrix:
        return _section("Intergreen Matrix", _empty("No intergreen values defined."))

    names = _phase_order(data)
    values = {(frm, to): val for frm, to, val in matrix}
    rows = [["From \\ To"] + names]
    for frm in names:
        rows.append([frm] + [values.get((frm, to), "") for to in names])

    extra = [
        ("BACKGROUND", (0, 1), (0, -1), PRIMARY),
        ("TEXTCOLOR", (0, 1), (0, -1), colors.white),
        ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
        ("ROWBACKGROUNDS", (1, 1), (-1, -1), [colors.white]),
    ]
    for r, frm in enumerate(names, 1):
        for c, to in enumerate(names, 1):
            if frm == to:
                extra.append(("BACKGROUND", (c, r), (c, r), colors.HexColor("#E3E7EC")))
            elif (frm, to) in values:
                extra.append(("BACKGROUND", (c, r), (c, r), TINT))
                extra.append(("FONTNAME", (c, r), (c, r), "Helvetica-Bold"))

    cell = min(16 * mm, (CONTENT_W - 22 * mm) / max(len(names), 1))
    table = _table(rows, [22 * mm] + [cell] * len(names), extra_styles=extra)
    note = _empty("Values in seconds. Rows = phase ending, columns = phase starting.")
    return _section("Intergreen Matrix", table, Spacer(1, 3), note)


def _stages(data):
    stages = data.get("stages", [])
    if not stages:
        return _section("Stages", _empty("No stages defined."))
    rows = [["Stage", "Length (s)", "Phases"]]
    for s in stages:
        rows.append([s.get("name", ""), s.get("length", ""), "  ".join(s.get("phases", []))])
    return _section("Stages", _table(rows, [30 * mm, 30 * mm, 80 * mm], True))


def _transition_diagram(tr):
    """Signal-group diagram: one bar per phase, green = on, red = off, along the transition time."""
    length = max(int(tr.get("length", 0)), 1)
    events = [(e["phase"], "off", e["time"]) for e in tr.get("phases_off", [])]
    events += [(e["phase"], "on", e["time"]) for e in tr.get("phases_on", [])]

    label_w, bar_h, gap, axis_h = 18 * mm, 9, 5, 16
    width = CONTENT_W
    scale = (width - label_w - 6) / length
    height = axis_h + len(events) * (bar_h + gap) + 4
    d = Drawing(width, height)

    for i, (phase, kind, t) in enumerate(events):
        y = height - (i + 1) * (bar_h + gap)
        t = max(0, min(t, length))
        d.add(String(label_w - 6, y + 2, f"{phase}", fontName="Helvetica-Bold",
                     fontSize=9, textAnchor="end", fillColor=PRIMARY))
        first, second = (GREEN, RED) if kind == "off" else (RED, GREEN)
        if t > 0:
            d.add(Rect(label_w, y, t * scale, bar_h, fillColor=first, strokeColor=None))
        if t < length:
            d.add(Rect(label_w + t * scale, y, (length - t) * scale, bar_h,
                       fillColor=second, strokeColor=None))

    # time axis
    axis_y = axis_h - 4
    d.add(Line(label_w, axis_y, label_w + length * scale, axis_y, strokeColor=MUTED, strokeWidth=0.6))
    step = 1 if length <= 20 else 2 if length <= 40 else 5
    for s in range(0, length + 1, step):
        x = label_w + s * scale
        d.add(Line(x, axis_y, x, axis_y - 3, strokeColor=MUTED, strokeWidth=0.6))
        d.add(String(x, axis_y - 11, str(s), fontName="Helvetica", fontSize=7, textAnchor="middle", fillColor=MUTED))
        if 0 < s < length:
            d.add(Line(x, axis_y + 2, x, height, strokeColor=colors.white, strokeWidth=0.5))
    return d


def _transitions(data):
    transitions = data.get("transitions", [])
    if not transitions:
        return _section("Transitions", _empty("No transitions defined."))

    summary = [["From", "To", "Length (s)", "Phases off (time)", "Phases on (time)"]]
    for tr in transitions:
        summary.append([
            tr.get("from", ""), tr.get("to", ""), tr.get("length", ""),
            ", ".join(f"{e['phase']} ({e['time']})" for e in tr.get("phases_off", [])),
            ", ".join(f"{e['phase']} ({e['time']})" for e in tr.get("phases_on", [])),
        ])
    out = _section("Transitions",
                   _table(summary, [20 * mm, 20 * mm, 22 * mm, 54 * mm, 58 * mm], True),
                   Spacer(1, 4),
                   _empty("Diagrams below: <font color='#2E9E5B'><b>green</b></font> = phase on, "
                          "<font color='#D64545'><b>red</b></font> = phase off, along the transition time (s)."))
    for tr in transitions:
        title = f"{tr.get('from', '?')} &rarr; {tr.get('to', '?')}  ({tr.get('length', '?')} s)"
        out.append(KeepTogether([Paragraph(title, H3), _transition_diagram(tr)]))
    return out


def _plans(data):
    plans = data.get("plans", [])
    if not plans:
        return _section("Plans", _empty("No plans defined."))
    # Wide layout: plans as columns, two rows (number / cycle), split if many plans
    out, chunk = [], 12
    for i in range(0, len(plans), chunk):
        part = plans[i:i + chunk]
        rows = [["Plan"] + [p["number"] for p in part],
                ["Cycle (s)"] + [p.get("cycle", "") for p in part]]
        w = (CONTENT_W - 24 * mm) / len(part)
        out.append(_table(rows, [24 * mm] + [min(w, 14 * mm)] * len(part), True))
        out.append(Spacer(1, 4))
    return _section("Plans", *out)


def _day_ranges(days_with_same_table):
    """['sunday','monday',...] -> 'Sunday – Thursday' when consecutive."""
    idx = sorted(DAYS.index(d) for d in days_with_same_table)
    groups, start = [], idx[0]
    for a, b in zip(idx, idx[1:] + [None]):
        if b != a + 1:
            groups.append(DAYS[start].title() if start == a else f"{DAYS[start].title()} – {DAYS[a].title()}")
            start = b
    return ", ".join(groups)


def _schedule(data):
    sched = data.get("schedule", {})
    days, tables = sched.get("days", {}), sched.get("tables", {})
    if not days or not tables:
        return _section("Weekly Schedule", _empty("No schedule defined."))

    cycles = {p["number"]: p.get("cycle", "") for p in data.get("plans", [])}

    # Which days use each table (in table order of first appearance)
    by_table = {}
    for day in DAYS:
        if day in days:
            by_table.setdefault(days[day], []).append(day)

    out = []
    for table_id, day_list in by_table.items():
        entries = tables.get(table_id, [])
        rows = [["From", "To", "Plan", "Cycle (s)"]]
        for i, item in enumerate(entries):
            to = entries[i + 1]["from"] if i + 1 < len(entries) else "24:00"
            rows.append([item["from"], to, item["plan"], cycles.get(item["plan"], "-")])
        block = [Paragraph(f"{_day_ranges(day_list)}  <font color='#6B7A8C' size='8.5'>(table {table_id})</font>", H3),
                 _table(rows, [30 * mm, 30 * mm, 25 * mm, 30 * mm])]
        out.append(KeepTogether(block))
    return _section("Weekly Schedule", *out)


def _decisions(data):
    decisions = data.get("decisions", [])
    if not decisions:
        return _section("Decision Parameters", _empty("No decision parameters defined."))

    plan_order = [p["number"] for p in data.get("plans", [])]
    for d in decisions:
        for v in d.get("values", []):
            if v["plan"] not in plan_order:
                plan_order.append(v["plan"])

    rows = [["Name", "Type"] + [str(p) for p in plan_order]]
    for d in decisions:
        vals = {v["plan"]: v["time"] for v in d.get("values", [])}
        rows.append([d.get("name", ""), DECISION_TYPES.get(d.get("type"), d.get("type", ""))]
                    + [vals.get(p, "") for p in plan_order])

    fixed = 18 * mm + 20 * mm
    w = (CONTENT_W - fixed) / max(len(plan_order), 1)
    table = _table(rows, [18 * mm, 20 * mm] + [w] * len(plan_order), True,
                   [("FONTSIZE", (0, 0), (-1, -1), 8.5)])
    return _section("Decision Parameters", table, Spacer(1, 3),
                    _empty("Columns are plan numbers; values in seconds."))


def _detectors(data):
    detectors = data.get("detectors", [])
    if not detectors:
        return _section("Detectors", _empty("No detectors defined."))
    keys = list(dict.fromkeys(k for d in detectors for k in d.keys()))
    rows = [[k.replace("_", " ").title() for k in keys]]
    for d in detectors:
        rows.append([str(d.get(k, "")) for k in keys])
    return _section("Detectors", _table(rows, [CONTENT_W / len(keys)] * len(keys), True))


# ============================== Page decoration ============================== #
def _decorate(title, subtitle):
    generated = datetime.now().strftime("%d.%m.%Y %H:%M")

    def on_page(canvas, doc):
        """
        Draw the page decoration: a top band with title and subtitle,
        and a footer with a separator line, generation time and page number.

        Called automatically by ReportLab once for every page.

        :param canvas: The canvas to draw on.
                       Coordinates are in points, origin (0, 0) at the bottom-left corner.
        :param doc: The document to draw on.
        """
        canvas.saveState()
        # top band
        canvas.setFillColor(PRIMARY) # set primary color to used
        canvas.rect(0, PAGE_H - 12 * mm, PAGE_W, 12 * mm, stroke=0, fill=1)
        canvas.setFillColor(colors.white)
        canvas.setFont("Helvetica-Bold", 10)
        canvas.drawString(MARGIN, PAGE_H - 7.8 * mm, title)
        canvas.setFont("Helvetica", 9)
        canvas.drawRightString(PAGE_W - MARGIN, PAGE_H - 7.8 * mm, subtitle)
        # footer
        canvas.setStrokeColor(GRID)
        canvas.line(MARGIN, 12 * mm, PAGE_W - MARGIN, 12 * mm)
        canvas.setFillColor(MUTED)
        canvas.setFont("Helvetica", 8)
        canvas.drawString(MARGIN, 8 * mm, f"Generated {generated}")
        canvas.drawRightString(PAGE_W - MARGIN, 8 * mm, f"Page {doc.page}")
        canvas.restoreState()

    return on_page



