from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QTableWidget, QHeaderView

from Utilities.enums import DetectorType
from Utilities.style import detector_panel_style
from View.base_view import BaseView


class DetectorView(BaseView):
    def __init__(self):
        super().__init__()

        # Controller Methods
        self.remove_detector_method         = None
        self.add_detector_method            = None
        self.update_variable_name_method    = None
        self.update_detector_type_method    = None
        self.update_move_name_method        = None
        self.update_detector_name_method    = None
        self.update_ext_unit_method         = None

        # Table
        self._set_table()

        # Button
        callback = lambda: self.add_detector_method("Variable Name", DetectorType.D, "Detector Name", "-", 0)
        add_detector_btn = self.create_button('הוסף גלאי', callback_clicked=callback, object_name="add_button")

        btn_layout = self.create_h_layout([add_detector_btn])               # Button Layout
        self.root_layout = self.create_v_layout([self.tbl, btn_layout])     # Root Layout

        # Self
        self.setLayout(self.root_layout)
        self.setStyleSheet(detector_panel_style)
        self.setObjectName("RootWidget")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.hide()

    def show_view(self, detector_list: list, all_types, all_moves_names):
        # Data
        self.remove_all_rows_from_table(self.tbl)
        self.all_types = [detector.value for detector in all_types]
        self.all_moves_names = all_moves_names

        # Fill Table
        for idx, detector in enumerate (detector_list):
            var_name        = detector["var_name"]         # str
            class_name      = detector["class_name"].value # str
            detector_name   = detector["datector_name"]    # str
            move_name       = detector["move_name"]        # str
            ext_unit        = detector["ext_unit"]         # int

            self.add_row_to_table(self.tbl)

            self._create_col_0(var_name, idx)                   # Add Remove Button (col 0)
            self._create_col_1(var_name, idx)                   # Add "var name" (col 1)
            self._create_col_2(var_name, idx, class_name)       # Add "class name" (col 2)
            self._create_col_3(var_name, idx, detector_name)    # Add "detector name" (col 3)
            self._create_col_4(var_name, idx, move_name)        # Add "move name" (col 4)
            self._create_col_5(var_name, idx, ext_unit)         # add ext unit (col 5)

        self.show()

    # ============================== Layout ============================== #
    def _set_table(self):
        headers = ["מחיקה", "שם משתנה", "סוג גלאי", "שם גלאי", "מופע תנועה", "יח' הארכה"]
        self.tbl = self.create_table(row_count=0, column_count=6, parent=self, horizontal_header=headers, vertical_header=False)
        # self.tbl = QTableWidget(0, 6, self)
        # self.tbl.setHorizontalHeaderLabels()
        self.tbl.setColumnWidth(0, 80)                            # set column to width of 80px
        # self.tbl.verticalHeader().setVisible(False)
        self.tbl.verticalHeader().setDefaultSectionSize(60)                     # default row size
        self.tbl.setObjectName("RootTable")

        header = self.tbl.horizontalHeader()                                    # get horizontal header
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)            # set fixed width to column 0
        for col in range(1, self.tbl.columnCount()):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.Stretch)    # set each column to stretch

    def _create_col_0(self, var_name: str, idx: int):
        callback = lambda _, var=var_name: self.remove_detector_method(var)
        remove_btn = self.create_button(text="X", callback_clicked=callback, object_name="remove_button")
        self.tbl.setCellWidget(idx, 0, remove_btn)

    def _create_col_1(self, var_name: str, idx: int):
        callback = lambda value, var=var_name: self.update_variable_name_method(var, value)
        variable_line_edit = self.create_textbox(text=var_name, callback_text_edited=callback)
        self.tbl.setCellWidget(idx, 1, variable_line_edit)

    def _create_col_2(self, var_name: str, idx: int, class_name: str):
        # col_2 = self.create_button("N")
        # tbl.setCellWidget(row_num, 2, col_2)
        callback = lambda value, var=var_name: self.update_detector_type_method(value, var)

        combo = self.create_combo(data=self.all_types, disable_wheel_event=True, set_value=class_name, add_dash=True, callback_text_changed=callback)
        self.tbl.setCellWidget(idx, 2, combo)

    def _create_col_3(self, var_name: str, idx: int, detector_name: str):
        callback = lambda value, var=var_name: self.update_detector_name_method(var, value)
        line_edit = self.create_textbox(text=detector_name, callback_text_changed=callback)
        self.tbl.setCellWidget(idx, 3, line_edit)

    def _create_col_4(self, var_name: str, idx: int, move_name: str):
        callback = lambda text, var=var_name: self.update_move_name_method(text, var)
        combo = self.create_combo(self.all_moves_names, callback_text_changed=callback, add_dash=True, disable_wheel_event=True)
        self.tbl.setCellWidget(idx, 4, combo)

        # set value to combo
        if move_name in self.all_moves_names:
            combo.setCurrentText(move_name)
        else:
            combo.setCurrentIndex(0)

    def _create_col_5(self, var_name: str, idx: int, ext_unit: int):
        callback = lambda value, var=var_name: self.update_ext_unit_method(var, int(value))
        line_edit = self.create_textbox(text=str(ext_unit), callback_text_changed=callback)
        self.tbl.setCellWidget(idx, 5, line_edit)

    # ============================== Create ============================== #
