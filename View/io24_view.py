from View.base_view import BaseView


class Io24View(BaseView):
    MOVE_NAME_WIDTH = 70
    CHECKBOX_WIDTH = 70

    def __init__(self):
        super().__init__()

        # Set Controller Methods
        self.add_io_method = None  #
        self.remove_io_method = None  #
        self.update_channel_method = None #

        # Data
        self.table_dict = {}

        # Create Root
        root_layout = self._create_root()

        # =============== Self =============== #
        self.setLayout(root_layout)
        # self.setStyleSheet(Utilities.style.image_panel_style)
        self.hide()

    def show_view(self, io24_data, possible_channels):
        self._clear_view()  # clear view
        for i in range(len(io24_data)):
            self._create_io_column(io24_data[i], possible_channels)
        self.scroll_layout.addStretch(1)
        self.show()  # show panel

    # ============================== Layout ============================== #
    def _create_root(self):
        """
        This method creates the root widget.
        """
        # Up
        self.scroll_layout = self.create_h_layout(remove_margin=True)  # Scroll
        self.scroll_layout.setSpacing(16)  # Scroll
        self.scroll_area = self.init_scroll(self.scroll_layout)  # QScrollArea

        # Down
        self.btn_add = self._create_add_btn()  # Add Button

        # Root Layout
        root_layout = self.create_v_layout([self.scroll_area, self.btn_add])

        return root_layout

    def _create_add_btn(self):
        btn = self.create_button("הוסף", callback_clicked= lambda _: self.add_io_method())
        # btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        # btn.setFixedWidth(400)

        return btn





















    def _create_remove_btn(self, card_number):
        callback = lambda _: self.remove_io_method(card_number)
        remove_button = self.create_button("מחק", callback_clicked=callback, object_name="remove_button")

        return remove_button

    def _create_container(self):
        wrap = self.create_widget(object_name="column_wrap")
        wrap.setFixedWidth(self.MOVE_NAME_WIDTH + self.CHECKBOX_WIDTH + 80)

        return wrap


    def _clear_view(self):
        self.clear_widget_from_layout([self.scroll_layout])
        self.table_dict.clear()

    def _create_io_column(self, io24_data, possible_channels):
        """

        :param io24_data:
        :param move_data:
        :param detector_data:
        :return:
        """
        # Data
        card_number = io24_data["card_number"]
        channels    = io24_data["channels"]

        #
        container = self._create_container()
        title = self.create_label(f"IO_0{card_number}", object_name="title", center=True)
        table = self._init_table(possible_channels, card_number)
        remove_button = self._create_remove_btn(card_number)

        container_layout = self.create_v_layout([title, table, remove_button])
        container.setLayout(container_layout)

        #
        self._fill_table(table, channels)
        self.table_dict[card_number] = table
        self.scroll_layout.addWidget(container)

    def _create_table(self):
        tbl = self.create_table(row_count=0, column_count=2, even_row_color=True, vertical_header=False, stretch_horizontal_header=True, choosing=False, focus=False, horizontal_header=["מספר", "חיווט"])
        tbl.setObjectName("tbl")
        tbl.setColumnWidth(0, self.MOVE_NAME_WIDTH)
        tbl.setColumnWidth(1, self.CHECKBOX_WIDTH)
        tbl.verticalHeader().setMinimumSectionSize(40)  # Set minimum size
        return tbl

    def _init_table(self, possible_channels, card_number):
        """
        Create table and config the table.

        :return: QTableWidget
        """
        tbl = self._create_table()

        # build move rows in table
        for row_num in range (24):
            self.add_row_to_table(tbl)

            # col 0 (label)
            font = self.create_font(family="Arial", size=16)
            label = self.create_label(str(row_num+1), center=True, font=font)
            tbl.setCellWidget(row_num, 0, label)

            # col 1 (checkbox)
            callback = lambda value, idx=row_num, card_num = card_number: self.update_channel_method(card_num, idx, value)
            combo = self.create_combo(data=possible_channels, callback_text_changed=callback, add_dash=True, disable_wheel_event=True)
            # container = self.create_widget()
            # self.create_h_layout(["s", check_box, "s"], parent=container, remove_margin=True)
            # tbl.setCellWidget(row_num, 1, container)
            tbl.setCellWidget(row_num, 1, combo)

        return tbl

    # # ============================== Logic ============================== #
    def _fill_table(self, table, channels):
        """
        This method fill the table with all moves and values.

        :param table: The table to be filled
        :param all_moves: All moves that belong to the image(table)
        :return: None
        """
        for channel in channels:
            # skip
            if channel["name"] == "":
                continue

            #
            row_num = channel["channel"] - 1
            combo = table.cellWidget(row_num, 1)
            combo.setCurrentText(channel["name"])


