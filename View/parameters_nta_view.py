from View.base_view import BaseView


class ParametersNTAView(BaseView):
    MOVE_NAME_WIDTH = 70
    CHECKBOX_WIDTH = 70

    def __init__(self):
        super().__init__()
        # Fields
        self.min_dicts = {}
        self.max_dicts = {}
        self.type_dicts = {}

        # Controller Methods
        # self.add_io_method              = None
        # self.remove_io_method           = None
        # self.update_channel_method      = None

        # Self
        # self.setLayout(self._create_root())
        self.hide()

    def show_view(self, io24_data: list[dict], possible_channels: list) -> None:
        """
        Builds and displays the IO24 view based on the provided card data

        :param io24_data: List of dictionaries that each dictionary represents data of IO24 card
        :param possible_channels:
        """
        # self._clear_view()
        #
        # for card in io24_data:
        #     card_number = card["card_number"]
        #     channels    = card["channels"]
        #
        #     # create
        #     tbl = self._init_table(possible_channels, card_number)
        #     self._create_io_column(tbl, card_number)
        #
        #     # fill
        #     self._fill_table(tbl, channels)
        #
        # #
        # self.scroll_layout.addStretch(1)
        self.show()
    #
    #
    #
    #
    #
    #
    #
    #
    #
    #
    #
    #
    #
    #
    #
    #
    # # ============================== Layout ============================== #
    # def _create_root(self):
    #     """
    #     Set the root objects and return their layout.
    #     """
    #     # Up
    #     self.scroll_layout = self.create_h_layout(remove_margin=True)  # Scroll
    #     self.scroll_layout.setSpacing(16)  # Scroll
    #     self.scroll_area = self.init_scroll(self.scroll_layout)  # QScrollArea
    #
    #     # Down
    #     # callback = lambda _: self.add_io_method()
    #     # self.btn_add = self.create_button("הוסף", callback_clicked= callback)
    #
    #     # Root Layout
    #     return self.create_v_layout([self.scroll_area])
    #     # return self.create_v_layout([self.scroll_area, self.btn_add])
    #
    # def _init_table(self, possible_channels, card_number):
    #     """
    #     Create table without values and config the table.
    #     """
    #     tbl = self.create_table(row_count=0, column_count=2, even_row_color=True, vertical_header=False, stretch_horizontal_header=True, choosing=False, focus=False, horizontal_header=["מספר", "חיווט"])
    #     tbl.setObjectName("tbl")
    #     tbl.setColumnWidth(0, self.MOVE_NAME_WIDTH)
    #     tbl.setColumnWidth(1, self.CHECKBOX_WIDTH)
    #     tbl.verticalHeader().setMinimumSectionSize(40)  # Set minimum size
    #
    #     for row_num in range (24):
    #         self.add_row_to_table(tbl)
    #
    #         self._create_col_0(tbl, row_num)
    #         self._create_col_1(tbl, card_number, row_num, possible_channels)
    #
    #     self.table_dict[card_number] = tbl
    #
    #     return tbl
    #
    # def _create_io_column(self, table, card_number):
    #     """
    #     Create QWidget with all the components of the card (title, table, button) and order it as vertical layout
    #
    #     :param table: The table of the card
    #     :param card_number: Number of the card
    #     :return:
    #     """
    #     # QWidgets
    #     container       = self._create_container()
    #     title           = self.create_label(name=f"IO_0{card_number}", object_name="title", center=True)
    #     remove_button   = self._create_remove_btn(card_number)
    #
    #     # Layout
    #     container_layout = self.create_v_layout([title, table, remove_button])
    #     container.setLayout(container_layout)
    #
    #     #
    #     self.scroll_layout.addWidget(container)
    #
    # def _create_col_0(self, tbl, row_num: int):
    #     font = self.create_font(family="Arial", size=16)
    #     label = self.create_label(str(row_num + 1), center=True, font=font)
    #     tbl.setCellWidget(row_num, 0, label)
    #
    # def _create_col_1(self, tbl, card_number, row_num: int, possible_channels: list[str]) -> None:
    #     """
    #     Create and initialize the combo that manage the logic of changing channel
    #
    #     :param tbl: The table of the card
    #     :param card_number: Number of the card
    #     :param row_num: Row number of the card
    #     :param possible_channels: List of possible channels
    #     """
    #     callback = lambda value, idx=row_num: self.update_channel_method(card_number, idx, value)
    #     combo = self.create_combo(data=possible_channels, callback_text_changed=callback, add_dash=True, disable_wheel_event=True)
    #     tbl.setCellWidget(row_num, 1, combo)
    #
    # def _create_remove_btn(self, card_number) -> QPushButton:
    #     """
    #     Create and initialize the button of removing IO24 card
    #
    #     :param card_number: Number of the card
    #     """
    #     callback = lambda _: self.remove_io_method(card_number)
    #     remove_button = self.create_button("מחק", callback_clicked=callback, object_name="remove_button")
    #
    #     return remove_button
    #
    # def _create_container(self) -> QWidget:
    #     """
    #      Create and initialize the container widget that holds all the components of the card
    #     """
    #     wrap = self.create_widget(object_name="column_wrap")
    #     wrap.setFixedWidth(self.MOVE_NAME_WIDTH + self.CHECKBOX_WIDTH + 80)
    #
    #     return wrap
    #
    # # ============================== Logic ============================== #
    # def _clear_view(self) -> None:
    #     """
    #     Clear all the objects in the view
    #     """
    #     self.clear_widget_from_layout([self.scroll_layout])
    #     self.min_dicts.clear()
    #     self.max_dicts.clear()
    #     self.type_dicts.clear()
    #
    # def _fill_table(self, table, channels):
    #     """
    #     Fill the table with values.
    #
    #     :param table: The table to be filled
    #     :param channels: All moves that belong to the image(table)
    #     """
    #     for channel in channels:
    #         if channel["name"] == "":
    #             continue
    #         row_num = channel["channel"] - 1
    #         combo = table.cellWidget(row_num, 1)
    #         combo.setCurrentText(channel["name"])
    #
