# pip install graphviz   (+ התקנת Graphviz עצמה במחשב)
from graphviz import Digraph

# ====================================================================
# 1. הנתונים
# ====================================================================
START = "A"     # מצב ההתחלה. כל מעבר חזרה ל-A = סוף ענף

# מצבים (עיגולים):  מזהה -> (טקסט, תווית SP)
STATES = {
    "A":    ("A",  ""),
    "B":    ("B",  "SP2"),
    "B1":   ("B1", "SP3"),
    "C_a":  ("C",  "SP6"),
    "C_m":  ("C",  "SP5"),
    "C_r":  ("C",  "SP5"),
    "D_a":  ("D",  "SP7"),
    "D_b":  ("D",  "SP7"),
    "E_a":  ("E",  "SP4"),
    "E_m":  ("E",  "SP4"),
    "E_r":  ("E",  "SP4"),
}

# נקודות החלטה (מעוינים):  מזהה -> (טקסט, סוג)
#   P = ירוק,  D = כחול,  E = ורוד (עם לולאה)
DECISIONS = {
    "E1": ("E1", "E"), "E2": ("E2", "E"),
    # עמודה שמאלית
    "Pa_b": ("Pa_b", "P"), "Pb_e": ("Pb_e", "P"), "D4": ("D4", "D"),
    "Pb": ("Pb", "P"), "Pf_e": ("Pf_e", "P"), "Pe_f": ("Pe_f", "P"),
    "D3": ("D3", "D"), "Pe": ("Pe", "P"), "Pa": ("Pa", "P"), "Pf": ("Pf", "P"),
    "E3_a": ("E3", "E"), "Pa_a": ("Pa", "P"), "Pf_a": ("Pf", "P"),
    "E3_b": ("E3", "E"),
    # עמודה אמצעית
    "Pa_m": ("Pa", "P"), "E4_m": ("E4", "E"), "Pfe_m": ("Pf_e", "P"),
    "Pf_m": ("Pf", "P"), "D3_m": ("D3", "D"), "E3_m1": ("E3", "E"),
    "E3_m2": ("E3", "E"),
    # עמודה ימנית
    "E4_r": ("E4", "E"), "Pfe_r": ("Pf_e", "P"), "Pf_r": ("Pf", "P"),
    "D3_r": ("D3", "D"), "E3_r1": ("E3", "E"), "E3_r2": ("E3", "E"),
}

# מעברים: (מקור, יעד, סימן)
#   "+" = יציאה ימינה,  "-" = יציאה למטה,  "" = מעבר ממצב
#   מעבר ל-A = סוף ענף (המספר מחושב אוטומטית)
#   מעויין E עם "+" לעצמו = לולאה
TRANSITIONS = [
    ("A", "E1", ""),
    ("E1", "E1", "+"), ("E1", "E2", "-"),
    ("E2", "E1", "+"), ("E2", "Pa_b", "-"),

    # עמודה שמאלית
    ("Pa_b", "B", "+"),    ("Pa_b", "Pb_e", "-"),
    ("Pb_e", "B", "+"),    ("Pb_e", "D4", "-"),
    ("D4", "Pa_m", "+"),   ("D4", "Pb", "-"),
    ("Pb", "Pa_m", "+"),   ("Pb", "Pf_e", "-"),
    ("Pf_e", "E_a", "+"),  ("Pf_e", "Pe_f", "-"),
    ("Pe_f", "E_a", "+"),  ("Pe_f", "D3", "-"),
    ("D3", "C_a", "+"),    ("D3", "Pe", "-"),
    ("Pe", "C_a", "+"),    ("Pe", "Pa", "-"),
    ("Pa", "D_a", "+"),    ("Pa", "Pf", "-"),
    ("Pf", "D_a", "+"),    ("Pf", "A", "-"),
    ("D_a", "A", ""),

    ("C_a", "E3_a", ""),
    ("E3_a", "E3_a", "+"), ("E3_a", "Pa_a", "-"),
    ("Pa_a", "D_b", "+"),  ("Pa_a", "Pf_a", "-"),
    ("Pf_a", "D_b", "+"),  ("Pf_a", "A", "-"),
    ("D_b", "A", ""),

    ("E_a", "E3_b", ""),
    ("E3_b", "E3_b", "+"), ("E3_b", "A", "-"),

    # עמודה אמצעית
    ("Pa_m", "B", "+"),    ("Pa_m", "B1", "-"),
    ("B1", "E4_m", ""),
    ("E4_m", "E4_m", "+"), ("E4_m", "Pfe_m", "-"),
    ("Pfe_m", "E_m", "+"), ("Pfe_m", "Pf_m", "-"),
    ("Pf_m", "E_m", "+"),  ("Pf_m", "D3_m", "-"),
    ("D3_m", "C_m", "+"),  ("D3_m", "A", "-"),
    ("C_m", "E3_m1", ""),
    ("E3_m1", "E3_m1", "+"), ("E3_m1", "A", "-"),
    ("E_m", "E3_m2", ""),
    ("E3_m2", "E3_m2", "+"), ("E3_m2", "A", "-"),

    # עמודה ימנית
    ("B", "E4_r", ""),
    ("E4_r", "E4_r", "+"), ("E4_r", "Pfe_r", "-"),
    ("Pfe_r", "E_r", "+"), ("Pfe_r", "Pf_r", "-"),
    ("Pf_r", "E_r", "+"),  ("Pf_r", "D3_r", "-"),
    ("D3_r", "C_r", "+"),  ("D3_r", "A", "-"),
    ("C_r", "E3_r1", ""),
    ("E3_r1", "E3_r1", "+"), ("E3_r1", "A", "-"),
    ("E_r", "E3_r2", ""),
    ("E3_r2", "E3_r2", "+"), ("E3_r2", "A", "-"),
]


