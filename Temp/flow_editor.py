"""
Flow editor for traffic-signal junction JSON files (PyQt6).

Run:
    pip install PyQt6
    python flow_editor.py [path/to/junction.json]

If no path is given, the editor tries to open flow_example.json next to this script.

The JSON "flow" section looks like:
    "flow": {
        "start": "A",
        "exits": {
            "<stage>": [ <step>, <step>, ... ]
        }
    }
A step is one of:
    {"param": "ET1"}                                   wait on a parameter (SY / FO / ET)
    {"if": "Pb_c", "then": [...], "else": [...]}      detector check (+ branch / - branch)
    {"goto": "B"}  or  {"goto": "A", "branch": 1}     move to the next stage (always last)
No classes are used for the data: everything stays plain dicts and lists.
"""

import json
import os
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QBrush, QColor, QKeySequence
from PyQt6.QtWidgets import (
    QApplication, QComboBox, QFileDialog, QHBoxLayout, QHeaderView,
    QInputDialog, QLabel, QListWidget, QMainWindow, QMenu, QMessageBox,
    QPlainTextEdit, QPushButton, QSplitter, QTableWidget, QTableWidgetItem,
    QTabWidget, QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget,
)

STEP_ROLE = Qt.ItemDataRole.UserRole        # dict of the step (without then/else)
KIND_ROLE = Qt.ItemDataRole.UserRole + 1    # "step" / "then" / "else"

DETECTOR_TYPES = ["DDetector", "EDetector", "DEDetector", "TPDetector", "QDetector", "new"]

GREEN = QBrush(QColor("#1b7f3a"))

# Unicode bidi marks: keep Hebrew lines right-to-left and Latin names (Pb_c, eqA...) intact
RLM = "\u200f"
LRM = "\u200e"


def ltr(text):
    """Wrap a Latin name so it is not reordered inside a Hebrew line."""
    return f"{LRM}{text}{LRM}"


def rtl(text):
    """Force a line to be laid out right-to-left even if it starts with a Latin name."""
    return f"{RLM}{text}"
RED = QBrush(QColor("#b3261e"))


# ----------------------------------------------------------------------------
# Pure data helpers (dict <-> tree, analysis, validation)
# ----------------------------------------------------------------------------

def step_text(step):
    if "param" in step:
        return rtl(f"⏱ פרמטר {ltr(step['param'])}")
    if "if" in step:
        return rtl(f"◆ גלאי {ltr(step['if'])}")
    text = f"⬅ מעבר לשלב {ltr(step['goto'])}"
    if step.get("branch"):
        text += f" (ענף {step['branch']})"
    return rtl(text)


def make_step_item(step):
    item = QTreeWidgetItem([step_text(step)])
    item.setData(0, KIND_ROLE, "step")
    item.setData(0, STEP_ROLE, {k: v for k, v in step.items() if k not in ("then", "else")})
    return item


def make_branch_item(positive):
    item = QTreeWidgetItem([rtl("עובד (+)") if positive else rtl("לא עובד (−)")])
    item.setData(0, KIND_ROLE, "then" if positive else "else")
    item.setForeground(0, GREEN if positive else RED)
    return item


def steps_to_items(steps, container):
    for step in steps:
        item = make_step_item(step)
        container.addChild(item)
        if "if" in step:
            plus, minus = make_branch_item(True), make_branch_item(False)
            item.addChild(plus)
            item.addChild(minus)
            steps_to_items(step.get("then", []), plus)
            steps_to_items(step.get("else", []), minus)


def items_to_steps(container):
    steps = []
    for i in range(container.childCount()):
        item = container.child(i)
        if item.data(0, KIND_ROLE) != "step":
            continue
        step = dict(item.data(0, STEP_ROLE))
        if "if" in step:
            step["then"] = items_to_steps(item.child(0))
            step["else"] = items_to_steps(item.child(1))
        steps.append(step)
    return steps


