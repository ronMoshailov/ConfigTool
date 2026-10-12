from PyQt6.QtWidgets import QHeaderView

from Utilities.enums import MoveType
from Utilities.style import move_panel_style
from View.base_view import BaseView


class MoveView(BaseView):
    def __init__(self):
        super().__init__()
        # Fields
        self.tbl    = None

        # Controller Methods
        self.add_move_method            = None
        self.remove_move_method         = None
        self.rename_move_method         = None
        self.update_type_method         = None
        self.update_min_green_method    = None
        self.update_main_method         = None

        # Root
        root_layout = self._create_root_layout()

        # Self
        self.setLayout(root_layout)
        self.setObjectName("RootWidget")
        self.setStyleSheet(move_panel_style)
        self.hide()

    def show_view(self, moves_data):
        self.remove_all_rows_from_table(self.tbl)

        # Fill Table
        for idx, move in enumerate(moves_data):
            self.add_row_to_table(self.tbl)

            # button (remove)
            callback_remove_btn     = lambda _, m=move["name"]: self.remove_move_method(m)
            remove_btn              = self.create_button (text="X", callback_clicked=callback_remove_btn, object_name="remove_button")

            # Editline (move name)
            move_name_textbox   = self.create_textbox(text=move["name"])
            callback            = lambda el=move_name_textbox, m=move["name"]: self.rename_move_method(m, el.text())
            move_name_textbox.editingFinished.connect(callback)

            # combo (move type)
            callback                = lambda text, m=move["name"]: self.update_type_method(m, text)
            move_type_combo         = self.create_combo  (data=MoveType.get_values(), callback_text_changed=callback, disable_wheel_event=True, set_value=move["type"].value)

            # checkbox (move main)
            callback            = lambda state , m=move["name"]: self.update_main_method(m, state)
            checkbox            = self.create_checkbox(is_checked=move["main"], callback_clicked=callback)
            container_checkbox  = self.create_widget()
            self.create_h_layout([checkbox], center=True, parent=container_checkbox, remove_margin=True)

            # Editline (min green)
            callback            = lambda value , m=move["name"]: self.update_min_green_method(m, value)
            min_green_textbox   = self.create_textbox(text=str(move["min_green"]), callback_text_edited=callback)

            #
            self.tbl.setCellWidget(idx, 0, remove_btn)
            self.tbl.setCellWidget(idx, 1, move_name_textbox)
            self.tbl.setCellWidget(idx, 2, move_type_combo)
            self.tbl.setCellWidget(idx, 3, container_checkbox)
            self.tbl.setCellWidget(idx, 4, min_green_textbox)

        self.show()

    # ============================== Handler ============================== #
    def _create_root_layout(self):
        # create table
        headers = ["מחיקה", "שם מופע", "סוג", "מופע ראשי", "מינימום ירוק"]
        self.tbl = self.create_table(row_count=0, column_count=5, parent=self, horizontal_header=headers, vertical_header=False)
        self.tbl.setColumnWidth(0, 90)
        self.tbl.verticalHeader().setDefaultSectionSize(60)
        self.tbl.setObjectName("RootTable")

        # Set headers
        header = self.tbl.horizontalHeader()                                    # get horizontal header
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)            # set fixed width to column 0
        for col in range(1, self.tbl.columnCount()):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.Stretch)    # set each column to stretch

        # Add move button
        callback        = lambda _: self.add_move_method()
        add_move_btn    = self.create_button(text="הוסף מופע", callback_clicked=callback, object_name="add_button")

        # Create layout
        root_layout     = self.create_v_layout([self.tbl, add_move_btn])
        return root_layout
