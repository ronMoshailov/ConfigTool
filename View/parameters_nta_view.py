from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIntValidator
from PyQt6.QtWidgets import (
    QAbstractItemView,
    QCheckBox,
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

from Modules.Constants.style import nta_parameters_panel_style
from View.base_view import BaseView


class NoWheelComboBox(QComboBox):
    """
    QComboBox that ignores the mouse wheel,
    so scrolling the table does not change values by mistake.
    """
    def wheelEvent(self, event):
        event.ignore()


class ParametersNTAView(BaseView):
    """
    One table:
        column 0          = parameter name (PARAM_NAMES, then Min, Type, Max, Min, Type, Max ...)
        column 1 ... n    = plans, in the order they arrive from the model (P1, P5, P2 ... gaps allowed)
        column n + 1      = one combo for every row, its values depend on the row
        last column       = "remove row" button for every parameter
        last row          = "remove column" button for every plan

    The view never changes the data itself: every action calls the controller,
    the controller updates the model and calls show_view() again.

    Row colors are defined in nta_parameters_panel_style by the "group" property.
    """
    NAME_COLUMN_WIDTH = 120
    COLUMN_WIDTH = 70
    ROW_COMBO_WIDTH = 90
    REMOVE_COLUMN_WIDTH = 50
    ROW_HEIGHT = 40

    # Names of the first parameters (more can be added later)
    PARAM_NAMES = ["Var", "Str", "Cycle", "SYmin", "SYmax", "SYtype", "SYoffset"]
    # Labels of the remaining parameters, used in rotation
    SUB_LABELS = ["Min", "Type", "Max"]

    # ---------- Values of the combo at the end of every row ---------- #
    RANGE_1_20      = [str(v) for v in range(1, 21)]            # 1 ... 20
    RANGE_0_99      = [str(v) for v in range(0, 100)]           # 0 ... 99
    RANGE_60_180    = [str(v) for v in range(60, 181, 10)]      # 60, 70 ... 180
    TYPE_VALUES     = ["0", "1", "2", "10", "11", "12", "20", "21", "22"]

    # One entry for every name in PARAM_NAMES (same order)
    PARAM_OPTIONS = [
        RANGE_1_20,     # Var
        RANGE_1_20,     # Str
        RANGE_60_180,   # Cycle
        RANGE_0_99,     # SYmin
        RANGE_60_180,   # SYmax
        TYPE_VALUES,    # SYtype
        RANGE_0_99,     # SYoffset
    ]
    # One entry for every label in SUB_LABELS (same order), used in rotation
    SUB_OPTIONS = [
        RANGE_0_99,     # Min
        TYPE_VALUES,    # Type
        RANGE_0_99,     # Max
    ]

    # Row groups: first 3 rows, then the rest of PARAM_NAMES, then every len(SUB_LABELS) rows
    FIRST_GROUP_SIZE = 3
    GROUP_COLORS_COUNT = 5      # number of group colors defined in the style (group="0" ... group="4")

    MAX_PLAN_NUMBER = 999

    def __init__(self):
        super().__init__()
        # Fields
        self.plan_order = []        # plan number of each plan column (plan column index -> plan number)
        self.n_rows = 0             # number of parameter rows (without the "remove column" row)

        # Controller Methods
        self.add_plan_method            = None     # (plan_num: int)
        self.remove_plan_method         = None     # (plan_num: int)
        self.add_sp_method             = None     # ()
        self.remove_sp_method          = None     # (param_index: int)
        self.update_parameter_method    = None     # (plan_num: int, param_index: int, value: str)
        self.set_parameter_for_all_plans_method           = None     # (param_index: int, value: str)
        self.add_zeros_method = None

        # Self
        self.setLayout(self._create_root())
        self.setObjectName("RootWidget")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)  # needed for #RootWidget background/border
        self.setStyleSheet(nta_parameters_panel_style)
        self.hide()

    def show_view(self, parameters: dict) -> None:
        """
        Builds and displays the NTA parameters table

        :param parameters: Dict in the format {"1": [v1, v2, ...], "5": [...], ...}
                           key = plan number, value = list of parameter values.
                           Columns are shown in the same order as the keys (no sorting).
        """
        self._clear_view()

        by_plan = self._normalize(parameters)
        self.plan_order = list(by_plan)
        self.n_rows = max((len(v) for v in by_plan.values()), default=0)

        # create
        self._init_table()

        # fill
        self._fill_table(by_plan)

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
            ── תוכנית ──   [P spin] + [הוסף עמודה]   (the button uses the spin value, so they sit together)
            ── פרמטר ──    [הוסף שורה]
            ────────────
            [✓ שורת אפסים]                           (checkbox - state set by the controller)
            [כפתור 1] [כפתור 2] [כפתור 3]           (placeholders - not connected yet)
        """
        panel = QWidget()
        panel.setObjectName("side_panel")
        panel.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        title = self._create_panel_label("אפשרויות", "side_title")

        # Plan - add column (with plan number, because the numbers can have gaps)
        plan_label = self._create_panel_label("תוכנית", "side_section")

        self.spin_plan_number = QSpinBox()
        self.spin_plan_number.setObjectName("plan_number")
        self.spin_plan_number.setRange(1, self.MAX_PLAN_NUMBER)
        self.spin_plan_number.setPrefix("P")
        self.spin_plan_number.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.btn_add_plan = QPushButton("הוסף תוכנית")
        self.btn_add_plan.setObjectName("add_button")
        self.btn_add_plan.clicked.connect(lambda _: self.add_plan_method(self.spin_plan_number.value()))

        # Parameter - add row
        param_label = self._create_panel_label("פרמטר", "side_section")

        self.btn_add_row = QPushButton("הוסף פרמטר")
        self.btn_add_row.setObjectName("add_button")
        self.btn_add_row.clicked.connect(lambda _: self.add_sp_method())

        # Placeholders
        separator = QWidget()
        separator.setObjectName("side_separator")
        separator.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        separator.setFixedHeight(1)

        # Zeros row - checked / unchecked is set by the controller
        callback = lambda state: self.add_zeros_method(state)

        self.empty_combo = self.create_checkbox(name="שורת אפסים", callback_clicked=callback, object_name="empty_checkbox")
        self.empty_combo.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_option_1 = self._create_side_button("כפתור 1")
        self.btn_option_2 = self._create_side_button("כפתור 2")
        self.btn_option_3 = self._create_side_button("כפתור 3")

        # Layout
        layout = QVBoxLayout(panel)
        layout.setSpacing(8)
        layout.addWidget(title)
        layout.addSpacing(6)

        layout.addWidget(plan_label)
        layout.addWidget(self.spin_plan_number)
        layout.addWidget(self.btn_add_plan)
        layout.addSpacing(10)

        layout.addWidget(param_label)
        layout.addWidget(self.btn_add_row)
        layout.addSpacing(10)

        layout.addWidget(separator)
        layout.addSpacing(4)
        layout.addWidget(self.empty_combo)
        layout.addWidget(self.btn_option_1)
        layout.addWidget(self.btn_option_2)
        layout.addWidget(self.btn_option_3)
        layout.addStretch(1)

        return panel

    @staticmethod
    def _create_panel_label(text: str, object_name: str) -> QLabel:
        label = QLabel(text)
        label.setObjectName(object_name)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        return label

    @staticmethod
    def _create_side_button(text: str) -> QPushButton:
        btn = QPushButton(text)
        btn.setObjectName("side_button")
        return btn

    def _create_table(self) -> QTableWidget:
        """
        Create and configure the table (no rows/columns yet)
        """
        tbl = QTableWidget(0, 0)
        tbl.setObjectName("tbl")
        tbl.verticalHeader().hide()
        tbl.verticalHeader().setDefaultSectionSize(self.ROW_HEIGHT)
        tbl.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Fixed)
        tbl.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        tbl.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        tbl.setFocusPolicy(Qt.FocusPolicy.NoFocus)

        return tbl

    def _init_table(self) -> None:
        """
        Create the rows and columns (headers + labels + textboxes + row combos + remove buttons) without values.
        """
        n_plans = len(self.plan_order)
        row_combo_col = n_plans + 1         # column after the plans
        remove_row_col = n_plans + 2        # last column
        remove_col_row = self.n_rows        # last row

        self.tbl.setRowCount(self.n_rows + 1)
        self.tbl.setColumnCount(n_plans + 3)

        # Headers
        self.tbl.setHorizontalHeaderLabels(["פרמטר"] + [f"P{p}" for p in self.plan_order] + ["בחירה", ""])
        self.tbl.setColumnWidth(0, self.NAME_COLUMN_WIDTH)
        self.tbl.setColumnWidth(row_combo_col, self.ROW_COMBO_WIDTH)
        self.tbl.setColumnWidth(remove_row_col, self.REMOVE_COLUMN_WIDTH)

        # Column 0 - parameter names
        for row in range(self.n_rows):
            self._create_name_cell(row)

        # Column 1 ... n - values + "remove column" button in the last row
        for i, plan_num in enumerate(self.plan_order):
            col = i + 1
            self.tbl.setColumnWidth(col, self.COLUMN_WIDTH)
            for row in range(self.n_rows):
                self._create_value_cell(row, col, plan_num)
            self._create_remove_plan_cell(remove_col_row, col, plan_num)

        # Column n + 1 - one combo for every row
        for row in range(self.n_rows):
            self._create_row_combo_cell(row, row_combo_col)

        # Last column - "remove row" button
        for row in range(self.n_rows):
            self._create_remove_row_cell(row, remove_row_col)

    def _create_name_cell(self, row: int) -> None:
        """
        Create the label of column 0 (parameter name)

        :param row: Row number = parameter index (0-based)
        """
        label = QLabel(self._row_label(row))
        label.setObjectName("param_name")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setProperty("group", str(self._param_group(row)))
        self.tbl.setCellWidget(row, 0, label)

    def _create_value_cell(self, row: int, col: int, plan_num: int) -> None:
        """
        Create the textbox of one cell (value of parameter <row> in plan <plan_num>)

        :param row: Row number = parameter index (0-based)
        :param col: Column number in the table
        :param plan_num: Number of the plan of this column
        """
        textbox = QLineEdit()
        textbox.setValidator(QIntValidator())
        textbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        textbox.setProperty("group", str(self._param_group(row)))
        textbox.textEdited.connect(lambda value, p=plan_num, idx=row: self.update_parameter_method(p, idx, value))
        self.tbl.setCellWidget(row, col, textbox)

    def _create_row_combo_cell(self, row: int, col: int) -> None:
        """
        Create the combo at the end of the row. Its values depend on the row (see _row_options).
        Starts with no selection ("-").
        textActivated is emitted only when the user picks a value.

        :param row: Row number = parameter index (0-based)
        :param col: Column number in the table (the column after the plans)
        """
        combo = NoWheelComboBox()
        combo.setObjectName("row_combo")
        combo.addItems(self._row_options(row))
        combo.setPlaceholderText("-")
        combo.setCurrentIndex(-1)
        combo.setProperty("group", str(self._param_group(row)))
        combo.textActivated.connect(lambda value, idx=row: self.set_parameter_for_all_plans_method(idx, value))
        self.tbl.setCellWidget(row, col, combo)

    def _create_remove_row_cell(self, row: int, col: int) -> None:
        """
        Create the "remove row" button at the end of the row.
        The fixed parameters (PARAM_NAMES) can not be removed.

        :param row: Row number = parameter index (0-based)
        :param col: Column number in the table (the last column)
        """
        btn = QPushButton("✕")
        if row < len(self.PARAM_NAMES):
            btn.setObjectName("remove_button_disabled")
            btn.setDisabled(True)
        else:
            btn.setObjectName("remove_button")
            btn.setToolTip(f"מחק שורה {self._row_label(row)} ({row + 1})")
            btn.clicked.connect(lambda _, idx=row: self.remove_sp_method(idx))
        self.tbl.setCellWidget(row, col, btn)

    def _create_remove_plan_cell(self, row: int, col: int, plan_num: int) -> None:
        """
        Create the "remove column" button at the end of the column

        :param row: Row number in the table (the last row)
        :param col: Column number in the table
        :param plan_num: Number of the plan of this column
        """
        btn = QPushButton("✕")
        btn.setObjectName("remove_button")
        btn.setToolTip(f"מחק תוכנית P{plan_num}")
        btn.clicked.connect(lambda _, p=plan_num: self.remove_plan_method(p))
        self.tbl.setCellWidget(row, col, btn)

    # ============================== Logic ============================== #
    def _clear_view(self) -> None:
        """
        Clear the table
        """
        self.tbl.clearContents()
        self.tbl.setRowCount(0)
        self.tbl.setColumnCount(0)
        self.plan_order = []
        self.n_rows = 0

    def _fill_table(self, by_plan: dict[int, list]) -> None:
        """
        Fill the table with values.
        setText does not emit textEdited, so the controller is not called here.

        :param by_plan: {plan number: list of values}
        """
        for i, plan_num in enumerate(self.plan_order):
            col = i + 1
            for row, value in enumerate(by_plan[plan_num]):
                textbox = self.tbl.cellWidget(row, col)
                if isinstance(textbox, QLineEdit):
                    textbox.setText("" if value is None else str(value))

    @staticmethod
    def _normalize(parameters: dict) -> dict[int, list]:
        """
        {"1": [...], "5": [...], "2": [...]} -> {1: [...], 5: [...], 2: [...]}
        Keeps the original order of the keys (dict keeps insertion order).
        Skips keys that are not numbers.
        """
        by_plan = {}
        for plan, values in (parameters or {}).items():
            try:
                by_plan[int(plan)] = list(values or [])
            except (TypeError, ValueError):
                continue
        return by_plan

    def _row_label(self, i: int) -> str:
        """
        First rows -> PARAM_NAMES, the rest -> Min, Type, Max, Min, Type, Max ...
        """
        if i < len(self.PARAM_NAMES):
            return self.PARAM_NAMES[i]
        return self.SUB_LABELS[(i - len(self.PARAM_NAMES)) % len(self.SUB_LABELS)]

    def _row_options(self, i: int) -> list[str]:
        """
        Values of the combo at the end of the row (same logic as _row_label):
        first rows -> PARAM_OPTIONS, the rest -> SUB_OPTIONS in rotation
        """
        if i < len(self.PARAM_OPTIONS):
            return self.PARAM_OPTIONS[i]
        return self.SUB_OPTIONS[(i - len(self.PARAM_OPTIONS)) % len(self.SUB_OPTIONS)]

    def _param_group(self, i: int) -> int:
        """
        Color group of the row (0 ... GROUP_COLORS_COUNT - 1):
            rows 0-2  -> group 0  (first 3)
            rows 3-6  -> group 1  (the rest of PARAM_NAMES)
            then every 3 rows -> group 2, 3, 4, 0, 1 ...
        """
        if i < self.FIRST_GROUP_SIZE:
            group = 0
        elif i < len(self.PARAM_NAMES):
            group = 1
        else:
            group = 2 + (i - len(self.PARAM_NAMES)) // len(self.SUB_LABELS)
        return group % self.GROUP_COLORS_COUNT