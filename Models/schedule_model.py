import copy


class _CellScheduleModel:
    def __init__(self, hour: int, minute: int, prog_num: int):
        self.hour = hour
        self.minute = minute
        self.prog_num = prog_num


class _TableScheduleModel:
    def __init__(self, table_num):
        self.cell_list = []
        self.table_num = table_num

    def add_cell(self, hour, minute, prog_num):
        """
        This method add cell to the table
        """
        self.cell_list.append(_CellScheduleModel(hour, minute, prog_num))

    def get_all_channels(self):
        """
        This method return all cells that belong to this table
        """
        return self.cell_list

    def is_empty(self):
        """
        This method check if the model has value
        :return: True if empty, False otherwise
        """
        if not self.cell_list:
            return True
        return False

    def is_table_equal(self, tbl):
        for cell1, cell2 in zip(self.cell_list, tbl.cell_list):
            if cell1.prog_num != cell2.prog_num:
                return False
            if cell1.hour != cell2.hour:
                return False
            if cell1.minute != cell2.minute:
                return False
        return True

class ScheduleModel:
    def __init__(self):
        self.all_schedule_tables = []
        for i in range(7):
            self.all_schedule_tables.append(_TableScheduleModel(i))

    # ============================== CRUD ============================== #
    def create_cell(self, table_num, hour, minute, prog_num):
        """
        This method create a cell and append it to the table
        """
        for table in self.all_schedule_tables:
            if table.table_num == table_num:
                table.add_cell(hour, minute, prog_num)
                return

    def get_all_channels(self, table_num):
        """
        This method return all cells that belong to this table
        """
        for table in self.all_schedule_tables:
            if table.table_num == table_num:
                return table.get_all_channels()
        return []

    def remove_cell_from_table(self, table_number, row):
        """
        This method removes a cell from the table
        """
        for table in self.all_schedule_tables:
            if table.table_num == table_number:
                table.cell_list.pop(row)

    def add_cell_to_table(self, table_num):
        """
        This method add empty cell to the table
        """
        for table in self.all_schedule_tables:
            if table.table_num == table_num:
                table.add_cell(0, 0, 1)

    def set_new_cells(self, idx, data_list):
        """
        This method clear the cells in the table and append them back with new data
        """
        self.all_schedule_tables[idx].cell_list.clear()
        for (hour, minute, prog_num) in data_list:
            self.all_schedule_tables[idx].add_cell(hour, minute, prog_num)

    def set_prog_number(self, idx, row_num, prog_num):
        """
        This method set program number to a cell of a table
        """
        channels = self.all_schedule_tables[idx].get_all_channels()
        channels[row_num].prog_num = prog_num

    # ============================== Logic ============================== #
    def reset_schedule_model(self):
        """
        This method clear all the data in the model
        """
        self.all_schedule_tables.clear()
        for i in range(7):
            self.all_schedule_tables.append(_TableScheduleModel(i))

    def copy_sunday(self):
        for i in range(1, 5):
            self.all_schedule_tables[i].cell_list = copy.deepcopy(self.all_schedule_tables[0].cell_list)
        # source_table = self.all_schedule_tables[0]
        #
        # # עוברים על האינדקסים 1 עד 4 כולל
        # for i in range(1, 5):
        #     dest_table = self.all_schedule_tables[i]
        #
        #     # מנקים את הטבלה היעד
        #     dest_table.cell_list.clear()
        #
        #     # מעתיקים את התאים מאינדקס 0 עם יצירת אובייקטים חדשים (לשמירה על עצמאות)
        #     for cell in source_table.cell_list:
        #         dest_table.add_cell(cell.hour, cell.minute, cell.prog_num)

    def is_sunday_to_thursday_equal(self):
        for i in range(1,5):
            if not self.all_schedule_tables[0].is_table_equal(self.all_schedule_tables[i]):
                return False
        return True

    def is_empty(self):
        """
        This method check if the model has value
        :return: True if empty, False otherwise
        """
        return all(table.is_empty() for table in self.all_schedule_tables)
