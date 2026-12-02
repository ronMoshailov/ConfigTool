from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QTableWidget

from Modules.Constants.constants import ConstantColor
from Modules.Constants.enums import TrafficColor
from Modules.Constants.style import sk_panel_style

from View.base_view import BaseView


class SkView(BaseView):

    ROW_COUNT       = 24
    COL_CHANNEL_W   = 60
    COL_MOVE_W      = 90
    COL_COLOR_W     = 56

    COLOR_ICONS = (
        (TrafficColor.RED,    "🔴"),
        (TrafficColor.GREEN,  "🟢"),
        (TrafficColor.YELLOW, "🟡"),
    )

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
        self.auto_sort_method       = None
        self.get_code_method            = None

        # root
        root_layout = self._create_root_layout()

        # self
        self.setLayout(root_layout)
        self.setObjectName("RootWidget")
        self.setStyleSheet(sk_panel_style)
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

        self.cards_layout.addStretch(1)  # keep all cards aligned to the start
        self.show()

    # ============================== Layout ============================== #
    def _create_root_layout(self):
        # cards (scrollable row)
        self.cards_layout   = self.create_h_layout(remove_margin=True, spacing=16)
        scroll_area         = self.init_scroll(self.cards_layout)  # QScrollArea

        # side panel (options)
        side_panel          = self._create_side_panel()
        main_content_layout = self.create_h_layout([scroll_area, side_panel])

        # bottom buttons
        self.btn_add        = self.create_button(text="הוסף כרטיס", callback_clicked=lambda _=None: self.add_sk_card_method(), object_name="add_button")
        button_layout       = self.create_h_layout([self.btn_add])

        # root
        root_layout         = self.create_v_layout([main_content_layout, button_layout])
        return root_layout

    def _create_side_panel(self):
        panel = self.create_widget(object_name="side_panel")
        panel.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        title           = self.create_label("אפשרויות", object_name="side_title", center=True)
        self.cb_auto    = self.create_checkbox("אוטומט", object_name="auto_checkbox")
        self.options_btn = self.create_button("סדר לבד", callback_clicked=lambda _=None: self.auto_sort_method(), object_name="sort_button")
        callback = lambda _: self.get_code_method()
        get_code_btn   = self.create_button(text="הצג קוד", object_name="side_button", callback_clicked=callback)


        # vertical column, pinned to the top
        panel_layout = self.create_v_layout([title, self.cb_auto, self.options_btn, get_code_btn])
        panel_layout.addStretch(1)

        panel.setLayout(panel_layout)
        return panel

    def _build_card(self, card_number: str):
        """
        This method create the card (title, table with values and signals).
        :return: QWidget, QTableWidget
        """
        # callbacks
        tbl_callback        = lambda row_num, col_num: self.update_color_method(int(card_number), row_num, col_num)
        remove_btn_callback = lambda _=None: self.remove_sk_method(card_number)

        # components
        container   = self.create_widget(object_name="wrap")
        container.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        title       = self.create_label(f"SK_{card_number}", object_name="title", center=True)
        tbl         = self.create_table(focus=False, row_count=self.ROW_COUNT, even_row_color=True, column_count=3,
                                        parent=container, choosing=False, stretch_vertical_header=True,
                                        callback_cell_clicked=tbl_callback,
                                        horizontal_header=["channel", "move", "color"])
        tbl.setObjectName("sk_table")
        btn_remove  = self.create_button(text="מחק SK", callback_clicked=remove_btn_callback, object_name="remove_button")

        # layout
        self.tables_list.append(tbl)
        self.create_v_layout([title, tbl, 10, btn_remove], parent=container)

        return container, tbl

    # ============================== Table ============================== #
    def _init_table(self, tbl: QTableWidget, all_moves, card_number):
        """
        This method create the table with all the rows and columns (without values).
        """
        self._set_table_size(tbl)

        was_blocked = tbl.blockSignals(True)
        for r in range(self.ROW_COUNT):
            self._create_col_0(tbl, r)                          # channel number
            self._create_col_1(tbl, r, card_number, all_moves)  # move (combo)
            self._create_col_2(tbl, r)                          # color
        tbl.blockSignals(was_blocked)

    def _create_col_0(self, tbl: QTableWidget, row_num: int):
        item = self.create_table_item(text=str(row_num + 1), center=True, editable=False, background=ConstantColor.gray_brush)
        tbl.setItem(row_num, 0, item)

    def _create_col_1(self, tbl: QTableWidget, row_num: int, card_number, moves: list[str]):
        callback = lambda text: self.update_name_method(card_number, row_num, text, self.cb_auto.isChecked())
        combo = self.create_combo(moves, callback_text_changed=callback, disable_wheel_event=True, add_dash=True)
        combo.setObjectName("move_combo")
        tbl.setCellWidget(row_num, 1, combo)

    def _create_col_2(self, tbl: QTableWidget, row_num: int):
        item = self.create_table_item(text="N", center=True, editable=False)
        tbl.setItem(row_num, 2, item)

    def _fill_table(self, tbl: QTableWidget, channels: list[dict]):
        """
        This method fill the tables with values from DB.
        """
        for ch in channels:
            row_num = ch["channel"] - 1
            self._fill_col_2(tbl, row_num, ch["color"])  # color
            self._fill_col_1(tbl, row_num, ch["name"])   # move (combo)

    def _fill_col_1(self, tbl: QTableWidget, row_num: int, name: str):
        combo = tbl.cellWidget(row_num, 1)
        combo.blockSignals(True)
        index = combo.findText(name) if name else 0
        combo.setCurrentIndex(index if index >= 0 else 0)  # unknown name -> fall back to "-"
        combo.blockSignals(False)

    def _fill_col_2(self, tbl: QTableWidget, row_num: int, color_name):
        tbl.item(row_num, 2).setText(self._color_name_to_icon(color_name))

    def _set_table_size(self, tbl: QTableWidget):
        tbl.verticalHeader().setVisible(False)
        tbl.setShowGrid(False)
        tbl.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        tbl.setColumnWidth(0, self.COL_CHANNEL_W)
        tbl.setColumnWidth(1, self.COL_MOVE_W)
        tbl.setColumnWidth(2, self.COL_COLOR_W)

        frame = tbl.frameWidth() * 2
        tbl.setFixedWidth(self.COL_CHANNEL_W + self.COL_MOVE_W + self.COL_COLOR_W + frame)

    def _color_name_to_icon(self, color_name) -> str:
        for color, icon in self.COLOR_ICONS:
            if color_name == color:
                return icon
        if color_name == TrafficColor.NONE:
            return TrafficColor.NONE.value
        return TrafficColor.ERROR.value

    # ============================== Logic ============================== #
    def _reset_view(self):
        """
        This method resets all the components the view.
        """
        self.clear_widget_from_layout([self.cards_layout])
        self.tables_list.clear()