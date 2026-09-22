from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QTableWidget, QComboBox, QHeaderView, QLineEdit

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
        callback = lambda: self.add_detector_method("Variable Name", "-", "Detector Name", "-", 0)
        add_detector_btn = self.create_button('הוסף גלאי', callback, object_name="add_button")

        # Button Layout
        btn_layout = self.create_h_layout([add_detector_btn])

        # Root Layout
        self.root_layout = self.create_v_layout([self.tbl, btn_layout])

        # Self
        self.setLayout(self.root_layout)
        self.setStyleSheet(detector_panel_style)
        self.setObjectName("RootWidget")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.hide()

    # ============================== Layout ============================== #
























    def _set_table(self):
        self.tbl = QTableWidget(0, 6, self)
        self.tbl.setHorizontalHeaderLabels(["מחיקה", "שם משתנה", "סוג גלאי", "שם גלאי", "מופע תנועה", "יח' הארכה"])
        self.tbl.setColumnWidth(0, 80)                            # set column to width of 80px
        self.tbl.verticalHeader().setVisible(False)
        self.tbl.verticalHeader().setDefaultSectionSize(60)                     # default row size
        self.tbl.setObjectName("RootTable")

        header = self.tbl.horizontalHeader()                                    # get horizontal header
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)            # set fixed width to column 0
        for col in range(1, self.tbl.columnCount()):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.Stretch)    # set each column to stretch
























    def show_view(self, detector_list: list, all_types, all_moves_names):
        # Data
        self.tbl.setRowCount(0)
        self.all_types = all_types
        self.all_moves_names = all_moves_names

        # Fill Table
        for idx, detector in enumerate (detector_list):
            var_name        = detector["var_name"]         # str
            class_name      = detector["class_name"]       # str
            detector_name   = detector["datector_name"]    # str
            move_name       = detector["move_name"]        # str
            ext_unit        = detector["ext_unit"]         # int

            self.add_row_to_table(self.tbl)

            # Add Remove Button (col 0)
            callback = lambda _, var=var_name: self.remove_detector_method(var)
            remove_btn = self.create_button(text="X", callback_clicked=callback, object_name="remove_button")
            self.tbl.setCellWidget(idx, 0, remove_btn)

            # Add "var name" (col 1)
            variable_line_edit = self.create_textbox(text=var_name)
            variable_line_edit.editingFinished.connect(lambda le=variable_line_edit, var=var_name: self.update_variable_name_method(var, le.text()))
            self.tbl.setCellWidget(idx, 1, variable_line_edit)

            # Add "class name" (col 2)
            combo = self.create_combo(data=self.all_types, disable_wheel_event=True, set_value=class_name, add_dash=True)
            combo.currentIndexChanged.connect(lambda _, c=combo, var=var_name: self.update_detector_type_method(c.currentText(), var))
            self.tbl.setCellWidget(idx, 2, combo)

            # Add "detector name" (col 3)
            line_edit = self.create_textbox(text=detector_name)
            line_edit.editingFinished.connect(lambda le=line_edit, var=var_name: self.update_detector_name_method(var, le.text()))
            self.tbl.setCellWidget(idx, 3, line_edit)

            # Add "move name" (col 4)
            callback = lambda text, var=var_name: self.update_move_name_method(text, var)
            combo = self.create_combo(self.all_moves_names, callback_text_changed=callback, add_dash=True, disable_wheel_event=True)
            # combo.currentIndexChanged.connect()
            self.tbl.setCellWidget(idx, 4, combo)

            # set value to combo
            if move_name in self.all_moves_names:
                combo.setCurrentText(move_name)
            else:
                combo.setCurrentIndex(0)

            # add ext unit (col 5)
            line_edit = self.create_textbox(text=str(ext_unit))
            line_edit.editingFinished.connect(lambda le=line_edit, var=var_name: self.update_ext_unit_method(var, int(le.text())))
            self.tbl.setCellWidget(idx, 5, line_edit)

        self.show()

    # ============================== Create ============================== #
