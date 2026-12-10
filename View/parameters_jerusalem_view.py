from PyQt6.QtCore import Qt, QEvent
from PyQt6.QtGui import QIntValidator
from PyQt6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QPushButton,
    QSpinBox,
    QTableWidget,
    QVBoxLayout,
    QWidget,
)

from Modules.Constants.style import parameters_jerusalem_style
from View.base_view import BaseView


class CenteredComboBox(QComboBox):
    """
    QComboBox with centered text (in the box and in the drop-down list).
    Uses a read-only line edit (the only part of a combo that can be aligned).
    A click on the text opens the list, like a normal combo.

    The line edit does not cover the arrow area, so its center is moved by half the arrow.
    To fix it, a text margin the size of the arrow is added on the other side -> the text is centered on the whole combo.
    """
    DROP_DOWN_WIDTH = 22    # must be the same as "QComboBox#side_combo::drop-down { width }" in the style

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setEditable(True)
        self.lineEdit().setReadOnly(True)
        self.lineEdit().setCursor(Qt.CursorShape.PointingHandCursor)
        self.lineEdit().installEventFilter(self)

        # center every item that is added to the list (addItem / addItems / clear + add again)
        self.model().rowsInserted.connect(self._center_items)

        # Qt may reset the line edit when the selection changes -> center again every time
        self.currentIndexChanged.connect(self._center_text)
        self._center_text()

    def _center_items(self, _parent, first: int, last: int) -> None:
        for i in range(first, last + 1):
            self.setItemData(i, Qt.AlignmentFlag.AlignCenter, Qt.ItemDataRole.TextAlignmentRole)

    def _center_text(self, *_) -> None:
        line_edit = self.lineEdit()
        line_edit.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # margin on the side without the arrow (arrow is on the right in LTR, on the left in RTL)
        if self.layoutDirection() == Qt.LayoutDirection.RightToLeft:
            line_edit.setTextMargins(0, 0, self.DROP_DOWN_WIDTH, 0)
        else:
            line_edit.setTextMargins(self.DROP_DOWN_WIDTH, 0, 0, 0)

    def changeEvent(self, event):
        if event.type() == QEvent.Type.LayoutDirectionChange:
            self._center_text()
        super().changeEvent(event)

    def eventFilter(self, obj, event):
        # a click on the (read-only) text opens the list
        if obj is self.lineEdit() and event.type() == QEvent.Type.MouseButtonPress:
            self.showPopup()
            return True
        return super().eventFilter(obj, event)


