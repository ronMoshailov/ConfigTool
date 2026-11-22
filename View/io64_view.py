from View.base_view import BaseView


class Io64View(BaseView):
    def __init__(self):
        super().__init__()
        # Field
        self.input_table = None
        self.output_table = None

        # Controller Methods
        self.update_channel_method = None
        self.set_comment_method = None

        # Self
        self.setLayout(self._create_root())
        self.hide()

    def show_view(self, io64_data, possible_channels):
        self._clear_view()

        self.init_col_0()
        self.init_col_1(possible_channels)

        self.fill_col_1(io64_data)

        self.show()

    # ============================== Layout ============================== #
    def _create_root(self):
        """
        Creates the root layout
        """
        self.input_table    = self._create_input_table()
        self.output_table   = self._create_output_table()

        return self.create_h_layout([self.input_table, self.output_table])

    def _create_input_table(self):
        """
        Creates and config the input table
        """
        tbl = self.create_table(row_count=32, column_count=3, even_row_color=True, vertical_header=False,
                                stretch_horizontal_header=True, choosing=False, focus=False,
                                horizontal_header=["מספר", "חיווט", "הערה"])
        tbl.setObjectName("tbl")
        tbl.verticalHeader().setMinimumSectionSize(40)  # Set minimum size
        return tbl

    def _create_output_table(self):
        """
        Creates and config the output table
        """
        tbl = self.create_table(row_count=32, column_count=3, even_row_color=True, vertical_header=False,
                                stretch_horizontal_header=True, choosing=False, focus=False,
                                horizontal_header=["מספר", "חיווט", "הערה"])
        tbl.setObjectName("tbl")
        tbl.verticalHeader().setMinimumSectionSize(40)  # Set minimum size
        return tbl

    # ============================== Logic ============================== #
    def _clear_view(self) -> None:
        """
        Clear the input and output tables
        """
        self.input_table.clearContents()
        self.output_table.clearContents()

    def init_col_0(self) -> None:
        """
        Initializes the first column of input and output tables
        This column initialize the label of the row (number row)
        """
        for row_num in range(1, 33):
            font = self.create_font(family="Arial", size=16)

            label = self.create_label(str(row_num), center=True, font=font)
            self.input_table.setCellWidget(row_num-1, 0, label)

            label = self.create_label(str(row_num+32), center=True, font=font)
            self.output_table.setCellWidget(row_num-1, 0, label)


    def init_col_1(self, possible_channels) -> None:
        """
        Initializes the second column of input and output tables
        This column initialize the combo of the row (the value of the channel)
        """
        for row_num in range(32):
            callback = lambda value, channel_num=row_num: self.update_channel_method(channel_num, value)
            combo = self.create_combo(data=possible_channels, callback_text_changed=callback, add_dash=True, disable_wheel_event=True)
            self.input_table.setCellWidget(row_num, 1, combo)

            callback = lambda value, channel_num=row_num+32: self.update_channel_method(channel_num, value)
            combo = self.create_combo(data=possible_channels, callback_text_changed=callback, add_dash=True, disable_wheel_event=True)
            self.output_table.setCellWidget(row_num, 1, combo)

    def fill_col_1(self, io64_data: list[dict]) -> None:
        """
        Fill the second column of input and output tables with the values from the model

        :param io64_data:
        """
        for channel in io64_data:
            if channel["name"] == "":
                continue

            row_num = channel["channel"] - 1
            if row_num < 32:
                combo = self.input_table.cellWidget(row_num, 1)
                table = self.input_table
            else:
                combo = self.output_table.cellWidget(row_num-32, 1)
                table = self.output_table

            if channel["is_special"]:
                if row_num >= 32:
                    row_num = row_num - 32
                label = table.cellWidget(row_num, 0)
                value = label.text()
                label.setText(f"${value}")
                if combo.findText(channel["name"]) == -1:
                    combo.addItem(channel["name"])

            combo.setCurrentText(channel["name"])

