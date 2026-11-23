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

from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle)

from Modules.Constants.enums import Authority

# ============================== Colors ============================== #
PRIMARY = colors.HexColor("#1F3A5F") # Dark Blue
ACCENT = colors.HexColor("#2E86AB") # Dark Blue (brighter)
LIGHT = colors.HexColor("#F2F5F9") # White
TINT = colors.HexColor("#DCEBF5") # Light Cyan
GRID = colors.HexColor("#C9D3DF") # Dark Cyan
MUTED = colors.HexColor("#6B7A8C") # Very Dark Cyan
GREEN = colors.HexColor("#2E9E5B") # Green
RED = colors.HexColor("#D64545") # Red
LIGHT_RED = colors.HexColor("#fdefef") # Light Red
LIGHT_BLUE = colors.HexColor("#eef5fa") # Light Blue

# ============================== Style ============================== #
_styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=_styles["Heading1"], fontSize=20, textColor=PRIMARY, spaceAfter=2)
H2 = ParagraphStyle("H2", parent=_styles["Heading2"], fontSize=13, textColor=PRIMARY, spaceBefore=12, spaceAfter=6)
H3 = ParagraphStyle("H3", parent=_styles["Heading3"], fontSize=10.5, textColor=ACCENT, spaceBefore=6, spaceAfter=4)
BODY = ParagraphStyle("Body", parent=_styles["Normal"], fontSize=9, leading=12)
NOTE = ParagraphStyle("Note", parent=BODY, textColor=MUTED, fontSize=8.5)

# ============================== Sizes ============================== #
"""
Determine sizes of A4 page
"""
PAGE_W, PAGE_H = A4
MARGIN = 18 * mm
CONTENT_W = PAGE_W - 2 * MARGIN