def collect_paths(steps, path, out):
    """Every route through a stage's exit tree -> (target, branch, [(detector, active)])."""
    for step in steps:
        if "if" in step:
            collect_paths(step.get("then", []), path + [(step["if"], True)], out)
            collect_paths(step.get("else", []), path + [(step["if"], False)], out)
            return
        if "goto" in step:
            out.append((step["goto"], step.get("branch"), path))
            return
    out.append((None, None, path))  # route that never reaches a goto


def path_text(path):
    if not path:
        return "ללא תנאי"
    parts = [ltr(name) if active else f"לא {ltr(name)}" for name, active in path]
    return rtl(" וגם ".join(parts))


def walk_steps(steps):
    for step in steps:
        yield step
        if "if" in step:
            yield from walk_steps(step.get("then", []))
            yield from walk_steps(step.get("else", []))


def validate(data):
    errors = []
    flow = data.get("flow", {})
    start = flow.get("start", "A")
    exits = flow.get("exits", {})
    stages = {s["name"] for s in data.get("stages", [])}
    detectors = {d["name"] for d in data.get("detectors", [])}
    params = {p["name"] for p in data.get("parameters", [])}
    transitions = {(t["from"], t["to"]) for t in data.get("transitions", [])}
    used_transitions = set()

    def check(steps, stage, where):
        if not steps:
            errors.append(f"[{ltr(stage)}] {where}: ענף ריק, חסר מעבר לשלב")
            return
        for i, step in enumerate(steps):
            last = i == len(steps) - 1
            if "param" in step:
                if step["param"] not in params:
                    errors.append(f"[{ltr(stage)}] {where}: הפרמטר {ltr(step['param'])} לא קיים ברשימת הפרמטרים")
                if last:
                    errors.append(f"[{ltr(stage)}] {where}: הענף מסתיים בפרמטר ולא במעבר לשלב")
            elif "if" in step:
                if step["if"] not in detectors:
                    errors.append(f"[{ltr(stage)}] {where}: הגלאי {ltr(step['if'])} לא קיים ברשימת הגלאים")
                if not last:
                    errors.append(f"[{ltr(stage)}] {where}: יש צעדים אחרי בדיקת הגלאי {ltr(step['if'])}")
                check(step.get("then", []), stage, f"{where} › {ltr(step['if'] + '+')}")
                check(step.get("else", []), stage, f"{where} › {ltr(step['if'] + '−')}")
            elif "goto" in step:
                target = step["goto"]
                if target not in stages:
                    errors.append(f"[{ltr(stage)}] {where}: השלב {ltr(target)} לא קיים ברשימת השלבים")
                if not last:
                    errors.append(f"[{ltr(stage)}] {where}: יש צעדים אחרי המעבר לשלב {ltr(target)}")
                pair = (stage, target)
                if {stage, target} != {start, "eqA"}:
                    used_transitions.add(pair)
                    if pair not in transitions:
                        errors.append(f"[{ltr(stage)}] חסר מעבר {ltr(stage + ' → ' + target)} ברשימת המעברים")

    for stage in sorted(stages):
        if stage not in exits:
            errors.append(f"[{ltr(stage)}] לשלב אין יציאה מוגדרת ב-flow")
    for stage, steps in exits.items():
        if stage not in stages:
            errors.append(f"[{ltr(stage)}] השלב מופיע ב-flow אבל לא ברשימת השלבים")
        check(steps, stage, "יציאה")
    for pair in sorted(transitions - used_transitions):
        errors.append(f"המעבר {ltr(pair[0] + ' → ' + pair[1])} קיים ברשימת המעברים אבל לא בשום מקום ב-flow")
    return [rtl(e) for e in errors]


def make_rtl(text_edit):
    """Right-align and lay out a QPlainTextEdit right-to-left."""
    text_edit.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    doc = text_edit.document()
    option = doc.defaultTextOption()
    option.setTextDirection(Qt.LayoutDirection.RightToLeft)
    option.setAlignment(Qt.AlignmentFlag.AlignRight)
    doc.setDefaultTextOption(option)


