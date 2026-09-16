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
        self.set_channel_method     = None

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
            card_widget, tbl = self._build_card(card_data, all_moves)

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
        tbl.setFixedWidth(351)
        tbl.verticalHeader().setVisible(False)
        tbl.setColumnWidth(0, 40)
        # tbl.setColumnWidth(0, 40)
        tbl.setColumnWidth(1, 10)
        tbl.setColumnWidth(2, 50)

    def _create_col_0(self, tbl: QTableWidget, row_num: int):
        col_0 = self.create_table_item(text=str(row_num + 1), center=True, editable=False, background=ConstantColor.gray_brush)
        tbl.setItem(row_num, 0, col_0)

    def _create_col_1(self, tbl: QTableWidget, row_num: int, moves: list[str]):
        combo = self.create_combo(moves, None, disable_wheel_event=True)
        tbl.setCellWidget(row_num, 1, combo)

    def _create_col_2(self, tbl: QTableWidget, row_num: int):
        col_2 = self.create_button("N")
        tbl.setCellWidget(row_num, 2, col_2)

    def _create_col_3(self, tbl: QTableWidget, row_num: int):
        callback = None  # lambda state, row=r: self._update_comment(tbl, row, state)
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










    # ============================== Layout ============================== #
    def _build_card(self, card:dict, all_moves:list):
        """
        This method create the card (title, table with values and signals).
        :return: QWidget
        """
        card_number     = card["card_number"]

        # callbacks
        tbl_callback        = None # lambda row_num, col_num: self._change_color(tbl, row_num, col_num)
        remove_btn_callback = lambda _, card_num=card_number: self.remove_sk_method(card_num)

        # components
        container       = self.create_widget(object_name="wrap")
        title           = self.create_label(f"SK_{card_number}", object_name="title", center=True)
        tbl             = self.create_table(focus=False, row_count=24, even_row_color=True, column_count=4, parent=container, choosing=False, stretch_vertical_header=True, callback_cell_clicked=tbl_callback)
        btn_remove      = self.create_button(text="מחק SK", callback_clicked=remove_btn_callback , object_name="remove_button")

        # Set Layout
        self.tables_list.append(tbl)
        self.create_v_layout([title, tbl, 10, btn_remove], parent=container)

        # Build Table
        was_tbl = tbl.blockSignals(True)                # block signals
        self._init_table(tbl, all_moves)                # create the table with no values
        # self._fill_table(tbl, card_number, sk_list)     # set values
        tbl.blockSignals(was_tbl)                       # release signals

        # col 1 (name) changes (add signal)
        # for row_number in range(24):
        #     combo = tbl.cellWidget(row_number, 1)
        #     callback = lambda _text, row_num = row_number: self.change_name(tbl, row_num, 1)
        #     combo.currentTextChanged.connect(callback)

        # col 2 (color) click (add signal)

        return container, tbl

    def _init_table(self, tbl: QTableWidget, all_moves):
        """
        This method create the table with all the rows and columns (without values).
        """
        # Data
        all_moves_names = ["-"] + all_moves
        tbl.setHorizontalHeaderLabels(["#", "a", "b", "c", "d"])

        self._set_table_size(tbl)

        for r in range(24):
            self._create_col_0(tbl, r)
            self._create_col_1(tbl, r, all_moves_names) # Col 1 (combo)
            self._create_col_2(tbl, r) # Col 2 (color)
            self._create_col_3(tbl, r) # Col 3 (check box)



    # def _fill_table(self, tbl: QTableWidget, card_number: int, sk_list):
    #     """
    #     This method fill the tables with values from DB.
    #     """
    #     all_channels_list   = sk_list[card_number - 1].all_channels
    #
    #     for ch in all_channels_list:
    #         # get data
    #         row = ch.channel - 1
    #         is_commented = bool(ch.is_comment)
    #
    #         # col 3 (check box)
    #         it3 = tbl.cellWidget(row, 3)
    #         was = it3.blockSignals(True)
    #         it3.setChecked(True) if is_commented else it3.setChecked(False)
    #         it3.blockSignals(was)
    #
    #         # col 2 (color)
    #         it2 = tbl.item(row, 2)
    #         it2.setText(self._color_name_to_icon(ch.color))
    #         if is_commented:
    #             it2.setBackground(ConstantColor.light_green_brush)
    #
    #         # col 1 (combo)
    #         combo = tbl.cellWidget(row, 1)
    #         if ch.name == '':
    #             combo.setCurrentIndex(0)
    #         else:
    #             combo.addItems([ch.name])
    #             combo.setCurrentIndex(combo.findText(ch.name))
    #             # if is_commented:
    #             #     combo.setStyleSheet("background-color: rgb(200,255,200);")
    #
    #         # col 0 (display)
    #         if is_commented:
    #             tbl.item(row, 0).setBackground(ConstantColor.light_green_brush)


    # ============================== Logic ============================== #

    # def _change_color(self, table: QTableWidget, row: int, col: int):
    #         """
    #         This method manages the change of the color of the channel
    #         """
    #         if col != 2:
    #             return
    #
    #         combo = table.cellWidget(row, 1)
    #         move_name = combo.currentText()
    #         item = table.item(row, 2)
    #
    #         with QSignalBlocker(combo), QSignalBlocker(table):
    #             if move_name == "-":
    #                 return
    #
    #         cur = item.text()
    #
    #         if move_name.startswith("k"):
    #             nxt_color = {"🔴": "🟡", "🟡": "🟢", "🟢": "🔴", "": "🔴"}.get(cur, "🔴")
    #
    #         elif move_name.startswith("p"):
    #             nxt_color = {"🔴": "🟢", "🟢": "🔴", "": "🔴"}.get(cur, "🔴")
    #
    #         elif move_name.startswith("B"):
    #             nxt_color = "🟡"
    #
    #         item.setText(nxt_color)





























    # def _color_name_to_icon(self, cholor_name):
    #     return "🔴" if cholor_name == "hwRed200" else "🟢" if cholor_name == "hwGreen200" else "🟡" if cholor_name == "hwAmber200" else ""
    #
    # def change_name(self, table: QTableWidget, row: int, col: int):
    #     """
    #     This method manages the change of the name of the channel
    #     """
    #     combo       = table.cellWidget(row, col)
    #     move_name   = combo.currentText()
    #
    #     with QSignalBlocker(combo), QSignalBlocker(table):
    #         move_name = "" if move_name == "-" else move_name
    #
    #         # clear the row
    #         if move_name == "":
    #             (table.item(row, 0) or QTableWidgetItem()).setBackground(ConstantColor.gray_brush)
    #             table.cellWidget(row, 1).setStyleSheet(f"QComboBox {{ background-color: rgb({ConstantColor.white_brush.color().red()},{ConstantColor.white_brush.color().green()},{ConstantColor.white_brush.color().blue()}); }}")
    #             (table.item(row, 2) or QTableWidgetItem()).setBackground(ConstantColor.white_brush)
    #             table.item(row, 2).setText("")
    #             table.cellWidget(row, 3).setStyleSheet("margin-left:auto; margin-right:auto;")
    #             table.cellWidget(row, 3).setCheckState(Qt.CheckState.Unchecked)
    #         else:
    #             self._change_color(table, row, 2)
    #
    #
    # def _update_comment(self, table, row_number, state):
    #     """
    #     This method manage the logic of the comment checkbox.
    #     Color the row and check if the row can be in comment.
    #     """
    #     # disable the option to check if there is no move
    #     if table.cellWidget(row_number, 1).currentText() == "-":
    #         table.cellWidget(row_number, 3).setCheckState(Qt.CheckState.Unchecked)
    #         return False
    #
    #     # color the rows
    #     if Qt.CheckState(state) == Qt.CheckState.Checked:
    #         # col 0
    #         (table.item(row_number, 0) or QTableWidgetItem()).setBackground(ConstantColor.light_green_brush)
    #         # col 1
    #         # table.cellWidget(row_number, 1).setStyleSheet(f"QComboBox {{ background-color: rgb({light_green_brush.color().red()},{light_green_brush.color().green()},{light_green_brush.color().blue()}); }}")
    #         # col 2
    #         (table.item(row_number, 2) or QTableWidgetItem()).setBackground(ConstantColor.light_green_brush)
    #     else:
    #         # col 0
    #         (table.item(row_number, 0) or QTableWidgetItem()).setBackground(ConstantColor.gray_brush)
    #         # col 1
    #         # table.cellWidget(row_number, 1).setStyleSheet(f"QComboBox {{ background-color: rgb({white_brush.color().red()},{white_brush.color().green()},{white_brush.color().blue()}); }}")
    #         # col 2
    #         (table.item(row_number, 2) or QTableWidgetItem()).setBackground(ConstantColor.white_brush)
    #     return True
    #

    # ============================== Validation ============================== #
    # def _is_names_valid(self, tables_list):
    #     """
    #     This method check if names has exactly the count instances he needs.
    #     """
    #     dict_count = {}
    #
    #     for table in tables_list:
    #         for row_number in range(24):
    #             move_name = table.cellWidget(row_number, 1).currentText()
    #             if move_name != "-":
    #                 if move_name in dict_count:
    #                     dict_count[move_name] += 1
    #                 else:
    #                     dict_count[move_name] = 1
    #
    #     for key, val in dict_count.items():
    #         if key.startswith("k"):
    #             if val != 3:
    #                 self.show_error(f"המופע {key} מופיע {val} פעמים")
    #                 return False
    #         elif key.startswith("p"):
    #             if val != 2:
    #                 self.show_error(f"המופע {key} מופיע {val} פעמים")
    #                 return False
    #         elif key.startswith("B"):
    #             if val != 1:
    #                 self.show_error(f"המופע {key} מופיע {val} פעמים")
    #                 return False
    #     return True

    # def _is_color_valid(self, tables_list):
    #     """
    #     This method check if color has exactly the count instances he needs (Traffics - 3, Pedestrians-2, Blinkers - 1).
    #     """
    #     dict_count = {}
    #
    #     for table in tables_list:
    #         for row_number in range(24):
    #             move_name = table.cellWidget(row_number, 1).currentText()
    #             move_color = table.item(row_number, 2).text()
    #             if move_name != "-":
    #                 if move_name in dict_count:
    #                     if move_color in dict_count[move_name]:
    #                         self.show_error(f"המופע {move_name} בעל מספר שגוי של הצבע ה-{move_color}")
    #                         return False
    #                     dict_count[move_name].append(move_color)
    #                 else:
    #                     dict_count[move_name] = []
    #                     dict_count[move_name].append(move_color)
    #     return True
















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

