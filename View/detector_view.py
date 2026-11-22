from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QTableWidget, QHeaderView

from Utilities.enums import DetectorType
from Utilities.style import detector_panel_style
from View.base_view import BaseView


class DetectorView(BaseView):
    def __init__(self):
        super().__init__()
        # Field
        self.tbl = None

        # Controller Methods
        self.add_detector_method = None
        self.remove_detector_method = None
        self.update_variable_name_method = None
        self.update_detector_type_method = None
        self.update_move_name_method = None
        self.update_detector_name_method = None
        self.update_ext_unit_method = None

        # Self
        self.setLayout(self._create_root_layout())
        self.setStyleSheet(detector_panel_style)
        self.setObjectName("RootWidget")
        self.hide()

    def show_view(self, detector_list: list[dict], all_moves_names):
        # Data
        self.remove_all_rows_from_table(self.tbl)
        self.all_moves_names = all_moves_names

        # Fill Table
        for idx, detector in enumerate (detector_list):
            var_name        = detector["var_name"]         # str
            class_name      = detector["class_name"]       # DetectorType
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
    def _create_root_layout(self):
        """
        Create the root layout of the view
        Config the table
        Add all the components to the view
        """
        # Table
        headers = ["מחיקה", "שם משתנה", "סוג גלאי", "שם גלאי", "מופע תנועה", "יח' הארכה"]
        self.tbl = self.create_table(row_count=0, column_count=6, parent=self, horizontal_header=headers, vertical_header=False)
        self.tbl.setColumnWidth(0, 80)                            # set column to width of 80px
        self.tbl.verticalHeader().setDefaultSectionSize(60)                     # default row size
        self.tbl.setObjectName("RootTable")

        # Table - Header
        header = self.tbl.horizontalHeader()                                    # get horizontal header
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)            # set fixed width to column 0
        for col in range(1, self.tbl.columnCount()):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.Stretch)    # set each column to stretch

        # Add button
        callback = lambda: self.add_detector_method()
        add_detector_btn = self.create_button('הוסף גלאי', callback_clicked=callback, object_name="add_button")

        # Layout
        btn_layout = self.create_h_layout([add_detector_btn])               # Button Layout

        return self.create_v_layout([self.tbl, btn_layout])     # Root Layout

    def _create_col_0(self, var_name: str, idx: int) -> None:
        """
        Create the first column of the table (remove detector button)

        :param var_name: The variable name of the detector
        :param idx: Number of the row
        """
        callback = lambda _: self.remove_detector_method(var_name)
        remove_btn = self.create_button(text="X", callback_clicked=callback, object_name="remove_button")
        self.tbl.setCellWidget(idx, 0, remove_btn)

    def _create_col_1(self, var_name: str, idx: int) -> None:
        """
        Create the second column of the table (variable name textbox)

        :param var_name: The variable name of the detector
        :param idx: Number of the row
        """
        textbox = self.create_textbox(text=var_name) # , callback_text_edited=callback
        callback    = lambda el=textbox: self.update_variable_name_method(var_name, el.text())
        textbox.editingFinished.connect(callback)


        # callback = lambda value: self.update_variable_name_method(var_name, value)
        self.tbl.setCellWidget(idx, 1, textbox)

    def _create_col_2(self, var_name: str, idx: int, class_name: DetectorType) -> None:
        """
        Create the third column of the table (detector type combo)

        :param var_name: The variable name of the detector
        :param idx: Number of the row
        :param class_name: The type of the detector
        """
        callback = lambda value: self.update_detector_type_method(value, var_name)
        combo = self.create_combo(data=DetectorType.get_values(), disable_wheel_event=True, set_value=class_name.value, add_dash=True, callback_text_changed=callback)
        self.tbl.setCellWidget(idx, 2, combo)

    def _create_col_3(self, var_name: str, idx: int, detector_name: str) -> None:
        """
        Create the fourth column of the table (detector name textbox)

        :param var_name: The variable name of the detector
        :param idx: Number of the row
        :param detector_name: The new name of the detector
        """
        callback = lambda value: self.update_detector_name_method(var_name, value)
        line_edit = self.create_textbox(text=detector_name, callback_text_changed=callback)
        self.tbl.setCellWidget(idx, 3, line_edit)

    def _create_col_4(self, var_name: str, idx: int, move_name: str) -> None:
        """
        Create the fifth column of the table (move name combo)

        :param var_name: The variable name of the detector
        :param idx: Number of the row
        :param move_name: New move name
        """
        callback = lambda text: self.update_move_name_method(text, var_name)
        combo = self.create_combo(self.all_moves_names, set_value=move_name, callback_text_changed=callback, add_dash=True, disable_wheel_event=True)
        self.tbl.setCellWidget(idx, 4, combo)

    def _create_col_5(self, var_name: str, idx: int, ext_unit: int) -> None:
        """
        Create the sixth column of the table (extension unit textbox)

        :param var_name: The variable name of the detector
        :param idx: Number of the row
        :param ext_unit: The new value of unit extension
        """
        callback = lambda value: self.update_ext_unit_method(var_name, value)
        line_edit = self.create_textbox(text=str(ext_unit), callback_text_changed=callback)
        self.tbl.setCellWidget(idx, 5, line_edit)

    # ============================== Logic ============================== #
