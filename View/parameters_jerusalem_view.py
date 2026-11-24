from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIntValidator
from PyQt6.QtWidgets import (
    QAbstractItemView,
    QHeaderView,
    QLabel,
    QLineEdit,
    QTableWidget,
    QVBoxLayout,
)

from Modules.Constants.style import parameters_jerusalem_style
from View.base_view import BaseView


class ParametersJerusalemView(BaseView):
    """
    One table (right to left):
        מספר | שם | תוכנית 1 | תוכנית 2 | ...

    All the data arrives in show_view() - the view keeps no data of its own.
    Every item of parameters_data (SetParameters object or dict) has:
        name   = 'DesignVer'
        values = {'1': 1, '2': 1, '3': 1, '4': 1, '6': 1, ...}   key = plan number (str)

    The view never changes the data itself: every edit calls the controller,
    the controller updates the model and calls show_view() again.
    """
    # ---------- Columns ---------- #
    COL_NUMBER  = 0
    COL_NAME    = 1
    FIXED_HEADERS = ["מספר", "שם"]
    FIXED_WIDTHS  = [60, 210]
    PLAN_COLUMN_WIDTH = 95
    ROW_HEIGHT = 36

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
        self.update_parameter_method = None     # (param_name: str, plan_num: str, value: str)

        # Self
        self.setLayout(self._create_root())
        self.setObjectName("RootWidget")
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

        self._init_table(len(parameters_data), plan_order)
        for row, param in enumerate(parameters_data):
            self._create_row(row, param, plan_order)

        self.show()

    # ============================== Layout ============================== #
    def _create_root(self) -> QVBoxLayout:
        """
        Set the root objects and return their layout.
        """
        self.tbl = self._create_table()

        root_layout = QVBoxLayout()
        root_layout.addWidget(self.tbl)

        return root_layout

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

        :param n_rows: Number of parameters
        :param plan_order: Plan numbers of the plan columns
        """
        n_fixed = len(self.FIXED_HEADERS)

        self.tbl.setRowCount(n_rows)
        self.tbl.setColumnCount(n_fixed + len(plan_order))

        self.tbl.setHorizontalHeaderLabels(self.FIXED_HEADERS + [f"תוכנית {p}" for p in plan_order])
        for col, width in enumerate(self.FIXED_WIDTHS):
            self.tbl.setColumnWidth(col, width)
        for i in range(len(plan_order)):
            self.tbl.setColumnWidth(n_fixed + i, self.PLAN_COLUMN_WIDTH)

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



# from Modules.Constants.style import parameters_jerusalem_style
# from View.base_view import BaseView
#
#
# class ParametersJerusalemView(BaseView):
#     MOVE_NAME_WIDTH = 70
#     CHECKBOX_WIDTH = 70
#
#     def __init__(self):
#         super().__init__()
#         # Fields
#         self.table = None
#
#         # Self
#         self.setStyleSheet(parameters_jerusalem_style)
#         self.setLayout(self._create_root())
#         self.hide()
#
#     def show_view(self, parameters_data, programs) -> None:
#         self._clear_view()
#
#         self.table.setColumnCount(len(programs))
#         self.table.setHorizontalHeaderLabels([str(p) for p in programs])
#         self.add_row_to_table(self.table)
#
#         for idx, data in enumerate (parameters_data):
#             name = data["name"]
#             values = data["values"]
#
#
#         self.show()
#
#     # ============================== Layout ============================== #
#     def _create_root(self):
#         """
#         Set the root objects and return their layout.
#         """
#         self.table = self.create_table(column_count=0)
#         # Up
#         # self.scroll_layout = self.create_h_layout(remove_margin=True)  # Scroll
#         # self.scroll_layout.setSpacing(16)  # Scroll
#         # self.scroll_area = self.init_scroll(self.scroll_layout)  # QScrollArea
#         #
#         # # Down
#         # callback = lambda _: self.add_set_method()
#         # self.btn_add = self.create_button("הוסף", callback_clicked= callback)
#
#         # Root Layout
#         return self.create_v_layout([self.table])
#
#
#     # def _create_group(self, group_parameters: list, group_name: str):
#     #     """
#     #     Create the layout of his group
#     #
#     #     :param group_parameters: Data
#     #     :param group_name: min/max/type
#     #     :return:
#     #     """
#     #     # group
#     #     group_label = self.create_label(name=group_name, center=True)
#     #     columns_layout = self.create_h_layout()
#     #
#     #     for set_data in group_parameters:
#     #         # Column
#     #         col_layout = self.create_v_layout()
#     #
#     #         # Column name
#     #         label = self.create_label(name=str(0))
#     #         textbox = self.create_textbox(text=set_data["name"])
#     #         layout = self.create_h_layout([label, 10, "s", textbox])
#     #         col_layout.addLayout(layout)
#     #
#     #         # Column rows
#     #         idx = 1
#     #         for key, value in set_data["values"].items():
#     #             label = self.create_label(name=str(key))
#     #             callback = lambda v, row=idx, name=set_data["name"]: self.update_param_method(v, group_name, name, row)
#     #             textbox = self.create_textbox(text=str(value), callback_text_edited=callback)
#     #             col_layout.addLayout(self.create_h_layout([label, 10, "s", textbox]))
#     #             idx = idx + 1
#     #
#     #         callback = lambda _, name=set_data["name"]: self.remove_set_method(group_name, name)
#     #         btn = self.create_button(text="מחק", callback_clicked=callback)
#     #         col_layout.addWidget(btn)
#     #
#     #         callback = lambda combo_value, name=set_data["name"]: self.update_set_method(group_name, name, combo_value)
#     #         combo = self.create_combo(data=[str(i) for i in range(1, 33)], callback_text_changed=callback)
#     #         col_layout.addWidget(combo)
#     #
#     #         columns_layout.addWidget(self.create_widget(layout=col_layout))
#     #
#     #     return self.create_v_layout([group_label, columns_layout])
#
#
#     # # ============================== Logic ============================== #
#     def _clear_view(self) -> None:
#         """
#         Clear all the objects in the view
#         """
#         # self.clear_widget_from_layout([self.scroll_layout])
#         self.table.setRowCount(0)
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#     #
#     #
#     #
#     #
#     #
#     #
#     #
#     #
#     #
#     #
#     #
#     #
#     #
#     #
#     #
#     # ============================== Layout ============================== #
#
#     # def _init_table(self, possible_channels, card_number):
#     #     """
#     #     Create table without values and config the table.
#     #     """
#     #     tbl = self.create_table(row_count=0, column_count=2, even_row_color=True, vertical_header=False, stretch_horizontal_header=True, choosing=False, focus=False, horizontal_header=["מספר", "חיווט"])
#     #     tbl.setObjectName("tbl")
#     #     tbl.setColumnWidth(0, self.MOVE_NAME_WIDTH)
#     #     tbl.setColumnWidth(1, self.CHECKBOX_WIDTH)
#     #     tbl.verticalHeader().setMinimumSectionSize(40)  # Set minimum size
#     #
#     #     for row_num in range (24):
#     #         self.add_row_to_table(tbl)
#     #
#     #         self._create_col_0(tbl, row_num)
#     #         self._create_col_1(tbl, card_number, row_num, possible_channels)
#     #
#     #     self.table_dict[card_number] = tbl
#     #
#     #     return tbl
#     #
#     # def _create_io_column(self, table, card_number):
#     #     """
#     #     Create QWidget with all the components of the card (title, table, button) and order it as vertical layout
#     #
#     #     :param table: The table of the card
#     #     :param card_number: Number of the card
#     #     :return:
#     #     """
#     #     # QWidgets
#     #     container       = self._create_container()
#     #     title           = self.create_label(name=f"IO_0{card_number}", object_name="title", center=True)
#     #     remove_button   = self._create_remove_btn(card_number)
#     #
#     #     # Layout
#     #     container_layout = self.create_v_layout([title, table, remove_button])
#     #     container.setLayout(container_layout)
#     #
#     #     #
#     #     self.scroll_layout.addWidget(container)
#     #
#     # def _create_col_0(self, tbl, row_num: int):
#     #     font = self.create_font(family="Arial", size=16)
#     #     label = self.create_label(str(row_num + 1), center=True, font=font)
#     #     tbl.setCellWidget(row_num, 0, label)
#     #
#     # def _create_col_1(self, tbl, card_number, row_num: int, possible_channels: list[str]) -> None:
#     #     """
#     #     Create and initialize the combo that manage the logic of changing channel
#     #
#     #     :param tbl: The table of the card
#     #     :param card_number: Number of the card
#     #     :param row_num: Row number of the card
#     #     :param possible_channels: List of possible channels
#     #     """
#     #     callback = lambda value, idx=row_num: self.update_channel_method(card_number, idx, value)
#     #     combo = self.create_combo(data=possible_channels, callback_text_changed=callback, add_dash=True, disable_wheel_event=True)
#     #     tbl.setCellWidget(row_num, 1, combo)
#     #
#     # def _create_remove_btn(self, card_number) -> QPushButton:
#     #     """
#     #     Create and initialize the button of removing IO24 card
#     #
#     #     :param card_number: Number of the card
#     #     """
#     #     callback = lambda _: self.remove_io_method(card_number)
#     #     remove_button = self.create_button("מחק", callback_clicked=callback, object_name="remove_button")
#     #
#     #     return remove_button
#     #
#     # def _create_container(self) -> QWidget:
#     #     """
#     #      Create and initialize the container widget that holds all the components of the card
#     #     """
#     #     wrap = self.create_widget(object_name="column_wrap")
#     #     wrap.setFixedWidth(self.MOVE_NAME_WIDTH + self.CHECKBOX_WIDTH + 80)
#     #
#     #     return wrap
#     #
#     # # ============================== Logic ============================== #
#
#     # def _fill_table(self, table, channels):
#     #     """
#     #     Fill the table with values.
#     #
#     #     :param table: The table to be filled
#     #     :param channels: All moves that belong to the image(table)
#     #     """
#     #     for channel in channels:
#     #         if channel["name"] == "":
#     #             continue
#     #         row_num = channel["channel"] - 1
#     #         combo = table.cellWidget(row_num, 1)
#     #         combo.setCurrentText(channel["name"])
#     #
