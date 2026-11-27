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

from Modules.Constants.style import parameters_jerusalem_style
from View.base_view import BaseView


class ParametersJerusalemView(BaseView):
    """
    One table (right to left):
        מספר | שם | תוכנית 1 | תוכנית 2 | ... | ✕        <- "remove row" button at the end of every parameter
                    ✕          ✕                         <- last row: "remove column" button for every plan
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
    REMOVE_COLUMN_WIDTH = 50
    ROW_HEIGHT = 36

    MAX_PLAN_NUMBER = 999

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
        self.add_parameter_method       = None     # (param_name: str)
        self.remove_plan_method         = None     # (plan_num: str)
        self.remove_parameter_method    = None     # (param_name: str)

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
        """
        self._clear_view()

        plan_order = self._get_plan_order(parameters_data, programs)

        n_rows = len(parameters_data)
        self._init_table(n_rows, plan_order)
        for row, param in enumerate(parameters_data):
            self._create_row(row, param, plan_order)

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
            ─────────────────     <- separator
                       פרמטר
            [   שם פרמטר     ]
            [  הוסף פרמטר    ]     (the button uses the name)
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

        # Parameter - add row (rows are identified by name, so a name is needed)
        param_label = self._create_panel_label("פרמטר", "side_section", Qt.AlignmentFlag.AlignCenter)

        self.edit_param_name = QLineEdit()
        self.edit_param_name.setObjectName("param_name_input")
        self.edit_param_name.setPlaceholderText("שם פרמטר")
        self.edit_param_name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.edit_param_name.returnPressed.connect(self._on_add_parameter)      # Enter = add

        self.btn_add_row = QPushButton("הוסף פרמטר")
        self.btn_add_row.setObjectName("add_button")
        self.btn_add_row.clicked.connect(lambda _: self._on_add_parameter())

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
        layout.addWidget(self._create_separator())
        layout.addSpacing(12)

        layout.addWidget(param_label)
        layout.addWidget(self.edit_param_name)
        layout.addWidget(self.btn_add_row)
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
        remove_col = n_fixed + len(plan_order)      # last column

        self.tbl.setRowCount(n_rows + 1)
        self.tbl.setColumnCount(remove_col + 1)

        self.tbl.setHorizontalHeaderLabels(self.FIXED_HEADERS + [f"תוכנית {p}" for p in plan_order] + [""])
        for col, width in enumerate(self.FIXED_WIDTHS):
            self.tbl.setColumnWidth(col, width)
        for i in range(len(plan_order)):
            self.tbl.setColumnWidth(n_fixed + i, self.PLAN_COLUMN_WIDTH)
        self.tbl.setColumnWidth(remove_col, self.REMOVE_COLUMN_WIDTH)

    def _create_row(self, row: int, param, plan_order: list[str]) -> None:
        """
        Create all the cells of one parameter

        :param row: Row number
        :param param: SetParameters object
        :param plan_order: Plan numbers of the plan columns
        """
        name      = self._text(self._get(param, "name"))
        values    = self._get(param, "values") or {}
        row_group = self._row_group(name)

        self._create_label_cell(row, self.COL_NUMBER, str(row + 1), "number_cell", row_group)
        self._create_label_cell(row, self.COL_NAME, name, "name_cell", row_group)

        n_fixed = len(self.FIXED_HEADERS)
        for i, plan_num in enumerate(plan_order):
            self._create_value_cell(row, n_fixed + i, name, plan_num, values.get(plan_num), row_group)

        # Last column - "remove row" button
        self._create_remove_parameter_cell(row, n_fixed + len(plan_order), name)

    def _create_label_cell(self, row: int, col: int, text: str, object_name: str, row_group: str) -> None:
        """
        Create a read-only label cell
        """
        label = QLabel(text)
        label.setObjectName(object_name)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setProperty("row_group", row_group)
        self.tbl.setCellWidget(row, col, label)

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
        btn.clicked.connect(lambda _, n=param_name: self._on_remove_parameter(n))
        self.tbl.setCellWidget(row, col, btn)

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

    def _on_add_parameter(self) -> None:
        """
        Send the new parameter name to the controller. Empty name -> nothing happens.
        """
        name = self.edit_param_name.text().strip()
        if not name or not self.add_parameter_method:
            return
        self.add_parameter_method(name)
        self.edit_param_name.clear()

    def _on_remove_plan(self, plan_num: str) -> None:
        """
        Send the plan number to remove to the controller
        """
        if self.remove_plan_method:
            self.remove_plan_method(plan_num)

    def _on_remove_parameter(self, param_name: str) -> None:
        """
        Send the parameter name to remove to the controller
        """
        if self.remove_parameter_method:
            self.remove_parameter_method(param_name)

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