class ParametersJerusalemView(BaseView):
    """
    One table (right to left):
        מספר | שם | תוכנית 1 | תוכנית 2 | ... | ▲ | ▼ | ✕ | הערה    <- move up / down, remove row, comment - at the end of every parameter
                    ✕          ✕                                    <- last row: "remove column" button for every plan
    Side panel:
        add plan (column) / add parameter (row)

    All the data arrives in show_view() - the view keeps no data of its own.
    Every item of parameters_data (SetParameters object or dict) has:
        name   = 'DesignVer'
        values = {'1': 1, '2': 1, '3': 1, '4': 1, '6': 1, ...}   key = plan number (str)

    The view never changes the data itself: every action calls the controller,
    the controller updates the model and calls show_view() again.
    """
    # ---------- Columns ---------- #
    COL_NUMBER  = 0
    COL_NAME    = 1
    FIXED_HEADERS = ["מספר", "שם"]
    FIXED_WIDTHS  = [60, 210]
    PLAN_COLUMN_WIDTH = 95
    MOVE_COLUMN_WIDTH = 40
    REMOVE_COLUMN_WIDTH = 50
    COMMENT_COLUMN_WIDTH = 200
    ROW_HEIGHT = 36

    MAX_PLAN_NUMBER = 999

    # ---------- Add parameter ---------- #
    NO_SELECTION = "-"
    KIND_CONSTANT   = "קבוע"
    KIND_EXTENSION  = "הארכה"
    KIND_DETECTOR   = "גלאי"
    CONSTANT_OPTIONS = ["DesignVer", "ParmVer", "CycleTime", "GreWavOffset", "Struct"]

    # ---------- Row colors (display only) ---------- #
    # name prefix -> row_group in the style. Any other row -> "general".
    ROW_GROUP_PREFIXES = [
        ("GT_Min", "gt_min"),
        ("GT_Max", "gt_max"),
        ("Ex_",    "detector"),
        ("Dm_",    "detector"),
        ("Ped_",   "detector"),
    ]

    def __init__(self):
        super().__init__()
        # Fields
        self.tbl = None

        # Controller Methods
        self.update_parameter_method    = None     # (param_name: str, plan_num: str, value: str)
        self.add_plan_method            = None     # (plan_num: str)
        self.add_parameter_method       = None     # (parameter_kind: str, value: str)
                                                   #   parameter_kind: "קבוע" / "הארכה" / "גלאי"
                                                   #   value: the value chosen in the combo of that section
        self.add_constant_method        = None     # (value: str)   value chosen in the "הוספת קבוע" combo (CONSTANT_OPTIONS)
        self.remove_plan_method         = None     # (plan_num: str)
        self.remove_parameter_method    = None     # (row: int)   index of the parameter in the list
        self.swap_parameters_method     = None     # (current_row: int, target_row: int)   ▲ -> row - 1, ▼ -> row + 1

        self.update_row_method = None
        self.update_comment_method      = None     # (param_name: str, comment: str)
        self.update_parameter_name_method      = None     # (old_name: str, new_name: str)   name column edited
        self.add_new_parameter_method   = None
        self.get_code_method            = None

        # Self
        self.setLayout(self._create_root())
        self.setObjectName("RootWidget")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)  # needed for #RootWidget background/border
        self.setStyleSheet(parameters_jerusalem_style)
        self.hide()

    def show_view(self, parameters_data: list, programs: list | None = None) -> None:
        """
        Builds and displays the parameters table

        :param parameters_data: list of SetParameters objects (name, values)
        :param programs: plan numbers to show as columns. None -> all plans that appear in the data (sorted).
        :param stages: names for the extension combo in the side panel (images / stages).
        :param detectors_name: names for the detector combo in the side panel.
        """
        self._clear_view()
        # self._fill_combo(self.combo_extension, stages or [])
        # self._fill_combo(self.combo_detector, detectors_name or [])

        plan_order = self._get_plan_order(parameters_data, programs)

        n_rows = len(parameters_data)
        self._init_table(n_rows, plan_order)
        for row, param in enumerate(parameters_data):
            self._create_row(row, param, plan_order, n_rows)

        # Last row - "remove column" button for every plan
        n_fixed = len(self.FIXED_HEADERS)
        for i, plan_num in enumerate(plan_order):
            self._create_remove_plan_cell(n_rows, n_fixed + i, plan_num)

        self.show()

    # ============================== Layout ============================== #
    def _create_root(self) -> QHBoxLayout:
        """
        Set the root objects and return their layout:
        table on one side, side panel on the other.
        """
        self.tbl = self._create_table()
        side_panel = self._create_side_panel()

        root_layout = QHBoxLayout()
        root_layout.addWidget(self.tbl, 1)      # the table takes all the free space
        root_layout.addWidget(side_panel)

        return root_layout

    def _create_side_panel(self) -> QWidget:
        """
        Create the side panel (pinned to the top):
                 אפשרויות
            ─────────────────
                      תוכנית      <- section label (right aligned)
            [      spin      ]
            [  הוסף תוכנית   ]     (the button uses the spin value)
            ─────────────────
                 הוספת קבוע
            [ -           ▾  ]     ("-" / CONSTANT_OPTIONS)
            [      הוסף      ]     -> add_constant_method(value)
            ─────────────────
                 הוספת הארכה
            [ -           ▾  ]     ("-" / stages from show_view)
            [      הוסף      ]     -> add_parameter_method("הארכה", value)
            ─────────────────
                 הוספת גלאי
            [ -           ▾  ]     ("-" / detectors_name from show_view)
            [      הוסף      ]     -> add_parameter_method("גלאי", value)

        "-" = nothing chosen -> the "הוסף" button does nothing.
        """
        panel = QWidget()
        panel.setObjectName("side_panel")
        panel.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        title = self._create_panel_label("אפשרויות", "side_title", Qt.AlignmentFlag.AlignCenter)

        # Plan - add column (with plan number, because the numbers can have gaps: 1, 2, 3, 4, 6 ...)
        plan_label = self._create_panel_label("תוכנית", "side_section", Qt.AlignmentFlag.AlignCenter)

        self.spin_plan_number = QSpinBox()
        self.spin_plan_number.setObjectName("plan_number")
        self.spin_plan_number.setRange(1, self.MAX_PLAN_NUMBER)
        self.spin_plan_number.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.spin_plan_number.setButtonSymbols(QSpinBox.ButtonSymbols.NoButtons)   # no arrows - type / wheel / keyboard arrows

        self.btn_add_plan = QPushButton("הוסף תוכנית")
        self.btn_add_plan.setObjectName("add_button")
        self.btn_add_plan.clicked.connect(lambda _: self._on_add_plan())

        self.display_code_btn = QPushButton("הצג קוד")
        self.display_code_btn.setObjectName("add_button")
        self.display_code_btn.clicked.connect(lambda _: self.get_code_method())

        # Add constant
        constant_label = self._create_panel_label("הוספת קבוע", "side_section", Qt.AlignmentFlag.AlignCenter)
        self.combo_constant = self._create_side_combo(self.CONSTANT_OPTIONS)
        self.btn_add_constant = QPushButton("הוסף")
        self.btn_add_constant.setObjectName("add_button")
        self.btn_add_constant.clicked.connect(lambda _: self._on_add_constant())

        # Add extension (options = stages, filled in show_view)
        # extension_label = self._create_panel_label("הוספת הארכה", "side_section", Qt.AlignmentFlag.AlignCenter)
        # self.combo_extension = self._create_side_combo([])
        # self.btn_add_extension = self._create_add_button(self.KIND_EXTENSION, self.combo_extension)

        # Add detector (options = detectors_name, filled in show_view)
        # detector_label = self._create_panel_label("הוספת גלאי", "side_section", Qt.AlignmentFlag.AlignCenter)
        # self.combo_detector = self._create_side_combo([])
        # self.btn_add_detector = self._create_add_button(self.KIND_DETECTOR, self.combo_detector)

        # Add Parameter
        detector_label = self._create_panel_label("הוספת גלאי", "side_section", Qt.AlignmentFlag.AlignCenter)
        btn = QPushButton("הוסף פרמטר")
        btn.setObjectName("add_button")
        btn.clicked.connect(lambda: self.add_new_parameter_method())
        # add_new_parameter_method
        # Layout
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(10, 12, 10, 12)
        layout.setSpacing(6)

        layout.addWidget(title)
        layout.addSpacing(10)

        layout.addWidget(plan_label)
        layout.addWidget(self.spin_plan_number)
        layout.addWidget(self.btn_add_plan)

        layout.addSpacing(12)
        layout.addWidget(self.display_code_btn)
        layout.addSpacing(12)

        layout.addSpacing(12)
        layout.addWidget(self._create_separator())
        layout.addSpacing(12)

        layout.addWidget(constant_label)
        layout.addWidget(self.combo_constant)
        layout.addWidget(self.btn_add_constant)

        layout.addSpacing(12)
        layout.addWidget(self._create_separator())
        layout.addSpacing(12)

        # layout.addWidget(extension_label)
        # layout.addWidget(self.combo_extension)
        # layout.addWidget(self.btn_add_extension)

        layout.addSpacing(12)
        layout.addWidget(self._create_separator())
        layout.addSpacing(12)

        # layout.addWidget(detector_label)
        # layout.addWidget(self.combo_detector)
        # layout.addWidget(self.btn_add_detector)

        layout.addWidget(detector_label)
        layout.addWidget(btn)

        layout.addStretch(1)

        return panel

    @staticmethod
    def _create_panel_label(text: str, object_name: str, alignment: Qt.AlignmentFlag) -> QLabel:
        label = QLabel(text)
        label.setObjectName(object_name)
        label.setAlignment(alignment)
        return label

    @staticmethod
    def _create_separator() -> QWidget:
        separator = QWidget()
        separator.setObjectName("side_separator")
        separator.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        separator.setFixedHeight(1)
        return separator

    def _create_side_combo(self, options: list[str]) -> CenteredComboBox:
        """
        Combo for the side panel: "-" first (nothing chosen), then the options
        """
        combo = CenteredComboBox()
        combo.setObjectName("side_combo")
        combo.addItems([self.NO_SELECTION] + options)
        combo.setCurrentIndex(0)
        return combo

    def _create_add_button(self, parameter_kind: str, combo: QComboBox) -> QPushButton:
        """
        "הוסף" button of one section - sends the kind of the section + the value of its combo
        """
        btn = QPushButton("הוסף")
        btn.setObjectName("add_button")
        btn.clicked.connect(lambda _, k=parameter_kind, c=combo: self._on_add_parameter(k, c))
        return btn

    def _create_table(self) -> QTableWidget:
        """
        Create and configure the table (no rows/columns yet)
        """
        tbl = QTableWidget(0, 0)
        tbl.setObjectName("tbl")
        tbl.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        tbl.verticalHeader().hide()
        tbl.verticalHeader().setDefaultSectionSize(self.ROW_HEIGHT)
        tbl.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Fixed)
        tbl.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        tbl.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        tbl.setFocusPolicy(Qt.FocusPolicy.NoFocus)

        return tbl

    def _init_table(self, n_rows: int, plan_order: list[str]) -> None:
        """
        Set the number of rows/columns and the headers

        :param n_rows: Number of parameters (the "remove column" row is added after them)
        :param plan_order: Plan numbers of the plan columns
        """
        n_fixed = len(self.FIXED_HEADERS)
        up_col, down_col, remove_col, comment_col = self._action_columns(len(plan_order))

        self.tbl.setRowCount(n_rows + 1)
        self.tbl.setColumnCount(comment_col + 1)

        self.tbl.setHorizontalHeaderLabels(self.FIXED_HEADERS + [f"תוכנית {p}" for p in plan_order] + ["", "", "", "הערה"])
        for col, width in enumerate(self.FIXED_WIDTHS):
            self.tbl.setColumnWidth(col, width)
        for i in range(len(plan_order)):
            self.tbl.setColumnWidth(n_fixed + i, self.PLAN_COLUMN_WIDTH)
        self.tbl.setColumnWidth(up_col, self.MOVE_COLUMN_WIDTH)
        self.tbl.setColumnWidth(down_col, self.MOVE_COLUMN_WIDTH)
        self.tbl.setColumnWidth(remove_col, self.REMOVE_COLUMN_WIDTH)
        self.tbl.setColumnWidth(comment_col, self.COMMENT_COLUMN_WIDTH)

    def _action_columns(self, n_plans: int) -> tuple[int, int, int, int]:
        """
        Column numbers at the end of the row: (up, down, remove, comment)
        """
        first = len(self.FIXED_HEADERS) + n_plans
        return first, first + 1, first + 2, first + 3

    def _create_row(self, row: int, param, plan_order: list[str], n_rows: int) -> None:
        """
        Create all the cells of one parameter

        :param row: Row number
        :param param: SetParameters object
        :param plan_order: Plan numbers of the plan columns
        :param n_rows: Number of parameters (the last one can not move down)
        """
        name      = self._text(self._get(param, "name"))
        values    = self._get(param, "values") or {}
        row_group = self._row_group(name)

        self._create_label_cell(row, self.COL_NUMBER, str(row + 1), "number_cell", row_group)
        self._create_name_cell(row, name, row_group)

        n_fixed = len(self.FIXED_HEADERS)
        for i, plan_num in enumerate(plan_order):
            self._create_value_cell(row, n_fixed + i, name, plan_num, values.get(plan_num), row_group)

        # End of the row - move up / move down / remove / comment
        up_col, down_col, remove_col, comment_col = self._action_columns(len(plan_order))
        self._create_move_cell(row, up_col, name, "▲", up=True, enabled=row > 0)
        self._create_move_cell(row, down_col, name, "▼", up=False, enabled=row < n_rows - 1)
        self._create_remove_parameter_cell(row, remove_col, name)
        self._create_comment_cell(row, comment_col, name, self._get(param, "comment"))

    def _create_label_cell(self, row: int, col: int, text: str, object_name: str, row_group: str) -> None:
        """
        Create a read-only label cell
        """
        label = QLabel(text)
        label.setObjectName(object_name)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setProperty("row_group", row_group)
        self.tbl.setCellWidget(row, col, label)

    def _create_name_cell(self, row: int, name: str, row_group: str) -> None:
        """
        Create the editable name cell.
        When the edit is finished (Enter / leaving the cell), the old name + the new name are sent to the controller.
        Empty name -> the old name comes back. Same name -> nothing is sent.

        :param row: Row number
        :param name: Current name of the parameter
        :param row_group: Color group of the row
        """
        textbox = QLineEdit(name)
        textbox.setObjectName("name_cell")
        textbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        textbox.setProperty("row_group", row_group)
        textbox.editingFinished.connect(lambda t=textbox, old=name: self._on_name_edited(t, old))
        self.tbl.setCellWidget(row, self.COL_NAME, textbox)

    def _create_value_cell(self, row: int, col: int, param_name: str, plan_num: str, value, row_group: str) -> None:
        """
        Create the textbox of one cell (value of <param_name> in plan <plan_num>).
        setText does not emit textEdited, so the controller is not called here.
        """
        textbox = QLineEdit(self._text(value))
        textbox.setObjectName("value_cell")
        textbox.setValidator(QIntValidator())
        textbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        textbox.setProperty("row_group", row_group)
        textbox.textEdited.connect(
            lambda text, n=param_name, p=plan_num: self._on_value_edited(n, p, text)
        )
        self.tbl.setCellWidget(row, col, textbox)

    def _create_move_cell(self, row: int, col: int, param_name: str, text: str, up: bool, enabled: bool) -> None:
        """
        Create the "move row up" / "move row down" button.
        The first row can not move up, the last row can not move down (button disabled).

        :param row: Row number
        :param col: Column number in the table
        :param param_name: Name of the parameter of this row
        :param text: "▲" / "▼"
        :param up: True -> move up, False -> move down
        :param enabled: False -> the button is disabled
        """
        btn = QPushButton(text)
        btn.setObjectName("move_button")
        btn.setEnabled(enabled)
        btn.setToolTip(f"{'העלה' if up else 'הורד'} את {param_name}")
        target_row = row - 1 if up else row + 1
        btn.clicked.connect(lambda _, r=row, t=target_row: self._on_swap_parameters(r, t))
        self.tbl.setCellWidget(row, col, btn)

    def _create_remove_parameter_cell(self, row: int, col: int, param_name: str) -> None:
        """
        Create the "remove row" button at the end of the row

        :param row: Row number
        :param col: Column number in the table (the last column)
        :param param_name: Name of the parameter of this row
        """
        btn = QPushButton("✕")
        btn.setObjectName("remove_button")
        btn.setToolTip(f"מחק פרמטר {param_name}")
        btn.clicked.connect(lambda _, r=row: self._on_remove_parameter(r))
        self.tbl.setCellWidget(row, col, btn)

    def _create_comment_cell(self, row: int, col: int, param_name: str, comment) -> None:
        """
        Create the comment textbox at the end of the row.
        Every edit sends the parameter name + the text to the controller.
        setText does not emit textEdited, so the controller is not called here.

        :param row: Row number
        :param col: Column number in the table (the last column)
        :param param_name: Name of the parameter of this row
        :param comment: Current comment (None -> empty)
        """
        textbox = QLineEdit(self._text(comment))
        textbox.setObjectName("comment_cell")
        textbox.setPlaceholderText("הערה...")
        textbox.setToolTip(f"הערה ל-{param_name}")
        textbox.textEdited.connect(lambda text, n=param_name: self._on_comment_edited(n, text))
        self.tbl.setCellWidget(row, col, textbox)

    def _create_remove_plan_cell(self, row: int, col: int, plan_num: str) -> None:
        """
        Create the "remove column" button at the end of the column

        :param row: Row number in the table (the last row)
        :param col: Column number in the table
        :param plan_num: Number of the plan of this column
        """
        btn = QPushButton("✕")
        btn.setObjectName("remove_button")
        btn.setToolTip(f"מחק תוכנית {plan_num}")
        btn.clicked.connect(lambda _, p=plan_num: self._on_remove_plan(p))
        self.tbl.setCellWidget(row, col, btn)

    # ============================== Logic ============================== #
    def _clear_view(self) -> None:
        """
        Clear the table
        """
        self.tbl.clearContents()
        self.tbl.setRowCount(0)
        self.tbl.setColumnCount(0)

    def _on_value_edited(self, param_name: str, plan_num: str, value: str) -> None:
        """
        Send the new value to the controller
        """
        if self.update_parameter_method:
            self.update_parameter_method(param_name, plan_num, value)

    def _on_add_plan(self) -> None:
        """
        Send the plan number to the controller (as str, same as the keys of values)
        """
        if self.add_plan_method:
            self.add_plan_method(str(self.spin_plan_number.value()))

    def _fill_combo(self, combo: QComboBox, items: list) -> None:
        """
        Fill a side panel combo with the given items (stages / detectors from show_view).
        "-" is always first. The current choice is kept if it still exists.
        """
        current = combo.currentText()

        combo.blockSignals(True)
        combo.clear()
        combo.addItems([self.NO_SELECTION] + [str(item) for item in items])
        index = combo.findText(current)
        combo.setCurrentIndex(index if index >= 0 else 0)
        combo.blockSignals(False)
        combo._center_text()     # signals were blocked -> center the text here

    def _on_add_constant(self) -> None:
        """
        Send the chosen constant to the controller.
        Value still "-" -> nothing happens.
        """
        value = self.combo_constant.currentText()
        if value == self.NO_SELECTION or not self.add_constant_method:
            return

        self.add_constant_method(value)
        self.combo_constant.setCurrentIndex(0)    # back to "-"

    def _on_add_parameter(self, parameter_kind: str, combo: QComboBox) -> None:
        """
        Send the kind of the section + the chosen value to the controller.
        Value still "-" -> nothing happens.
        """
        value = combo.currentText()
        if value == self.NO_SELECTION or not self.add_parameter_method:
            return

        self.add_parameter_method(parameter_kind, value)
        combo.setCurrentIndex(0)    # back to "-"

    def _on_remove_plan(self, plan_num: str) -> None:
        """
        Send the plan number to remove to the controller
        """
        if self.remove_plan_method:
            self.remove_plan_method(plan_num)

    def _on_swap_parameters(self, current_row: int, target_row: int) -> None:
        """
        Send the current row and the wanted row to the controller (▲ -> row - 1, ▼ -> row + 1)
        """
        if self.swap_parameters_method:
            self.swap_parameters_method(current_row, target_row)

    def _on_remove_parameter(self, row: int) -> None:
        """
        Send the row number (index of the parameter) to remove to the controller
        """
        if self.remove_parameter_method:
            self.remove_parameter_method(row)

    def _on_name_edited(self, textbox: QLineEdit, old_name: str) -> None:
        """
        Send the old name + the new name to the controller (only if the name really changed)
        """
        new_name = textbox.text().strip()

        if not new_name:                    # empty -> back to the old name
            textbox.setText(old_name)
            return
        if new_name == old_name or not self.update_parameter_name_method:
            return

        self.update_parameter_name_method(old_name, new_name)

    def _on_comment_edited(self, param_name: str, comment: str) -> None:
        """
        Send the parameter name + the comment text to the controller
        """
        if self.update_comment_method:
            self.update_comment_method(param_name, comment)

    def _get_plan_order(self, parameters_data: list, programs: list | None) -> list[str]:
        """
        Plan numbers of the columns, as str (same as the keys of values).
        programs given -> use them in the given order.
        Otherwise -> all plans that appear in the data, sorted by number (gaps allowed: 1, 2, 3, 4, 6 ...).
        """
        if programs is not None:
            return [str(p) for p in programs]

        plans = set()
        for param in parameters_data:
            plans.update(str(k) for k in (self._get(param, "values") or {}))

        return sorted(plans, key=lambda p: int(p) if p.isdigit() else float("inf"))

    def _row_group(self, name: str) -> str:
        """
        Row color group (display only): by name prefix, otherwise "general"
        """
        return next((g for prefix, g in self.ROW_GROUP_PREFIXES if name.startswith(prefix)), "general")

    @staticmethod
    def _get(obj, key: str):
        """
        Read a field from a SetParameters object or from a dict
        """
        if isinstance(obj, dict):
            return obj.get(key)
        return getattr(obj, key, None)

    @staticmethod
    def _text(value) -> str:
        """
        None -> "", anything else -> str
        """
        return "" if value is None else str(value)