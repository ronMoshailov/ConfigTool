from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QHeaderView

from Modules.Constants.enums import MoveType
from Modules.Constants.style import move_panel_style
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
        self.fix_min_green_method       = None
        self.get_code_method            = None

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

            remove_btn          = self._create_col_0(move["name"])                      # button (remove)
            move_name_textbox   = self._create_col_1(move["name"])                      # Editline (move name)
            move_type_combo     = self._create_col_2(move["name"], move["type"].value)  # combo (move type)
            container_checkbox  = self._create_col_3(move["name"], move["main"])        # checkbox (move main)
            min_green_textbox   = self._create_col_4(move["name"], move["min_green"])   # Editline (min green)

            self.tbl.setCellWidget(idx, 0, remove_btn)
            self.tbl.setCellWidget(idx, 1, move_name_textbox)
            self.tbl.setCellWidget(idx, 2, move_type_combo)
            self.tbl.setCellWidget(idx, 3, container_checkbox)
            self.tbl.setCellWidget(idx, 4, min_green_textbox)

        self.show()

    # ============================== Layout ============================== #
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

        # Side panel
        side_panel = self._create_side_panel()
        main_layout = self.create_h_layout([self.tbl, side_panel])

        # Add move button
        callback        = lambda _=None: self.add_move_method()
        add_move_btn    = self.create_button(text="הוסף מופע", callback_clicked=callback, object_name="add_button")

        # Create layout
        root_layout     = self.create_v_layout([main_layout, add_move_btn])

        return root_layout

    def _create_side_panel(self):
        """
        Side panel: title + 3 buttons, pinned to the top.
        The buttons are placeholders - not connected to anything yet.
        """
        panel = self.create_widget(object_name="side_panel")
        panel.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        title               = self.create_label("אפשרויות", object_name="side_title", center=True)
        callback = lambda _: self.fix_min_green_method()
        self.btn_option_1   = self.create_button(text="עדכן מינימום", object_name="side_button", callback_clicked=callback)
        callback = lambda _: self.get_code_method()
        self.btn_option_2   = self.create_button(text="הצג קוד", object_name="side_button", callback_clicked=callback)
        self.btn_option_3   = self.create_button(text="כפתור 3", object_name="side_button")

        panel_layout = self.create_v_layout([title, self.btn_option_1, self.btn_option_2, self.btn_option_3])
        panel_layout.addStretch(1)

        panel.setLayout(panel_layout)
        return panel

    def _create_col_0(self, move_name):
        callback    = lambda _: self.remove_move_method(move_name)
        btn         = self.create_button(text="✕", callback_clicked=callback, object_name="remove_button")

        return btn

    def _create_col_1(self, move_name):
        textbox     = self.create_textbox(text=move_name)
        callback    = lambda el=textbox: self.rename_move_method(move_name, el.text())

        textbox.editingFinished.connect(callback)

        return textbox

    def _create_col_2(self, move_name, move_type):
        callback    = lambda text: self.update_type_method(move_name, text)
        combo       = self.create_combo(data=MoveType.get_values(), callback_text_changed=callback, disable_wheel_event=True, set_value=move_type)

        return combo

    def _create_col_3(self, move_name, main_state):
        callback    = lambda state: self.update_main_method(move_name, state)
        checkbox    = self.create_checkbox(is_checked=main_state, callback_clicked=callback)
        container   = self.create_widget()

        self.create_h_layout([checkbox], center=True, parent=container, remove_margin=True)

        return container

    def _create_col_4(self, move_name, min_green_time):
        callback            = lambda value: self.update_min_green_method(move_name, value)
        min_green_textbox   = self.create_textbox(text=str(min_green_time), callback_text_edited=callback)

        return min_green_textbox