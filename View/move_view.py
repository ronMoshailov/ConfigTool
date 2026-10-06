from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QTableWidget, QHeaderView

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

        self.set_table()
        add_move_btn    = self.create_button(text="הוסף מופע", callback_clicked=self.handle_add_move, object_name="add_button")
        root_layout     = self.create_v_layout([self.tbl, add_move_btn])

        # Self
        self.setLayout(root_layout)
        # self.setObjectName("RootWidget")
        # self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setStyleSheet(move_panel_style)
        self.hide()

    def show_view(self, move_list):
        self.move_list = move_list  # set data
        self.tbl.setRowCount(0)     # clear table

        # Fill Table
        for idx, move in enumerate(move_list):
            # Add New Row
            self.tbl.insertRow(self.tbl.rowCount())

            all_types = [t.value for t in MoveType]

            # callbacks
            callback_remove_btn     = lambda _     , m=move["name"]: self.handle_remove_btn(m)
            callback_rename_move    = lambda value , m=move["name"]: self.handle_rename(value, m)
            callback_update_type    = lambda text  , m=move["name"]: self.update_type_method(m, text)
            callback_update_main    = lambda state , m=move["name"]: self.update_main_method(m, state)
            callback_min_green      = lambda value , m=move["name"]: self.update_min_green_method(m, value)

            # items
            remove_btn          = self.create_button (text="X", callback_clicked=callback_remove_btn, object_name="remove_button")
            move_name_textbox   = self.create_textbox(text=move["name"], callback_text_edited=callback_rename_move)
            move_type_combo     = self.create_combo  (data=all_types, callback_text_changed=callback_update_type, disable_wheel_event=True)
            checkbox            = self.create_checkbox(is_checked=move["main"], callback_clicked=callback_update_main)
            container_checkbox  = self.create_widget()
            self.create_h_layout([checkbox], center=True, parent=container_checkbox, remove_margin=True)
            min_green_textbox   = self.create_textbox(text=str(move["min_green"]), callback_text_edited=callback_min_green)

            self.tbl.setCellWidget(idx, 0, remove_btn)
            self.tbl.setCellWidget(idx, 1, move_name_textbox)
            self.tbl.setCellWidget(idx, 2, move_type_combo)
            self.tbl.setCellWidget(idx, 3, container_checkbox)
            self.tbl.setCellWidget(idx, 4, min_green_textbox)

        self.show()

    # ============================== Create ============================== #
    def set_table(self):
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
    def handle_add_move(self, state):
        self.add_move_method()
        # self.add_documentation_method("new move added")

    def handle_remove_btn(self, move_name):
        self.remove_move_method(move_name)
        # self.add_documentation_method(f"{move_name} removed.")

    def handle_rename(self, value, move_name):
        error = self.rename_move_method(move_name, value)
        if error:
            self.show_error(error)


