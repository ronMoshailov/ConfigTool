from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QTableWidget, QHBoxLayout, QVBoxLayout, QLabel, QTableWidgetItem

from Utilities.style import io64_style
from View.base_view import BaseView


class Io64View(BaseView):
    def __init__(self):
        super().__init__()

        # Set Controller Methods
        self.update_channel_method = None
        self.set_comment_method = None

        # Create Root
        root_layout = self._create_root()

        # =============== Self =============== #
        self.setLayout(root_layout)
        # self.setStyleSheet(Utilities.style.image_panel_style)
        self.hide()

    def show_view(self, io64_data, possible_channels):
        self._clear_view()  # clear view

        self.init_col_1()
        self.init_col_2(possible_channels)
        self.init_col_3()

        self.fill_col_2(io64_data)
        self.fill_col_3(io64_data)

        self.show()  # show panel

    # ============================== Layout ============================== #
    def _create_root(self):
        """
        This method creates the root widget.
        """
        self.input_table    = self._create_input_table()
        self.output_table   = self._create_output_table()

        return self.create_h_layout([self.input_table, self.output_table])

    def _create_input_table(self):
        tbl = self.create_table(row_count=32, column_count=3, even_row_color=True, vertical_header=False,
                                stretch_horizontal_header=True, choosing=False, focus=False,
                                horizontal_header=["מספר", "חיווט", "הערה"])
        tbl.setObjectName("tbl")
        tbl.verticalHeader().setMinimumSectionSize(40)  # Set minimum size
        return tbl

    def _create_output_table(self):
        tbl = self.create_table(row_count=32, column_count=3, even_row_color=True, vertical_header=False,
                                stretch_horizontal_header=True, choosing=False, focus=False,
                                horizontal_header=["מספר", "חיווט", "הערה"])
        tbl.setObjectName("tbl")
        tbl.verticalHeader().setMinimumSectionSize(40)  # Set minimum size
        return tbl

    # ============================== Logic ============================== #
    def _clear_view(self):
        self.input_table.clearContents()
        self.output_table.clearContents()

    def init_col_1(self):
        for row_num in range(1, 33):
            # col 0 (label)
            font = self.create_font(family="Arial", size=16)
            label = self.create_label(str(row_num), center=True, font=font)
            self.input_table.setCellWidget(row_num-1, 0, label)

            label = self.create_label(str(row_num+32), center=True, font=font)
            self.output_table.setCellWidget(row_num-1, 0, label)


    def init_col_2(self, possible_channels):
        for row_num in range(1, 33):
            callback = lambda value, channel_num=row_num: self.update_channel_method(channel_num, value)
            combo = self.create_combo(data=possible_channels, callback_text_changed=callback, add_dash=True, disable_wheel_event=True)
            self.input_table.setCellWidget(row_num-1, 1, combo)

            combo = self.create_combo(data=possible_channels, callback_text_changed=self.update_channel_method, add_dash=True, disable_wheel_event=True)
            self.output_table.setCellWidget(row_num-1, 1, combo)

    def init_col_3(self):
        for row_num in range(1, 33):
            checkbox = self.create_checkbox(is_checked=False, object_name="checkbox_comment", callback_state_changed=self.set_comment_method)
            self.input_table.setCellWidget(row_num-1, 2, checkbox)

            checkbox = self.create_checkbox(is_checked=False, object_name="checkbox_comment", callback_state_changed=self.set_comment_method)
            self.output_table.setCellWidget(row_num-1, 2, checkbox)

    def fill_col_2(self, io64_data):
        for channel in io64_data:
            # skip
            if channel["name"] == "":
                continue

            #
            row_num = channel["channel"] - 1
            if row_num < 32:
                combo = self.input_table.cellWidget(row_num, 1)
            else:
                combo = self.output_table.cellWidget(row_num, 1)

            combo.setCurrentText(channel["name"])

        pass

    def fill_col_3(self, io64_data):
        pass

    # # # ============================== Logic ============================== #
    # def _fill_table(self, table, channels):
    #     """
    #     This method fill the table with all moves and values.
    #
    #     :param table: The table to be filled
    #     :param all_moves: All moves that belong to the image(table)
    #     :return: None
    #     """
    #     for channel in channels:
    #         # skip
    #         if channel["name"] == "":
    #             continue
    #
    #         #
    #         row_num = channel["channel"] - 1
    #         combo = table.cellWidget(row_num, 1)
    #         combo.setCurrentText(channel["name"])
