from PyQt6.QtWidgets import QTableWidget

from Modules.Constants.constants import ConstantColor
from Modules.Constants.enums import TrafficColor
from Modules.Constants.style import sk_panel_style

from View.base_view import BaseView


class SkView(BaseView):

    def __init__(self):
        super().__init__()
        # Fields
        self.tables_list    = []

        # Controller Methods
        self.add_sk_card_method     = None
        self.remove_sk_method       = None
        self.update_name_method     = None
        self.update_color_method    = None
        self.update_comment_method  = None
        # self.set_channel_method     = None

        # root
        root_layout = self._create_root_layout()

        # self
        self.setLayout(root_layout)
        self.setStyleSheet(sk_panel_style)
        self.setObjectName("RootWidget")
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
            self._fill_table(tbl, card_data["channels"])   # set values

            self.cards_layout.addWidget(card_widget)

        self.cards_layout.addStretch(1) # move all tables left
        self.show()

    # ============================== Layout ============================== #
    def _create_root_layout(self):
        # cards layout
        self.cards_layout   = self.create_h_layout(remove_margin=True, spacing=16)
        scroll_area         = self.init_scroll(self.cards_layout) # QScrollArea

        side_panel = self._create_side_panel()
        main_content_layout = self.create_h_layout([scroll_area, side_panel])

        # btn layout
        self.btn_add        = self.create_button(text="הוסף כרטיס", callback_clicked=lambda: self.add_sk_card_method(), object_name="add_button")
        button_layout       = self.create_h_layout([self.btn_add])

        # root layout
        root_layout         = self.create_v_layout([main_content_layout, button_layout])

        return root_layout

    def _create_side_panel(self):
        panel = self.create_widget()

        # יצירת ה-Checkbox עם הטקסט לידו
        self.cb_auto = self.create_checkbox("אוטומט")

        # סידור אנכי (עמודה) עבור הפאנל הימני
        panel_layout = self.create_v_layout([self.cb_auto])

        # הצמדה של האלמנטים לחלק העליון של העמודה כדי שלא יתפזרו על כל הגובה
        panel_layout.addStretch()

        panel.setLayout(panel_layout)
        return panel

    def _build_card(self, card_number:str):
        """
        This method create the card (title, table with values and signals).
        :return: QWidget
        """
        # callbacks
        tbl_callback        = lambda row_num, col_num: self.update_color_method(int(card_number), row_num, col_num)
        remove_btn_callback = lambda _: self.remove_sk_method(card_number)

        # components
        container       = self.create_widget(object_name="wrap")
        title           = self.create_label(f"SK_{card_number}", object_name="title", center=True)
        tbl             = self.create_table(focus=False, row_count=24, even_row_color=True, column_count=3, parent=container, choosing=False, stretch_vertical_header=True, callback_cell_clicked=tbl_callback, horizontal_header=["channel", "move", "color"])
        btn_remove      = self.create_button(text="מחק SK", callback_clicked=remove_btn_callback , object_name="remove_button")

        # Set Layout
        self.tables_list.append(tbl)
        self.create_v_layout([title, tbl, 10, btn_remove], parent=container)

        return container, tbl

    def _init_table(self, tbl: QTableWidget, all_moves, card_number):
        """
        This method create the table with all the rows and columns (without values).
        """
        self._set_table_size(tbl)

        was_tbl = tbl.blockSignals(True)  # block signals
        for r in range(24):
            self._create_col_0(tbl, r)                          # channel number
            self._create_col_1(tbl, r, card_number, all_moves)  # Col 1 (combo)
            self._create_col_2(tbl, r)                          # Col 2 (color)
            # self._create_col_3(tbl, r, card_number)             # Col 3 (check box)
        tbl.blockSignals(was_tbl)  # release signals

    def _create_col_0(self, tbl: QTableWidget, row_num: int):
        col_0 = self.create_table_item(text=str(row_num + 1), center=True, editable=False, background=ConstantColor.gray_brush)
        tbl.setItem(row_num, 0, col_0)

    def _create_col_1(self, tbl: QTableWidget, row_num: int, card_number, moves: list[str]):
        callback = lambda text: self.update_name_method(card_number, row_num, text, self.cb_auto.isChecked())
        combo = self.create_combo(moves, callback_text_changed=callback, disable_wheel_event=True, add_dash=True)
        tbl.setCellWidget(row_num, 1, combo)

    def _create_col_2(self, tbl: QTableWidget, row_num: int):
        # col_2 = self.create_button("N")
        # tbl.setCellWidget(row_num, 2, col_2)
        col_2 = self.create_table_item(text="N", center=True, editable=False)
        tbl.setItem(row_num, 2, col_2)

    def _create_col_3(self, tbl: QTableWidget, row_num: int, card_number):
        callback = lambda state: self.update_comment_method(card_number, row_num)
        col_3 = self.create_checkbox(is_checked=False, object_name="checkbox_comment", callback_state_changed=callback)
        tbl.setCellWidget(row_num, 3, col_3)

    def _fill_table(self, tbl: QTableWidget, channels: list[dict]):
        """
        This method fill the tables with values from DB.
        """
        for ch in channels:
            row_num = ch["channel"] - 1

            # self._fill_col_3(tbl, row_num, ch["is_comment"])                # col 3 (check box)
            self._fill_col_2(tbl, row_num, ch["is_comment"], ch["color"])   # col 2 (color)
            self._fill_col_1(tbl, row_num, ch["is_comment"], ch["name"])    # col 1 (combo)
            # self._fill_col_0(tbl, row_num, ch["is_comment"])                # col 0 (display)

    def _fill_col_0(self, tbl: QTableWidget, row_num: int, state: bool):
        if state:
            tbl.item(row_num, 0).setBackground(ConstantColor.light_green_brush)

    def _fill_col_1(self, tbl: QTableWidget, row_num: int, state: bool, name: str):
        combo = tbl.cellWidget(row_num, 1)
        # combo.addItems(all_moves)
        combo.blockSignals(True)
        if name == '':
            combo.setCurrentIndex(0)
        else:
            combo.setCurrentIndex(combo.findText(name))
            # if state:
            #     combo.setStyleSheet(f"background-color: {ConstantColor.light_green_color.name()};")
        combo.blockSignals(False)

    def _fill_col_2(self, tbl: QTableWidget, row_num: int, state: bool, color_name: str):
        # it2 = tbl.cellWidget(row, 2)
        it2 = tbl.item(row_num, 2)
        it2.setText(self._color_name_to_icon(color_name))
        # if state:
        #     it2.setBackground(ConstantColor.light_green_brush)

    def _fill_col_3(self, tbl: QTableWidget, row_num: int, state: bool):
        it3 = tbl.cellWidget(row_num, 3)
        was = it3.blockSignals(True)
        it3.setChecked(state)
        # if ch["is_comment"]:
        #     it3.setStyleSheet(f"background-color: {ConstantColor.light_green_color.name()};")
        it3.blockSignals(was)

    def _set_table_size(self, tbl):
        tbl.verticalHeader().setVisible(False)
        col_0_width = 60
        col_1_width = 80
        col_2_width = 50
        col_3_width = 90

        tbl.setFixedWidth(col_0_width + col_1_width + col_2_width + 2)

        tbl.setColumnWidth(0, col_0_width)
        tbl.setColumnWidth(1, col_1_width)
        tbl.setColumnWidth(2, col_2_width)
        # tbl.setColumnWidth(3, col_3_width)

    def _color_name_to_icon(self, color_name):
        return "🔴" if color_name == TrafficColor.RED else "🟢" if color_name == TrafficColor.GREEN else "🟡" if color_name == TrafficColor.YELLOW else TrafficColor.RED.NONE.value if color_name == TrafficColor.RED.NONE else TrafficColor.RED.ERROR.value

    # ============================== Logic ============================== #
    def _reset_view(self):
        """
        This method resets all the components the view.
        :return: None
        """
        self.clear_widget_from_layout([self.cards_layout])
        self.tables_list.clear()

