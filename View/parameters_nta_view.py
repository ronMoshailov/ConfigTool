from Modules.Constants.style import nta_parameters_panel_style
from View.base_view import BaseView


class ParametersNTAView(BaseView):
    """
    One table:
        column 0 = parameter name (PARAM_NAMES, then Min, Type, Max, Min, Type, Max ...)
        column 1+ = plans (P1, P2, ...)
    Row colors are defined in nta_parameters_panel_style by the "group" property.
    """
    NAME_COLUMN_WIDTH = 120
    COLUMN_WIDTH = 70

    # Names of the first parameters (more can be added later)
    PARAM_NAMES = ["Var", "Str", "Cycle", "SYmin", "SYmax", "SYtype", "SYoffset"]
    # Labels of the remaining parameters, used in rotation
    SUB_LABELS = ["Min", "Type", "Max"]

    # Row groups: first 3 rows, then the rest of PARAM_NAMES, then every len(SUB_LABELS) rows
    FIRST_GROUP_SIZE = 3
    GROUP_COLORS_COUNT = 5      # number of group colors defined in the style (group="0" ... group="4")

    def __init__(self):
        super().__init__()
        # Fields
        self.plan_order = []        # plan number of each plan column (index -> plan number)

        # Controller Methods
        self.add_plan_method            = None     # ()
        self.add_row_method             = None     # ()
        self.update_parameter_method    = None     # (plan_num: int, param_index: int, value: str)

        # Self
        self.setLayout(self._create_root())
        self.setObjectName("RootWidget")
        self.setStyleSheet(nta_parameters_panel_style)
        self.hide()

    def show_view(self, parameters: dict) -> None:
        """
        Builds and displays the NTA parameters table

        :param parameters: Dict in the format {"1": [v1, v2, ...], "2": [...], ...}
                           key = plan number, value = list of parameter values
        """
        self._clear_view()

        by_plan = self._normalize(parameters)
        self.plan_order = sorted(by_plan)
        n_rows = max((len(v) for v in by_plan.values()), default=0)

        # create
        self._init_table(n_rows)

        # fill
        self._fill_table(by_plan)

        self.show()

    # ============================== Layout ============================== #
    def _create_root(self):
        """
        Set the root objects and return their layout.
        """
        # Up
        self.tbl = self.create_table(row_count=0, column_count=0, vertical_header=False, choosing=False, focus=False)
        self.tbl.setObjectName("tbl")

        # Down
        callback = lambda _: self.add_plan_method()
        self.btn_add_plan = self.create_button("הוסף עמודה (תוכנית)", callback_clicked=callback, object_name="add_button")

        callback = lambda _: self.add_row_method()
        self.btn_add_row = self.create_button("הוסף שורה (פרמטר)", callback_clicked=callback, object_name="add_button")

        btn_layout = self.create_h_layout([self.btn_add_row, self.btn_add_plan])

        # Root Layout
        return self.create_v_layout([self.tbl, btn_layout])

    def _init_table(self, n_rows: int) -> None:
        """
        Create the rows and columns (headers + labels + textboxes) without values.

        :param n_rows: Number of parameters (rows)
        """
        self.tbl.setRowCount(n_rows)
        self.tbl.setColumnCount(1 + len(self.plan_order))

        # Headers
        self.tbl.setHorizontalHeaderLabels(["פרמטר"] + [f"P{p}" for p in self.plan_order])
        self.tbl.setColumnWidth(0, self.NAME_COLUMN_WIDTH)

        # Column 0 - parameter names
        for row in range(n_rows):
            self._create_name_cell(row)

        # Column 1+ - values
        for i, plan_num in enumerate(self.plan_order):
            col = i + 1
            self.tbl.setColumnWidth(col, self.COLUMN_WIDTH)
            for row in range(n_rows):
                self._create_value_cell(row, col, plan_num)

    def _create_name_cell(self, row: int) -> None:
        """
        Create the label of column 0 (parameter name)
        """
        label = self.create_label(self._row_label(row), object_name="param_name", center=True)
        label.setProperty("group", str(self._param_group(row)))
        self.tbl.setCellWidget(row, 0, label)

    def _create_value_cell(self, row: int, col: int, plan_num: int) -> None:
        """
        Create the textbox of one cell (value of parameter <row> in plan <plan_num>)

        :param row: Row number = parameter index (0-based)
        :param col: Column number in the table
        :param plan_num: Number of the plan of this column
        """
        callback = lambda value, p=plan_num, idx=row: self.update_parameter_method(p, idx, value)
        textbox = self.create_textbox(callback_text_edited=callback, int_validator=True)
        textbox.setProperty("group", str(self._param_group(row)))
        self.tbl.setCellWidget(row, col, textbox)

    # ============================== Logic ============================== #
    def _clear_view(self) -> None:
        """
        Clear the table
        """
        self.tbl.clearContents()
        self.tbl.setRowCount(0)
        self.tbl.setColumnCount(0)
        self.plan_order = []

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
                if textbox is not None:
                    textbox.setText("" if value is None else str(value))

    @staticmethod
    def _normalize(parameters: dict) -> dict[int, list]:
        """
        {"1": [...], "10": [...], "2": [...]} -> {1: [...], 10: [...], 2: [...]}
        Keys become int so sorting is numeric (1, 2, ..., 10) and not as text (1, 10, 2).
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