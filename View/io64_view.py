from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget

from Modules.Constants.style import io64_style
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
        self.get_code_method = None

        # Self
        self.setLayout(self._create_root())
        self.setObjectName("RootWidget")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)  # needed for #RootWidget background/border
        self.setStyleSheet(io64_style)                                   # the style was never applied before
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
        Creates the root layout:
            [card: inputs 1-32] [card: outputs 33-64] [side panel]
        """
        self.input_table    = self._create_input_table()
        self.output_table   = self._create_output_table()

        input_card  = self._create_card("כניסות (1-32)", self.input_table)
        output_card = self._create_card("יציאות (33-64)", self.output_table)
        side_panel  = self._create_side_panel()

        return self.create_h_layout([input_card, output_card, side_panel])

    def _create_card(self, title_text: str, table) -> QWidget:
        """
        Card = title + table
        """
        card = self.create_widget(object_name="card")
        card.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        title = self.create_label(title_text, object_name="table_title", center=True)
        self.create_v_layout([title, table], parent=card)

        return card

    def _create_side_panel(self) -> QWidget:
        """
        Side panel: title + 3 buttons, pinned to the top.
        The buttons are placeholders - not connected to anything yet.
        """
        panel = self.create_widget(object_name="side_panel")
        panel.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        title               = self.create_label("אפשרויות", object_name="side_title", center=True)
        callback = lambda _: self.get_code_method()
        code_btn   = self.create_button(text="הצג קוד", object_name="side_button", callback_clicked=callback)
        self.btn_option_2   = self.create_button(text="כפתור 2", object_name="side_button")
        self.btn_option_3   = self.create_button(text="כפתור 3", object_name="side_button")

        panel_layout = self.create_v_layout([title, code_btn, self.btn_option_2, self.btn_option_3])
        panel_layout.addStretch(1)

        panel.setLayout(panel_layout)
        return panel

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