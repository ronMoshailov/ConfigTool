from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QTableWidgetItem
from Modules.Constants.constants import ConstantColor
from Modules.Constants.style import matrix_panel_style

from View.base_view import BaseView


class MatrixView(BaseView):
    def __init__(self):
        super().__init__()
        # Fields
        self.tbl = self.create_table(callback_item_changed=self._on_cell_changed,
                                     even_row_color=True            , focus=False                   , choosing=False,
                                     stretch_vertical_header=True   , stretch_horizontal_header=True,
                                     min_col_px=80                  , min_row_px=50)

        self.flip_button = self.create_button(text="היפוך" ,callback_clicked=self.flip)
        self.button_column = self.create_v_layout([self.flip_button, "s"])

        # Controller Methods
        self.update_wait_time_method    = None

        # Root
        root_layout = self.create_h_layout([self.tbl, self.button_column])

        # Self
        self.setLayout(root_layout)
        self.setStyleSheet(matrix_panel_style)
        self.setObjectName("RootWidget")
        self.hide()

    def show_view(self, all_names: list[str], all_cells: list[dict]) -> None:
        """
        This method clear the table and manage the flow of filling the cells.

        :param all_names: list of names of all the moves
        :param all_cells: list of dictionaries of all the data cells
        """
        # Data
        length   = len(all_names)

        #
        self.tbl.clear()                        # clear content and headers

        # Set Matrix
        self.tbl.blockSignals(True)             # block signals
        self._init_table(all_names)             # create table without values
        self._fill_values(all_cells, length)    # set values from DB
        self._disable_pedestrian()              # disable pedestrian cells
        self._shade_diagonal(length)            # shade diagonal
        self.tbl.blockSignals(False)            # release signals
        self.show()

    # ============================== Layout ============================== #
    def _init_table(self, all_moves_names: list[str]) -> None:
        """
        This method create the table with all the items (without values)

        :param all_moves_names: list of names of all the moves
        """
        length = len(all_moves_names)

        # Set headers
        self.tbl.setRowCount(length)                 # set how many rows the table will have
        self.tbl.setColumnCount(length)              # set how many columns the table will have
        self.tbl.setHorizontalHeaderLabels(all_moves_names)     # set headers
        self.tbl.setVerticalHeaderLabels(all_moves_names)       # set headers

        # Set empty cells in all the table
        self._set_empty_cells(length)

    def _set_empty_cells(self, length: int) -> None:
        """
        This method sets "table item" to all the cells.

        :param length: length of the table (square matrix)
        """
        for i in range(length):
            for j in range(length):
                item = self.create_table_item(center=True, font_size=44)
                self.tbl.setItem(i, j, item)

    def _shade_diagonal(self, length: int) -> None:
        """
        This method shades the diagonal of the matrix with the value '-'.
        The cell become light gray and not editable.

        :param length: length of the table (square matrix)
        """
        for i in range(length):
            item = self.tbl.item(i, i)
            self.set_table_item_text(item, "—")
            self.set_table_item_editable(item, False)
            self.set_table_item_background(item, ConstantColor.light_gray_color)

    def _disable_pedestrian(self) -> None:
        """
        This method disables all the cells that the move_in & move_out is pedestrian.
        The cell become light red and not editable.
        """
        p_rows = p_cols = [i for i in range(self.tbl.rowCount()) if self.tbl.verticalHeaderItem(i).text().strip().lower().startswith('p')]

        for i in p_rows:
            for j in p_cols:
                item = self.tbl.item(i, j)
                self.set_table_item_editable(item, False)
                self.set_table_item_background(item, ConstantColor.light_red_color)

    # ============================== Logic ============================== #
    def _on_cell_changed(self, item: QTableWidgetItem) -> None:
        """
        This method case of cell value has been changed.
        The method take from the table the move_out, move_in and the value and send them to the controller.

        :param item: QTableWidgetItem that been changed.
        """
        row_idx = item.row()  # get row index of the item
        col_idx = item.column()  # get column index of the item

        row_name = self.tbl.verticalHeaderItem(row_idx).text().strip()  # get row header name
        col_name = self.tbl.horizontalHeaderItem(col_idx).text().strip()  # get column header name

        val = item.text().strip()
        self.update_wait_time_method(row_name, col_name, val)

    def _fill_values(self, all_cells: list[dict], length: int):
        """
        This method fill all the table with the value from the parameters.
        :param all_cells: list of dictionaries of all the data cells
        :param length: length of the table (square matrix)
        """
        # data
        row_idx = {}  # key - value of header, value - index of the header
        col_idx = {}  # key - value of header, value - index of the header

        # set index to each header
        for i in range(length):
            header_widget = self.tbl.verticalHeaderItem(i)
            row_idx[header_widget.text().strip()] = i  # key - value of header, value - index of the header
            col_idx[header_widget.text().strip()] = i  # key - value of header, value - index of the header

        # fill DB values
        for cell in all_cells:
            i = row_idx.get(cell["out"]) # value = dict.get(key)
            j = col_idx.get(cell["in"])
            self.tbl.item(i, j).setText(str(cell["time"])) # fill the cell

    def flip(self):
        if self.tbl.layoutDirection() == Qt.LayoutDirection.RightToLeft:
            self.tbl.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        else:
            self.tbl.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
