from PyQt6.QtCore import Qt, QSignalBlocker
from PyQt6.QtWidgets import QTableWidget, QTableWidgetItem

from Utilities.constants import ConstantColor
from Utilities.style import sk_panel_style

from View.base_view import BaseView


class SkView(BaseView):

    def __init__(self):
        super().__init__()
        # Controller Methods
        self.add_sk_card_method     = None
        self.remove_sk_method       = None
        self.change_color_method    = None
        self.update_comment_method    = None
        self.set_channel_method     = None
        self.update_name_method     = None

        # View
        root_layout = self._create_root_layout()
        self.setLayout(root_layout)
        self.setStyleSheet(sk_panel_style)
        # self.setObjectName("RootWidget")
        # self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.hide()

    def show_view(self, data, all_moves):
        """
        This method clears the main layout and build back with data from DB.
        """
        self._reset_view()

        for card_data in data:
            card_number = card_data["card_number"]

            card_widget, tbl = self._build_card(card_number)

            self._init_table(tbl, all_moves, card_number)  # create the table with no values
            self._fill_table(tbl, card_data["channels"], all_moves)     # set values

            self.cards_layout.addWidget(card_widget)

        self.cards_layout.addStretch(1) # move all tables left
        self.show()

    # ============================== Logic ============================== #
    def _reset_view(self):
        """
        This method resets all the components the view.
        :return: None
        """
        self.clear_widget_from_layout([self.cards_layout])
        self.tables_list.clear()

    # ============================== Layout ============================== #
    def _set_table_size(self, tbl):

        tbl.verticalHeader().setVisible(False)
        tbl.setFixedWidth(282)

        tbl.setColumnWidth(0, 60)
        tbl.setColumnWidth(1, 80)
        tbl.setColumnWidth(2, 50)
        tbl.setColumnWidth(3, 90)

    def _create_col_0(self, tbl: QTableWidget, row_num: int):
        col_0 = self.create_table_item(text=str(row_num + 1), center=True, editable=False, background=ConstantColor.gray_brush)
        tbl.setItem(row_num, 0, col_0)

    def _create_col_1(self, tbl: QTableWidget, row_num: int, moves: list[str], card_number):
        callback = lambda text, card_num=card_number, row=row_num: self.update_name_method(card_num, row, text)
        combo = self.create_combo(moves, callback_text_changed=callback, disable_wheel_event=True)
        tbl.setCellWidget(row_num, 1, combo)

    def _create_col_2(self, tbl: QTableWidget, row_num: int):
        # col_2 = self.create_button("N")
        # tbl.setCellWidget(row_num, 2, col_2)
        col_2 = self.create_table_item(text="N", center=True)
        tbl.setItem(row_num, 2, col_2)

    def _create_col_3(self, tbl: QTableWidget, row_num: int, card_number):
        callback = lambda state, row=row_num, card_num=card_number: self.update_comment_method(card_num, row)
        col_3 = self.create_checkbox(is_checked=False, object_name="checkbox_comment", callback_state_changed=callback)
        tbl.setCellWidget(row_num, 3, col_3)

    def _create_root_layout(self):

        self.tables_list    = []
        self.btn_add        = self.create_button(text="הוסף כרטיס", callback_clicked=lambda: self.add_sk_card_method(), object_name="add_button")
        # self.btn_update     = self.create_button(text="עדכן", callback_clicked=lambda: self.update_data(self.tables_list), object_name="update_button")

        self.cards_layout   = self.create_h_layout(remove_margin=True, spacing=16)
        scroll_area         = self.init_scroll(self.cards_layout) # QScrollArea
        button_layout       = self.create_h_layout([self.btn_add])

        root_layout         = self.create_v_layout([scroll_area, button_layout])

        return root_layout

    def _init_table(self, tbl: QTableWidget, all_moves, card_number):
        """
        This method create the table with all the rows and columns (without values).
        """
        # Data
        all_moves_names = ["-"] + all_moves
        tbl.setHorizontalHeaderLabels(["channel", "move", "color", "comment"])

        self._set_table_size(tbl)

        was_tbl = tbl.blockSignals(True)  # block signals
        for r in range(24):
            self._create_col_0(tbl, r)
            self._create_col_1(tbl, r, all_moves_names, card_number) # Col 1 (combo)
            self._create_col_2(tbl, r) # Col 2 (color)
            self._create_col_3(tbl, r, card_number) # Col 3 (check box)
        tbl.blockSignals(was_tbl)  # release signals

    def _build_card(self, card_number:str):
        """
        This method create the card (title, table with values and signals).
        :return: QWidget
        """
        # callbacks
        tbl_callback        = lambda row_num, col_num: self.change_color_method(int(card_number), row_num, col_num)
        remove_btn_callback = lambda _, card_num=card_number: self.remove_sk_method(card_num)

        # components
        container       = self.create_widget(object_name="wrap")
        title           = self.create_label(f"SK_{card_number}", object_name="title", center=True)
        tbl             = self.create_table(focus=False, row_count=24, even_row_color=True, column_count=4, parent=container, choosing=False, stretch_vertical_header=True, callback_cell_clicked=tbl_callback)
        btn_remove      = self.create_button(text="מחק SK", callback_clicked=remove_btn_callback , object_name="remove_button")

        # Set Layout
        self.tables_list.append(tbl)
        self.create_v_layout([title, tbl, 10, btn_remove], parent=container)

        return container, tbl

    def _fill_table(self, tbl: QTableWidget, channels: list[dict], all_moves):
        """
        This method fill the tables with values from DB.
        """
        for ch in channels:
            # get data
            row = ch["channel"] - 1

            # col 3 (check box)
            it3 = tbl.cellWidget(row, 3)
            was = it3.blockSignals(True)
            it3.setChecked(ch["is_comment"])
            # if ch["is_comment"]:
            #     it3.setStyleSheet(f"background-color: {ConstantColor.light_green_color.name()};")
            it3.blockSignals(was)

            # col 2 (color)
            # it2 = tbl.cellWidget(row, 2)
            it2 = tbl.item(row, 2)
            it2.setText(self._color_name_to_icon(ch["color"]))
            if ch["is_comment"]:
                it2.setBackground(ConstantColor.light_green_brush)

            # col 1 (combo)
            combo = tbl.cellWidget(row, 1)
            # combo.addItems(all_moves)
            combo.blockSignals(True)
            if ch["name"] == '':
                combo.setCurrentIndex(0)
            else:
                combo.setCurrentIndex(combo.findText(ch["name"]))
                if ch["is_comment"]:
                    combo.setStyleSheet(f"background-color: {ConstantColor.light_green_color.name()};")
            combo.blockSignals(False)

            # col 0 (display)
            if ch["is_comment"]:
                tbl.item(row, 0).setBackground(ConstantColor.light_green_brush)

    def _color_name_to_icon(self, color_name):
        return "🔴" if color_name == "hwRed200" else "🟢" if color_name == "hwGreen200" else "🟡" if color_name == "hwAmber200" else ""


























































    # ============================== Layout ============================== #






    # ============================== Logic ============================== #























    # ============================== Validation ============================== #

















    # ============================== remove later ============================== #
    # def update_data(self, tables_list):
    #     """
    #     This method update the model
    #     """
    #     # if self._is_names_valid(tables_list) and self._is_color_valid(tables_list):
    #     for idx, table in enumerate(tables_list):     # for each table
    #         for row_num in range(24):                       # for each row in table
    #
    #             # Get data from table
    #             move_name = table.cellWidget(row_num, 1).currentText()
    #             status = table.cellWidget(row_num, 3).isChecked()
    #             mapping_color = {"🔴": "hwRed200", "🟡": "hwAmber200", "🟢": "hwGreen200"}
    #             emoji = table.item(row_num, 2).text()
    #             if emoji in mapping_color:
    #                 color = mapping_color[emoji]
    #             else:
    #                 color = ""
    #
    #             # if the row is empty
    #             if move_name == "-":
    #                 self.set_channel_method(idx + 1, "", "", row_num+1, False)
    #                 continue
    #
    #             # update the row
    #             self.set_channel_method(idx + 1, move_name, color, row_num+1, status)
    #
    #     self.show_message("העדכון הצליח")

