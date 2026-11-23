from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIntValidator
from PyQt6.QtWidgets import (
    QAbstractItemView,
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


class ParametersNTAView(BaseView):
    """
    One table:
        column 0          = parameter name (PARAM_NAMES, then Min, Type, Max, Min, Type, Max ...)
        column 1 ... n    = plans, in the order they arrive from the model (P1, P5, P2 ... gaps allowed)
        last column       = "remove row" button for every parameter
        last row          = "remove column" button for every plan

    The view never changes the data itself: every action calls the controller,
    the controller updates the model and calls show_view() again.

    Row colors are defined in nta_parameters_panel_style by the "group" property.
    """
    NAME_COLUMN_WIDTH = 120
    COLUMN_WIDTH = 70
    REMOVE_COLUMN_WIDTH = 50
    ROW_HEIGHT = 40

    # Names of the first parameters (more can be added later)
    PARAM_NAMES = ["Var", "Str", "Cycle", "SYmin", "SYmax", "SYtype", "SYoffset"]
    # Labels of the remaining parameters, used in rotation
    SUB_LABELS = ["Min", "Type", "Max"]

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
        self.add_row_method             = None     # ()
        self.remove_row_method          = None     # (param_index: int)
        self.update_parameter_method    = None     # (plan_num: int, param_index: int, value: str)

        # Self
        self.setLayout(self._create_root())
        self.setObjectName("RootWidget")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)    # so #RootWidget background is painted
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
    def _create_root(self) -> QVBoxLayout:
        """
        Set the root objects and return their layout.
        """
        # Up
        self.tbl = self._create_table()

        # Down - add row
        self.btn_add_row = QPushButton("הוסף שורה (פרמטר)")
        self.btn_add_row.setObjectName("add_button")
        self.btn_add_row.clicked.connect(lambda _=False: self.add_row_method())

        # Down - add plan (with plan number, because the numbers can have gaps)
        self.spin_plan_number = QSpinBox()
        self.spin_plan_number.setObjectName("plan_number")
        self.spin_plan_number.setRange(1, self.MAX_PLAN_NUMBER)
        self.spin_plan_number.setPrefix("P")
        self.spin_plan_number.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.btn_add_plan = QPushButton("הוסף עמודה (תוכנית)")
        self.btn_add_plan.setObjectName("add_button")
        self.btn_add_plan.clicked.connect(lambda _=False: self.add_plan_method(self.spin_plan_number.value()))

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.btn_add_row)
        btn_layout.addStretch(1)
        btn_layout.addWidget(self.spin_plan_number)
        btn_layout.addWidget(self.btn_add_plan)

        # Root Layout
        root_layout = QVBoxLayout()
        root_layout.addWidget(self.tbl)
        root_layout.addLayout(btn_layout)

        return root_layout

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
        Create the rows and columns (headers + labels + textboxes + remove buttons) without values.
        """
        n_plans = len(self.plan_order)
        remove_row_col = n_plans + 1        # last column
        remove_col_row = self.n_rows        # last row

        self.tbl.setRowCount(self.n_rows + 1)
        self.tbl.setColumnCount(n_plans + 2)

        # Headers
        self.tbl.setHorizontalHeaderLabels(["פרמטר"] + [f"P{p}" for p in self.plan_order] + [""])
        self.tbl.setColumnWidth(0, self.NAME_COLUMN_WIDTH)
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

    def _create_remove_row_cell(self, row: int, col: int) -> None:
        """
        Create the "remove row" button at the end of the row

        :param row: Row number = parameter index (0-based)
        :param col: Column number in the table (the last column)
        """
        btn = QPushButton("✕")
        btn.setObjectName("remove_button")
        btn.setToolTip(f"מחק שורה {self._row_label(row)} ({row + 1})")
        btn.clicked.connect(lambda _=False, idx=row: self.remove_row_method(idx))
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
        btn.clicked.connect(lambda _=False, p=plan_num: self.remove_plan_method(p))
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