# ----------------------------------------------------------------------------
# Main window
# ----------------------------------------------------------------------------

class FlowEditor(QMainWindow):
    def __init__(self, path=None):
        super().__init__()
        self.data = {}
        self.path = None
        self.current_stage = None
        self._loading_table = False

        self.resize(1150, 720)
        self._build_menu()

        tabs = QTabWidget()
        tabs.addTab(self._build_flow_tab(), "Flow")
        tabs.addTab(self._build_detectors_tab(), "גלאים")
        tabs.currentChanged.connect(self._on_tab_changed)
        self.setCentralWidget(tabs)

        if path:
            self.load(path)

    # ---------- UI construction ----------

    def _build_menu(self):
        file_menu = self.menuBar().addMenu("קובץ")
        for text, shortcut, slot in (
            ("פתח...", QKeySequence.StandardKey.Open, self.open_dialog),
            ("שמור", QKeySequence.StandardKey.Save, self.save),
            ("שמור בשם...", QKeySequence.StandardKey.SaveAs, self.save_as),
        ):
            action = QAction(text, self)
            action.setShortcut(shortcut)
            action.triggered.connect(slot)
            file_menu.addAction(action)

    def _build_flow_tab(self):
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # stage list
        left = QWidget()
        left_layout = QVBoxLayout(left)
        left_layout.addWidget(QLabel("שלבים"))
        self.stage_list = QListWidget()
        self.stage_list.currentTextChanged.connect(self._on_stage_selected)
        left_layout.addWidget(self.stage_list)
        splitter.addWidget(left)

        # exit tree + buttons + analysis
        right = QWidget()
        right_layout = QVBoxLayout(right)
        self.tree_title = QLabel("יציאה משלב")
        right_layout.addWidget(self.tree_title)

        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)
        self.tree.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.tree.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.tree.customContextMenuRequested.connect(self._show_tree_menu)
        self.tree.itemDoubleClicked.connect(lambda item, _col: self.edit_step(item))
        right_layout.addWidget(self.tree, stretch=3)

        buttons = QHBoxLayout()
        for text, slot in (
            ("+ פרמטר", self.add_param),
            ("+ בדיקת גלאי", self.add_if),
            ("+ מעבר לשלב", self.add_goto),
            ("ערוך", lambda: self.edit_step(self.tree.currentItem())),
            ("▲", lambda: self.move_step(-1)),
            ("▼", lambda: self.move_step(1)),
            ("מחק", self.delete_step),
        ):
            button = QPushButton(text)
            button.clicked.connect(slot)
            buttons.addWidget(button)
        right_layout.addLayout(buttons)

        right_layout.addWidget(QLabel("תנאים מחושבים לכל יעד (לקריאה בלבד)"))
        self.conditions_view = QPlainTextEdit(readOnly=True)
        right_layout.addWidget(self.conditions_view, stretch=1)

        right_layout.addWidget(QLabel("בדיקות תקינות (כל הצומת)"))
        self.validation_view = QPlainTextEdit(readOnly=True)
        right_layout.addWidget(self.validation_view, stretch=1)
        for view in (self.conditions_view, self.validation_view):
            make_rtl(view)

        splitter.addWidget(right)
        splitter.setSizes([180, 970])
        return splitter

    def _build_detectors_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        self.det_table = QTableWidget(0, 3)
        self.det_table.setHorizontalHeaderLabels(["שם", "סוג", "בשימוש ביציאה משלבים"])
        self.det_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.det_table.itemChanged.connect(self._on_detector_renamed)
        layout.addWidget(self.det_table)

        buttons = QHBoxLayout()
        add = QPushButton("+ הוסף גלאי")
        add.clicked.connect(self.add_detector)
        remove = QPushButton("מחק גלאי")
        remove.clicked.connect(self.delete_detector)
        buttons.addWidget(add)
        buttons.addWidget(remove)
        buttons.addStretch()
        layout.addLayout(buttons)
        return widget

    # ---------- file handling ----------

    def open_dialog(self):
        path, _ = QFileDialog.getOpenFileName(self, "פתח קובץ צומת", "", "JSON (*.json)")
        if path:
            self.load(path)

    def load(self, path):
        try:
            with open(path, encoding="utf-8") as f:
                self.data = json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            QMessageBox.critical(self, "שגיאה", f"לא ניתן לפתוח את הקובץ:\n{e}")
            return
        self.path = path
        stages = [s["name"] for s in self.data.get("stages", [])]
        self.data.setdefault("detectors", [])
        self.data.setdefault("parameters", [])
        self.data.setdefault("flow", {"start": stages[0] if stages else "A", "exits": {}})
        self.data["flow"].setdefault("exits", {})
        self.setWindowTitle(f"Flow Editor — {os.path.basename(path)}")

        self.current_stage = None
        self.stage_list.blockSignals(True)
        self.stage_list.clear()
        extra = [s for s in self.data["flow"]["exits"] if s not in stages]
        self.stage_list.addItems(stages + extra)
        self.stage_list.blockSignals(False)
        if self.stage_list.count():
            self.stage_list.setCurrentRow(0)
            self._on_stage_selected(self.stage_list.item(0).text())
        self._fill_detector_table()
        self.refresh_analysis()

    def save(self):
        if not self.path:
            return self.save_as()
        self.commit_tree()
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=4)
        self.statusBar().showMessage(f"נשמר: {self.path}", 4000)

    def save_as(self):
        path, _ = QFileDialog.getSaveFileName(self, "שמור בשם", self.path or "", "JSON (*.json)")
        if path:
            self.path = path
            self.save()

    # ---------- flow tree ----------

    def _on_stage_selected(self, stage):
        if not stage:
            return
        self.current_stage = stage
        self.tree_title.setText(rtl(f"יציאה משלב {ltr(stage)}"))
        self.tree.clear()
        steps_to_items(self.data["flow"]["exits"].get(stage, []), self.tree.invisibleRootItem())
        self.tree.expandAll()
        self.refresh_analysis()

    def commit_tree(self):
        if self.current_stage is not None:
            self.data["flow"]["exits"][self.current_stage] = items_to_steps(self.tree.invisibleRootItem())

    def _after_change(self):
        self.commit_tree()
        self.refresh_analysis()

    def _insert_target(self):
        """Where a new step goes: (container item, index)."""
        item = self.tree.currentItem()
        if item is None:
            root = self.tree.invisibleRootItem()
            return root, root.childCount()
        if item.data(0, KIND_ROLE) in ("then", "else"):
            return item, item.childCount()
        container = item.parent() or self.tree.invisibleRootItem()
        return container, container.indexOfChild(item) + 1

    def _insert(self, step):
        if self.current_stage is None:
            QMessageBox.information(self, "Flow", "בחר קודם שלב מהרשימה")
            return
        container, index = self._insert_target()
        item = make_step_item(step)
        container.insertChild(index, item)
        if "if" in step:
            item.addChild(make_branch_item(True))
            item.addChild(make_branch_item(False))
        item.setExpanded(True)
        self.tree.setCurrentItem(item)
        self._after_change()

    def _choose(self, title, label, options, current=None, editable=True):
        options = list(options)
        index = options.index(current) if current in options else 0
        value, ok = QInputDialog.getItem(self, title, label, options, index, editable)
        value = value.strip()
        return value if ok and value else None

    def _names(self, key):
        return [x["name"] for x in self.data.get(key, [])]

    def _ask_goto(self, current=None):
        stage = self._choose("מעבר לשלב", "שלב יעד:", self._names("stages"),
                             current.get("goto") if current else None)
        if stage is None:
            return None
        branch, ok = QInputDialog.getInt(
            self, "מספר ענף", "מספר הענף בסוף התרשים (0 = ללא):",
            (current or {}).get("branch") or 0, 0, 99)
        if not ok:
            return None
        step = {"goto": stage}
        if branch:
            step["branch"] = branch
        return step

    def add_param(self):
        name = self._choose("הוספת פרמטר", "פרמטר (SY / FO / ET):", self._names("parameters"))
        if name:
            self._insert({"param": name})

    def add_if(self):
        name = self._choose("הוספת בדיקת גלאי", "גלאי:", self._names("detectors"))
        if name:
            self._insert({"if": name})

    def add_goto(self):
        step = self._ask_goto()
        if step:
            self._insert(step)

    def edit_step(self, item):
        if item is None or item.data(0, KIND_ROLE) != "step":
            return
        step = dict(item.data(0, STEP_ROLE))
        if "param" in step:
            name = self._choose("עריכת פרמטר", "פרמטר:", self._names("parameters"), step["param"])
            if not name:
                return
            step = {"param": name}
        elif "if" in step:
            name = self._choose("עריכת בדיקת גלאי", "גלאי:", self._names("detectors"), step["if"])
            if not name:
                return
            step = {"if": name}
        else:
            step = self._ask_goto(step)
            if not step:
                return
        item.setData(0, STEP_ROLE, step)
        item.setText(0, step_text(step))
        self._after_change()

    def delete_step(self):
        item = self.tree.currentItem()
        if item is None or item.data(0, KIND_ROLE) != "step":
            return
        if "if" in item.data(0, STEP_ROLE):
            answer = QMessageBox.question(
                self, "מחיקה", "למחוק את בדיקת הגלאי כולל כל מה שמתחתיה?")
            if answer != QMessageBox.StandardButton.Yes:
                return
        container = item.parent() or self.tree.invisibleRootItem()
        container.removeChild(item)
        self._after_change()

    def move_step(self, delta):
        item = self.tree.currentItem()
        if item is None or item.data(0, KIND_ROLE) != "step":
            return
        container = item.parent() or self.tree.invisibleRootItem()
        index = container.indexOfChild(item)
        new_index = index + delta
        if not 0 <= new_index < container.childCount():
            return
        container.takeChild(index)
        container.insertChild(new_index, item)
        item.setExpanded(True)
        for i in range(item.childCount()):
            item.child(i).setExpanded(True)
        self.tree.setCurrentItem(item)
        self._after_change()

    def _show_tree_menu(self, pos):
        item = self.tree.itemAt(pos)
        if item is not None:
            self.tree.setCurrentItem(item)
        else:
            self.tree.setCurrentItem(None)
        menu = QMenu(self)
        menu.addAction("הוסף פרמטר", self.add_param)
        menu.addAction("הוסף בדיקת גלאי", self.add_if)
        menu.addAction("הוסף מעבר לשלב", self.add_goto)
        if item is not None and item.data(0, KIND_ROLE) == "step":
            menu.addSeparator()
            menu.addAction("ערוך", lambda: self.edit_step(item))
            menu.addAction("הזז למעלה", lambda: self.move_step(-1))
            menu.addAction("הזז למטה", lambda: self.move_step(1))
            menu.addAction("מחק", self.delete_step)
        menu.exec(self.tree.viewport().mapToGlobal(pos))

    # ---------- analysis ----------

    def refresh_analysis(self):
        if not self.data:
            return
        lines = []
        if self.current_stage is not None:
            routes = []
            collect_paths(self.data["flow"]["exits"].get(self.current_stage, []), [], routes)
            by_target = {}
            for target, branch, path in routes:
                key = ltr(target) if target else "⚠ לא מסתיים במעבר"
                if branch:
                    key += f" (ענף {branch})"
                by_target.setdefault(key, []).append(path)
            for target, paths in by_target.items():
                lines.append(rtl(f"מעבר משלב {ltr(self.current_stage)} לשלב {target}:"))
                for path in paths:
                    lines.append(rtl(f"    • {path_text(path)}"))
                if len(paths) > 1:
                    lines.append(rtl("    (מספיק שאחת מהאפשרויות מתקיימת)"))
        self.conditions_view.setPlainText("\n".join(lines))

        errors = validate(self.data)
        self.validation_view.setPlainText("\n".join(errors) if errors else rtl("✔ אין שגיאות"))

    # ---------- detectors tab ----------

    def _detector_usage(self, name):
        return sorted(stage for stage, steps in self.data["flow"]["exits"].items()
                      if any(s.get("if") == name for s in walk_steps(steps)))

    def _fill_detector_table(self):
        self._loading_table = True
        self.det_table.setRowCount(0)
        for det in self.data.get("detectors", []):
            row = self.det_table.rowCount()
            self.det_table.insertRow(row)
            name_item = QTableWidgetItem(det["name"])
            name_item.setData(STEP_ROLE, det["name"])  # remember old name for renames
            self.det_table.setItem(row, 0, name_item)

            combo = QComboBox()
            types = DETECTOR_TYPES if det.get("type") in DETECTOR_TYPES else DETECTOR_TYPES + [det.get("type", "")]
            combo.addItems(types)
            combo.setCurrentText(det.get("type", "new"))
            combo.currentTextChanged.connect(lambda t, d=det: d.__setitem__("type", t))
            self.det_table.setCellWidget(row, 1, combo)

            usage = QTableWidgetItem(rtl(", ".join(ltr(u) for u in self._detector_usage(det["name"])) or "—"))
            usage.setFlags(usage.flags() & ~Qt.ItemFlag.ItemIsEditable)
            self.det_table.setItem(row, 2, usage)
        self._loading_table = False

    def _on_tab_changed(self, index):
        self.commit_tree()
        if index == 1:
            self._fill_detector_table()
        else:
            self._on_stage_selected(self.current_stage)

    def _on_detector_renamed(self, item):
        if self._loading_table or item.column() != 0:
            return
        old, new = item.data(STEP_ROLE), item.text().strip()
        names = self._names("detectors")
        if not new or (new != old and new in names):
            QMessageBox.warning(self, "גלאים", "שם ריק או כפול")
            self._fill_detector_table()
            return
        if new == old:
            return
        for det in self.data["detectors"]:
            if det["name"] == old:
                det["name"] = new
        for steps in self.data["flow"]["exits"].values():
            for step in walk_steps(steps):
                if step.get("if") == old:
                    step["if"] = new
        self._fill_detector_table()
        self.refresh_analysis()

    def add_detector(self):
        name, ok = QInputDialog.getText(self, "הוספת גלאי", "שם הגלאי:")
        name = name.strip()
        if not ok or not name:
            return
        if name in self._names("detectors"):
            QMessageBox.warning(self, "גלאים", f"הגלאי {name} כבר קיים")
            return
        prefix_types = {"DE": "DEDetector", "TP": "TPDetector", "D": "DDetector",
                        "E": "EDetector", "Q": "QDetector"}
        det_type = next((t for p, t in prefix_types.items() if name.upper().startswith(p)), "new")
        self.data["detectors"].append({"name": name, "type": det_type})
        self._fill_detector_table()
        self.refresh_analysis()

    def delete_detector(self):
        row = self.det_table.currentRow()
        if row < 0:
            return
        name = self.det_table.item(row, 0).text()
        usage = self._detector_usage(name)
        text = f"למחוק את {name}?"
        if usage:
            text += f"\nהגלאי בשימוש ביציאה משלבים: {', '.join(usage)}.\nבדיקות התקינות יסמנו את המקומות האלה."
        if QMessageBox.question(self, "מחיקת גלאי", text) != QMessageBox.StandardButton.Yes:
            return
        self.data["detectors"] = [d for d in self.data["detectors"] if d["name"] != name]
        self._fill_detector_table()
        self.refresh_analysis()


def main():
    app = QApplication(sys.argv)
    app.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    path = sys.argv[1] if len(sys.argv) > 1 else None
    if path is None:
        default = os.path.join(os.path.dirname(os.path.abspath(__file__)), "flow_example.json")
        path = default if os.path.exists(default) else None
    window = FlowEditor(path)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()