# ============================== Enum ============================== #
PHASE_TYPES = {"T": "Traffic", "P": "Pedestrian", "B": "Bus"}
DECISION_TYPES = {"abs": "Absolute", "dur": "Duration"}
DAYS = ["sunday", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday"]


# ============================== Public API ============================== #
def build_pdf_report(json_data, output_path, author, title="Traffic Signal Controller Report"):
    """
    Create the pdf report from the json data and save in the given path.

    :param json_data: The raw data as is came from the AI agent
    :param output_path: Path to save the pdf report
    :param title: Main title of the report
    """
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
    for section in (_phases, _intergreen, _stages, _transitions, _plans, _schedule, _detectors):
        story.extend(section(json_data))

    if author == Authority.NTA:
        story.extend(_nta_parameters(json_data))

    # create decoration for the header and footer
    page = _decorate(title + " aabbbaa", authority)

    doc.build(story, onFirstPage=page, onLaterPages=page)
    return output_path

# ============================== Create ============================== #
def _junction_info(data):
    """
    Create table with general information about the junction

    :param data: raw json data
    """
    j = data.get("junction", {})

    authority_value     = j.get("authority", "-")
    planning_value      = j.get("planning_date", "-")
    number_of_sg        = str(len(data.get("signal_groups", [])))
    last_update_value   = j.get("last_update", "-")
    number_of_stages    = str(len(data.get("stages", [])))
    number_of_plans     = str(len(data.get("plans", [])))

    rows = [
        ["Authority", authority_value  , "Planning date", planning_value],
        ["signal_groups"   , number_of_sg     , "Last update"  , last_update_value],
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
    """
    Create table with information about the phases

    :param data: raw json data
    """
    phases = data.get("signal_groups", [])
    if not phases:
        return _section("signal_groups", _empty("No phases defined."))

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
    tbl = _table(rows, [30 * mm, 45 * mm, 35 * mm, 30 * mm], True, extra)
    return _section("signal_groups", tbl)

def _intergreen(data):
    matrix = data.get("intergreen_matrix", [])
    if not matrix:
        return _section("Intergreen Matrix", _empty("No intergreen values defined."))

    # data
    names = _get_sg_names(data)
    matrix_dict = {(frm, to): val for frm, to, val in matrix}
    phase_types = {p["name"]: p.get("type") for p in data.get("signal_groups", [])}  # {"1": "T", "a": "P", ...}

    # functions
    def is_ped_pair(frm, to):
        """Both phases are pedestrian phases (type "P")."""
        return phase_types.get(frm) == "P" and phase_types.get(to) == "P"

    # create the data of the table
    rows_data = [["From \\ To"] + names] # The first row
    for from_sg in names:
        row = [from_sg]
        for to_sg in names:
            if (from_sg, to_sg) in matrix_dict:
                row.append(matrix_dict[(from_sg, to_sg)])  # Append the value of the cell
            elif from_sg != to_sg and is_ped_pair(from_sg, to_sg):
                row.append("-")                     # Pedestrian -> pedestrian, Append '-'
            else:
                row.append("")                      # Empty cell
        rows_data.append(row)

    # Set general style for the table
    extra = [
        ("BACKGROUND", (0, 1), (0, -1), PRIMARY), # Set background for the first column so it will look like vertical header
        ("TEXTCOLOR", (0, 1), (0, -1), colors.white), # Set text color for the first column (vertical header)
        ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"), # Set font for the first column (vertical header)
        ("ROWBACKGROUNDS", (1, 1), (-1, -1), [colors.white]), # Set background color for the cells in the table
    ]

    # Set style depend on the cell
    for r, frm in enumerate(names, 1):
        for c, to in enumerate(names, 1):
            if frm == to:
                # Color the diagonal
                extra.append(("BACKGROUND", (c, r), (c, r), colors.HexColor("#E3E7EC")))
            elif (frm, to) in matrix_dict:
                # Color the cell
                # extra.append(("BACKGROUND", (c, r), (c, r), LIGHT_BLUE))
                extra.append(("FONTNAME", (c, r), (c, r), "Helvetica-Bold"))
            elif is_ped_pair(frm, to):
                # Color pedestrian -> pedestrian cell
                extra.append(("BACKGROUND", (c, r), (c, r), LIGHT_RED))

    #
    cell_width = min(16 * mm, (CONTENT_W - 22 * mm) / max(len(names), 1))
    table = _table(rows_data, [22 * mm] + [cell_width] * len(names), extra_styles=extra)
    note = _empty("Values in seconds. Rows = phase ending, columns = phase starting.")
    return _section("Intergreen Matrix", table, Spacer(1, 3), note)

def _stages(data):
    """
    Create table with information about the stages

    :param data: raw json data
    """
    stages = data.get("stages", [])
    if not stages:
        return _section("Stages", _empty("No stages defined."))

    # Create list that each element is a list
    # Each inner list contain the value of the cell in his row
    rows = [["Stage", "Length (s)", "Signal Groups"]]
    for s in stages:
        rows.append([s.get("name", ""), s.get("length", ""), "  ".join(s.get("sg", []))])

    tbl = _table(rows, [30 * mm, 30 * mm, 80 * mm], True)
    return _section("Stages", tbl)

def _transitions(data):
    """
    Create table with information about the transitions

    :param data: raw json data
    """
    transitions = data.get("transitions", [])
    if not transitions:
        return _section("Transitions", _empty("No transitions defined."))

    # create the data for the table
    table_data = [["From", "To", "Length (s)", "Sg off (time)", "Sg on (time)"]]
    for tr in transitions:
        table_data.append([
            tr.get("from", ""),
            tr.get("to", ""),
            tr.get("length", ""),
            ", ".join(f"{e['sg']}({e['time']})" for e in tr.get("sg_off", [])), # b (8), c (0), d (9)
            ", ".join(f"{e['sg']}({e['time']})" for e in tr.get("sg_on", [])),
        ])

    out = _section("Transitions",
                   _table(table_data, [20 * mm, 20 * mm, 22 * mm, 54 * mm, 58 * mm], True),
                   Spacer(1, 4),
                   _empty("Diagrams below: <font color='#2E9E5B'><b>green</b></font> = phase on, "
                          "<font color='#D64545'><b>red</b></font> = phase off, along the transition time (s)."))
    for tr in transitions:
        title = f"{tr.get('from', '?')} &rarr; {tr.get('to', '?')}  ({tr.get('length', '?')} s)"
        out.append(KeepTogether([Paragraph(title, H3), _transition_diagram(tr)]))
    return out

def _transition_diagram(tr):
    """Signal-group diagram: one bar per phase, green = on, red = off, along the transition time."""
    length = max(int(tr.get("length", 0)), 1)
    events = [(e["sg"], "off", e["time"]) for e in tr.get("sg_off", [])]
    events += [(e["sg"], "on", e["time"]) for e in tr.get("sg_on", [])]

    label_w, bar_h, gap, axis_h = 0 * mm, 9, 5, 16
    width = CONTENT_W # diagram width
    second_width = (width - label_w - 6) / length # number of points for each second (bar)
    diagram_height = axis_h + len(events) * (bar_h + gap) + 4 # diagram height
    d = Drawing(width, diagram_height) # create diagram

    #
    for i, (phase, kind, on_off_time) in enumerate(events):
        y = diagram_height - (i + 1) * (bar_h + gap) # bottom of this phase's bar

        phase_label = String(label_w - 6, y + 2, f"{phase}", fontName="Helvetica-Bold", fontSize=9, textAnchor="end", fillColor=PRIMARY)
        d.add(phase_label)

        first, second = (GREEN, RED) if kind == "off" else (RED, GREEN)
        if on_off_time > 0:
            """
            Draw bars until the turn on/off
            """
            #          |   x   | y|           width           |height| color to fill  |  border color   |
            rect = Rect(label_w, y, on_off_time * second_width, bar_h, fillColor=first, strokeColor=None)
            d.add(rect)
        if on_off_time < length:
            """
            Draw bars after sg turned on/off
            """
            #          |                x                   | y|                width               |height|  color to fill  |  border color     |
            rect = Rect(label_w + on_off_time * second_width, y, (length - on_off_time) * second_width, bar_h, fillColor=second, strokeColor=None)
            d.add(rect)
        if on_off_time == length:
            """
            Draw triangle in the end of the row in case the turning on/off was in the end
            """
            x_end = label_w + length * second_width  # right edge of the bar

            # thin vertical line in the "next" color at the end of the bar
            d.add(Line(x_end, y, x_end, y + bar_h, strokeColor=second, strokeWidth=2))

            # small arrow pointing right: "changes in the next second"
            arrow_w = bar_h * 0.6
            arrow = Polygon([x_end + 2, y,
                             x_end + 2, y + bar_h,
                             x_end + 2 + arrow_w, y + bar_h / 2],
                            fillColor=second, strokeColor=None)
            d.add(arrow)
    # time axis
    axis_y = axis_h - 4
    #          |   x1  |   y1  |              x2               |  y2    |     color        |     thickness  |
    line = Line(label_w, axis_y, label_w + length * second_width, axis_y, strokeColor=MUTED, strokeWidth=0.6)
    d.add(line)

    # Determine the number of steps
    if length <= 20:
        step = 1
    elif length <= 40:
        step = 2
    else:
        step = 5

    #
    for s in range(0, length + 1, step):
        x = label_w + s * second_width
        #         |x1|  y1  |x2|    y2     |         color    |    thickness    |
        d.add(Line(x, axis_y, x, axis_y - 3, strokeColor=MUTED, strokeWidth=0.6)) # write ↓ from the line to the number
        #           |x|     y      | value |      font           |    size  |        center       |       color     |
        d.add(String(x, axis_y - 11, str(s), fontName="Helvetica", fontSize=7, textAnchor="middle", fillColor=MUTED)) # Write  the number of the axis
        if 0 < s < length:
            #         |x1|    y1    |x2|      y2       |          color          |    thickness    |
            d.add(Line(x, axis_y + 2, x, diagram_height, strokeColor=colors.white, strokeWidth=0.5)) # write '|' the white columns
    return d

def _plans(data):
    """
    Create a small tables for the plans data

    :param data: raw json data
    """
    plans = data.get("plans", [])
    if not plans:
        return _section("Plans", _empty("No plans defined."))

    # Data
    out, N = [], 12

    for i in range(0, len(plans), N):
        # Get the next N elements
        part = plans[i:i + N]

        # Create the data for the table
        rows = [["Plan"] + [p["number"] for p in part], # First row
                ["Cycle (s)"] + [p.get("cycle", "") for p in part]] # Second row

        # Determine the column width
        column_width = (CONTENT_W - 24 * mm) / len(part)
        column_width = min(column_width, 14 * mm)

        #                |data|        total column width             |      bold      |
        out.append(_table(rows, [24 * mm] + [column_width] * len(part), True))
        out.append(Spacer(1, 4))

    return _section("Plans", *out)

def _schedule(data):
    # Get data and validate
    schedule_data = data.get("schedule", {})
    days_json, tables_json = schedule_data.get("days", {}), schedule_data.get("tables", {})
    if not days_json or not tables_json:
        return _section("Weekly Schedule", _empty("No schedule defined."))

    cycles = {p["number"]: p.get("cycle", "") for p in data.get("plans", [])}

    # Which days use each table (in table order of first appearance)
    by_table = {} # {"number of schedule (table)": "name of the day"}
    for day in DAYS:
        if day in days_json:
            table_number = days_json[day]
            by_table.setdefault(table_number, []).append(day) #

    #
    out = []
    for table_num, days_list in by_table.items():
        entries = tables_json.get(table_num, []) # Data(list of dicts from the json) of rows (program & hour)
        rows = [["From", "To", "Plan", "Cycle (s)"]]
        for i, item in enumerate(entries):
            # Add values for a row
            from_value = item["from"]
            to_value = entries[i + 1]["from"] if i + 1 < len(entries) else "24:00" # 'to' time of the program from 00:00 to 24:00
            item_value = item["plan"]
            cycle_value = cycles.get(item["plan"], "-")
            rows.append([from_value, to_value, item_value, cycle_value])

        # Title
        schedule_title = f"{_day_ranges(days_list)}  <font color='#6B7A8C' size='8.5'>(table {table_num})</font>"
        schedule_paragraph = Paragraph(schedule_title, H3)

        # Table
        schedule_table = _table(rows, [30 * mm, 30 * mm, 25 * mm, 30 * mm])

        # Add to output
        block = KeepTogether([schedule_paragraph, schedule_table])
        out.append(block)

    # Return
    return _section("Weekly Schedule", *out)

def _day_ranges(days_with_same_table:list[str]):
    """
    Get the beautiful string of the name of the days

    :param days_with_same_table: list the strings of the name of the days
    """
    idx = sorted(DAYS.index(day_name) for day_name in days_with_same_table) # get the indexes of the days in the same table
    groups = []
    start = idx[0]

    for curr_today, next_day in zip(idx, idx[1:] + [None]):
        if next_day != curr_today + 1:
            start_title = DAYS[start].title()
            groups.append(start_title if start == curr_today else f"{start_title} – {DAYS[curr_today].title()}")
            start = next_day
    return ", ".join(groups)

def _nta_parameters(data):
    """
    NTA parameters in the per-plan format:
        "parameters": [ {"1": [v1, v2, ...]}, {"2": [v1, v2, ...]}, ... ]
    Rows = parameter index, columns = plan numbers.
    """
    raw = data.get("parameters", [])
    MAX_PLANS_PER_TABLE = 12  # more plans than this -> split into several tables

    # Flatten [{"1": [...]}, {"2": [...]}] -> {1: [...], 2: [...]}
    # make dictionary (number_plan, list of data of parameters)
    by_plan = {}
    for item in raw:
        if not isinstance(item, dict):
            continue
        for plan, values in item.items():
            try:
                by_plan[int(plan)] = list(values or [])
            except (TypeError, ValueError):
                continue

    # is exist
    if not by_plan:
        return _section("NTA Parameters", _empty("No parameters defined."))

    # Column order: as in the "plans" section first, then any extra plans
    plan_order = []
    for p in data.get("plans", []):
        try:
            num = int(p.get("number"))
        except (TypeError, ValueError):
            continue
        if num in by_plan and num not in plan_order:
            plan_order.append(num)
    plan_order += sorted(p for p in by_plan if p not in plan_order)

    n_rows = max(len(v) for v in by_plan.values())

    def cell(plan, i):
        vals = by_plan[plan]
        return vals[i] if i < len(vals) else None

    def _param_group(i):
        """Group of the parameter by its index (0-based): 3, then 4, then groups of 3."""
        if i < 3:
            return 0
        if i < 7:
            return 1
        return 2 + (i - 7) // 3

    def _param_color(i):
        # Fixed palette, used in rotation (light colors so the text stays readable)
        PARAM_GROUP_COLORS = [
            colors.HexColor("#DCEBFA"),  # light blue
            colors.HexColor("#FBE3D3"),  # light orange
            colors.HexColor("#DFF2DC"),  # light green
            colors.HexColor("#EDE1F5"),  # light purple
            colors.HexColor("#FFF4C9"),  # light yellow
        ]
        return PARAM_GROUP_COLORS[_param_group(i) % len(PARAM_GROUP_COLORS)]

    flowables = []
    for start in range(0, len(plan_order), MAX_PLANS_PER_TABLE):
        chunk = plan_order[start:start + MAX_PLANS_PER_TABLE]

        rows = [["#"] + [f"P{str(p)}" for p in chunk]] # column name
        style = [
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
        ]

        PARAM_NAMES = ["Var", "Str", "Cycle", "SYmin", "SYmax", "SYtype", "SYoffset"]  # 7 שמות, אפשר להוסיף
        SUB_LABELS = ["Min", "Type", "Max"]

        def _row_label(i):
            if i < len(PARAM_NAMES):
                return PARAM_NAMES[i]
            return SUB_LABELS[(i - len(PARAM_NAMES)) % len(SUB_LABELS)]

        for i in range(n_rows):
            row_vals = [cell(p, i) for p in chunk]
            rows.append([_row_label(i)] + ["" if v is None else str(v) for v in row_vals])
            r = len(rows) - 1
            style.append(("BACKGROUND", (0, r), (-1, r), _param_color(i)))

            # r = len(rows) - 1
            # style.append(("BACKGROUND", (0, r), (-1, r), _param_color(i)))

            # # Highlight rows where the value differs between plans
            # all_vals = {cell(p, i) for p in plan_order}
            # if len(all_vals) > 1:
            #     r = len(rows) - 1
            #     style.append(("BACKGROUND", (1, r), (-1, r), colors.HexColor("#FFF4D6")))

        first_col_width = 12 * mm
        w = (CONTENT_W - first_col_width) / len(chunk)
        width_cols = [first_col_width] + [w] * len(chunk)

        if flowables:
            flowables.append(Spacer(1, 6))
        flowables.append(_table(rows, width_cols, True, style))

    return _section(
        "NTA Parameters",
        *flowables,
        Spacer(1, 3),
        _empty("Columns are plan numbers; rows are parameter index. "
               "Highlighted rows differ between plans."),
    )

def _ta_parameters(data):
    # Get and validate the data
    decisions = data.get("parameters", [])
    if not decisions:
        return _section("NTA Parameters", _empty("No parameters defined."))

    # Get plan numbers
    plan_order = [p["number"] for p in data.get("plans", [])]

    # for d in decisions:
    #     values = d.get("values", [])
    #     for v in values:
    #         if v["plan"] not in plan_order:
    #             plan_order.append(v["plan"])

    # Create the data
    rows = [["Name", "Type"] + [str(p) for p in plan_order]]
    for d in decisions:
        vals = {}
        for v in d.get("values", []):
            plan_number = v["plan"]
            plan_time = v["time"]
            vals[plan_number] = plan_time

        parameter_name = d.get("name", "")
        parameter_type = d.get("type", "")

        rows.append([parameter_name, DECISION_TYPES.get(parameter_type, "Unknown")] + [vals.get(p, "") for p in plan_order])

    first_col_width = 18 * mm
    second_col_width = 20 * mm
    fixed_width = first_col_width + second_col_width

    w = (CONTENT_W - fixed_width) / len(plan_order)
    width_cols = [first_col_width, second_col_width] + [w] * len(plan_order)
    style = [("FONTSIZE", (0, 0), (-1, -1), 8.5)]
    table = _table(rows, width_cols, True, style)

    return _section("Decision Parameters", table, Spacer(1, 3), _empty("Columns are plan numbers; values in seconds."))

def _detectors(data):
    detectors = data.get("detectors", [])
    if not detectors:
        return _section("Detectors", _empty("No detectors defined."))

    keys = []
    for d in detectors:
        for k in d.keys():
            keys.append(k)  # all the keys, including duplicates

    rows = [[k.replace("_", " ").title() for k in keys]]
    for d in detectors:
        rows.append([str(d.get(k, "")) for k in keys])

    return _section("Detectors", _table(rows, [CONTENT_W / len(keys)] * len(keys), True))

# ============================== Helpers ============================== #
def _section(title, *flowables):
    """
    Get the components that needed to for the subject.
    Connect the title with the first component as one component and set all the other components below them

    :param title: Title of the section
    :param flowables: All the components
    """
    small_title = flowables[:1] # tuple of the first object
    objects = flowables[1:] # tuple of the other objects

    title_pargrap = Paragraph(title, H2)
    full_object = KeepTogether([title_pargrap, *small_title])

    return [full_object, *objects]

def _get_sg_names(data):
    """
    Return the list of signal group names.

    :param data: Raw json data
    """
    return [p["name"] for p in data.get("signal_groups", [])]

# def _phase_order(data):
#     """Phase names in the order they appear in 'phases' (+ any extra found in the matrix)."""
#     order = [p["name"] for p in data.get("signal_groups", [])]
#     for frm, to, _ in data.get("intergreen_matrix", []):
#         for name in (frm, to):
#             if name not in order:
#                 order.append(name)
#     return order

def _table(rows, col_widths:list[float]=None, first_col_bold=False, extra_styles=None):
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




