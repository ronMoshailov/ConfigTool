from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QHeaderView

from Utilities.exceptions import InvalidValue
from Utilities.style import move_panel_style

from Utilities.enums import MoveType
from View.base_view import BaseView


class MoveView(BaseView):
    def __init__(self):
        super().__init__()

        # Controller Methods
        self.add_move_method            = None
        self.remove_move_method         = None
        self.rename_move_method         = None
        self.update_type_method         = None
        self.update_min_green_method    = None
        self.update_main_method         = None

        # Data
        self.tbl        = None
        self.move_list  = None

        # Table
        self.create_table()

        # Add Move Button
        add_detector_btn = self.create_button("הוסף מופע", self.on_add_move_clicked, object_name="add_button")

        # Root Layout
        root_layout = QVBoxLayout()
        root_layout.addWidget(self.tbl)
        root_layout.addWidget(add_detector_btn)

        # Self
        self.setLayout(root_layout)
        self.setObjectName("RootWidget")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setStyleSheet(move_panel_style)
        self.hide()

    def show_view(self, move_list):
        self.move_list = move_list  # set data
        self.tbl.setRowCount(0)     # clear table

        # Fill Table
        for idx, move in enumerate(move_list):
            # Add New Row
            self.tbl.insertRow(self.tbl.rowCount())

            # Remove Button (col 0)
            callback = lambda m=move.name: self.remove_move_method(m)
            remove_btn = self.create_button("X",callback_clicked=callback, object_name="remove_button")
            self.tbl.setCellWidget(idx, 0, remove_btn)

            # move name (col 1)
            line_edit = self.create_textbox(text=move.name)
            self.handle_rename(line_edit, move.name)
            self.tbl.setCellWidget(idx, 1, line_edit)

            # type (col 2)
            all_types = [t.value for t in MoveType]
            callback = lambda text, m=move.name: self.update_type_method(m, text)
            combo = self.create_combo(all_types, callback_text_changed=callback, disable_wheel_event=True)
            self.tbl.setCellWidget(idx, 2, combo)

            # is main (col 3)
            callback = lambda state, m=move.name: self.update_main_method(m, state)
            checkbox = self.create_check_box(is_checked=move.is_main, callback_clicked=callback)
            # self.handle_main_change(checkbox, move.name)
            container = QWidget()
            layout = QHBoxLayout(container)
            layout.addWidget(checkbox)
            layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.setContentsMargins(0, 0, 0, 0)
            self.tbl.setCellWidget(idx, 3, container)

            # min green (col 4)
            callback = lambda value, m=move.name: self.update_min_green_method(m, value)
            line_edit = self.create_textbox(text=str(move.min_green), callback_text_edited=callback)
            self.tbl.setCellWidget(idx, 4, line_edit)

        self.show()

    # ============================== Create ============================== #
    def create_table(self):
        self.tbl = QTableWidget(0, 5, self)
        self.tbl.setHorizontalHeaderLabels(["מחיקה", "שם מופע", "סוג", "מופע ראשי", "מינימום ירוק"])
        self.tbl.setColumnWidth(0, 90)
        self.tbl.verticalHeader().setVisible(False)
        self.tbl.verticalHeader().setDefaultSectionSize(60)
        self.tbl.setObjectName("RootTable")

        # Headers
        header = self.tbl.horizontalHeader()                                    # get horizontal header
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)            # set fixed width to column 0
        for col in range(1, self.tbl.columnCount()):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.Stretch)    # set each column to stretch

    # ============================== Handler ============================== #
    def handle_rename(self, line_edit, move_name):
        def handler():
            error = self.rename_move_method(move_name, line_edit.text())
            if error:
                self.show_error(error)

        line_edit.editingFinished.connect(handler)

    def on_add_move_clicked(self):
        self.add_move_method()