# ====================================================================
# 2. מספור הענפים
#    סורקים מ-A, בכל צומת קודם "+" ואחר כך "-".
#    כל חזרה ל-A מקבלת את המספר הבא, לפי סדר הגילוי.
#    כך ענף 1 הוא הימני ביותר, כמו בתרשים המקורי.
# ====================================================================
def number_branches():
    out = {}
    for t in TRANSITIONS:
        out.setdefault(t[0], []).append(t)
    order = {"+": 0, "": 1, "-": 2}

    branch_of = {}      # (מקור, סימן) -> מספר ענף
    visited = set()
    counter = 0

    def visit(node):
        nonlocal counter
        if node in visited:
            return
        visited.add(node)
        for src, dst, sign in sorted(out.get(node, []), key=lambda t: order[t[2]]):
            if src == dst:                       # לולאה, לא ממשיכים
                continue
            if dst == START:                     # חזרה ל-A = סוף ענף
                counter += 1
                branch_of[(src, sign)] = counter
            else:
                visit(dst)

    visit(START)
    return branch_of


# ====================================================================
# 3. ציור
# ====================================================================
GREEN, BLUE, PINK, LOOP = "#2e8b2e", "#1f3fd1", "#e020d8", "#8b0000"
COLOR = {"P": GREEN, "D": BLUE, "E": PINK}


def build_diagram() -> Digraph:
    branch_of = number_branches()
    n_branches = len(branch_of)

    g = Digraph("flow")
    g.attr(rankdir="TB", splines="ortho", nodesep="0.35", ranksep="0.3")
    g.attr("node", fontname="DejaVu Sans Bold", fontsize="10")
    g.attr("edge", arrowsize="0.6")

    # ריבוע ההתחלה
    g.node("start", "התחלה", shape="box", style="filled",
           fillcolor="#eeeeee", penwidth="1.5")
    g.edge("start", START, weight="10")

    # מצבים (עיגולים)
    for sid, (label, sp) in STATES.items():
        extra = {"xlabel": f'<<font color="{BLUE}" point-size="12">{sp}</font>>'} if sp else {}
        g.node(sid, label, shape="circle", style="filled", fillcolor="#f0fff0",
               color=GREEN, penwidth="2", width="0.45", fixedsize="true", **extra)

    # נקודות החלטה (מעוינים)
    for did, (label, kind) in DECISIONS.items():
        g.node(did, label, shape="diamond", color=COLOR[kind], fontcolor=COLOR[kind],
               penwidth="2", width="1", height="0.55", fixedsize="true")

    # ריבועי סיום 1..N
    for i in range(1, n_branches + 1):
        g.node(f"end{i}", str(i), shape="box", style="filled", fillcolor="#f7f3d0",
               color="#8a8a50", fontcolor="#6a6a30", fontname="DejaVu Sans Oblique",
               width="0.4", height="0.35", fixedsize="true")

    # מעברים
    for src, dst, sign in TRANSITIONS:
        if src == dst:                                           # לולאה
            g.edge(src, dst, xlabel="לולאה", color=LOOP,
                   fontcolor=LOOP, fontsize="8")
            continue

        if dst == START:                                         # סוף ענף
            dst = f"end{branch_of[(src, sign)]}"

        attrs = {}
        if sign == "+":
            attrs = dict(tailport="e", taillabel="+", fontcolor=GREEN, fontsize="11")
            if dst in DECISIONS and DECISIONS[dst][1] == "E":     # "+" שחוזר ל-E קודם (E2 -> E1)
                # עוברים דרך נקודת עזר מימין, כדי שהקו יעלה בצד ימין כמו במקור
                bend = f"bend_{src}"
                g.node(bend, "", shape="point", width="0.01")
                with g.subgraph() as s:
                    s.attr(rank="same")
                    s.node(src)
                    s.node(bend)
                g.edge(src, bend, arrowhead="none", taillabel="+",
                       fontcolor=GREEN, fontsize="11", color=LOOP)
                g.edge(bend, dst, color=LOOP, constraint="false")
                continue
        elif sign == "-":
            attrs = dict(tailport="s", taillabel="−", fontcolor=GREEN,
                         fontsize="11", weight="10")
        else:
            attrs = dict(weight="10")
        g.edge(src, dst, **attrs)

    # כל ריבועי הסיום בשורה אחת בתחתית: N..1 משמאל לימין
    ends = [f"end{i}" for i in range(n_branches, 0, -1)]
    with g.subgraph() as s:
        s.attr(rank="sink")
        for e in ends:
            s.node(e)
    for a, b in zip(ends, ends[1:]):
        g.edge(a, b, style="invis")

    return g


if __name__ == "__main__":
    # הדפסת הענפים לבדיקה
    for (src, sign), num in sorted(number_branches().items(), key=lambda x: x[1]):
        print(f"ענף {num:2}: יוצא מ-{src} {sign}")
    path = build_diagram().render("flow", format="png", cleanup=True)
    print("נוצר:", path)