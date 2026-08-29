import Utilities

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QTableWidgetItem
from Utilities.constants import ConstantColor

from View.base_view import BaseView


class MatrixView(BaseView):
    def __init__(self):
        super().__init__()

        # Controller Methods
        self.update_wait_time_method    = None
        self.remove_cell_method         = None

        # Data
        self.moves_length   = None
        self.tbl            = None
        self.tbl = self.create_table(callback_item_changed=self._on_cell_changed,even_row_color=True, focus=False, choosing=False, stretch_vertical_header=True, stretch_horizontal_header=True, min_col_px=80, min_row_px=50)

        # Self
        root_layout = self.create_v_layout([self.tbl])
        self.setLayout(root_layout)
        self.setStyleSheet(Utilities.style.matrix_panel_style)
        self.setObjectName("RootWidget")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.hide()

    def show_view(self, all_names, all_cells):
        # Data
        self.moves_length   = len(all_names)

        # Set Matrix
        self.tbl.blockSignals(True)         # block signals
        self._init_table(all_names)         # create table without values
        self._fill_values(all_cells)        # set values from DB
        self._disable_pedestrian()          # disable pedestrian cells
        self._shade_diagonal()              # shade diagonal
        self.tbl.blockSignals(False)        # release signals
        self.show()

    # ============================== Layout ============================== #
    def _init_table(self, all_moves_names: list):
        """
        This method create the table with all the items (without values)

        :param all_moves_names: list of names of all the moves
        :return: None
        """
        self.tbl.clear()                                        # clear content and headers

        # Set headers
        self.tbl.setRowCount(self.moves_length)                 # set how many rows the table will have
        self.tbl.setColumnCount(self.moves_length)              # set how many columns the table will have
        self.tbl.setHorizontalHeaderLabels(all_moves_names)     # set headers
        self.tbl.setVerticalHeaderLabels(all_moves_names)       # set headers

        # Set empty cells in all the table
        for i in range(self.moves_length):
            for j in range(self.moves_length):
                item = self.create_table_item(center=True, font_size=44)
                self.tbl.setItem(i, j, item)

    # ============================== Logic ============================== #
    def _disable_pedestrian(self):
        """
        This method disables all the cells that the move_in & move_out is pedestrian.
        The cell become light red and not editable.

        :return: None
        """
        p_rows = p_cols = [i for i in range(self.tbl.rowCount()) if self.tbl.verticalHeaderItem(i).text().strip().lower().startswith('p')]

        for i in p_rows:
            for j in p_cols:
                item = self.tbl.item(i, j)
                self.set_table_item_editable(item, False)
                self.set_table_item_background(item, ConstantColor.light_red_color)

    def _shade_diagonal(self):
        """
        This method shades the diagonal of the matrix with the value '-'.
        The cell become light gray and not editable.

        :return: None
        """
        for i in range(self.moves_length):
            item = self.tbl.item(i, i)
            self.set_table_item_text(item, "—")
            self.set_table_item_editable(item, False)
            self.set_table_item_background(item, ConstantColor.light_gray_color)

    def _on_cell_changed(self, item: QTableWidgetItem):
        row_idx = item.row()        # get row index of the item
        col_idx = item.column()     # get column index of the item

        row_name    = self.tbl.verticalHeaderItem(row_idx).text().strip()      # get row header name
        col_name    = self.tbl.horizontalHeaderItem(col_idx).text().strip()    # get column header name
        val         = item.text().strip()
        if val == "":
            self.remove_cell_method(row_name, col_name)
        else:
            self.update_wait_time_method(row_name, col_name, val)

    def _fill_values(self, all_cells):
        # data
        row_idx = {}  # key - value of header, value - index of the header
        col_idx = {}  # key - value of header, value - index of the header

        # set index to each header
        for i in range(self.moves_length):
            header_widget = self.tbl.verticalHeaderItem(i)
            row_idx[header_widget.text().strip()] = i  # key - value of header, value - index of the header
            col_idx[header_widget.text().strip()] = i  # key - value of header, value - index of the header

        # fill DB values
        for cell in all_cells:
            i = row_idx.get(cell.move_out) # value = dict.get(key)
            j = col_idx.get(cell.move_in)
            self.tbl.item(i, j).setText(str(cell.wait_time)) # fill the cell


