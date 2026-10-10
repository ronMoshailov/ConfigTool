import copy

from Utilities.exceptions import EmptyScheduleException, ScheduleContinuousException


class _CellScheduleModel:
    def __init__(self, hour: int, minute: int, prog_num: int):
        self.hour = hour
        self.minute = minute
        self.prog_num = prog_num

    def set_cell_data(self, hour, minute):
        self.hour = hour
        self.minute = minute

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

    # ============================== Validation ============================== #
    def is_empty(self):
        """
        This method check if the model has value
        :return: True if empty, False otherwise
        """
        day = {0: "ראשון", 1: "שני", 2: "שלישי", 3: "רביעי", 4: "חמישי", 5: "שישי", 6: "שבת"}.get(self.table_num, "לא קיים")
        if not self.cell_list:
            raise EmptyScheduleException(f"הטבלה של יום {day} ריקה")

    def is_sequential(self):
        """
        """
        if len(self.cell_list) < 2:
            return

        perv = None
        curr = None
        day = {0: "ראשון", 1: "שני", 2: "שלישי", 3: "רביעי", 4: "חמישי", 5: "שישי", 6: "שבת"}.get(self.table_num, "לא קיים")

        for cell_list in self.cell_list:
            #
            if perv is None:
                perv = cell_list.hour*60 + cell_list.minute
                continue

            #
            curr = cell_list.hour*60 + cell_list.minute

            # check
            if curr < perv:
                raise ScheduleContinuousException(f"השעות של יום {day} לא עיקביות")

            #
            perv = curr

            # prev_cell = self.cell_list[i - 1]
            # curr_cell = self.cell_list[i]
            #
            # # המרה לדקות מתחילת היממה לשם השוואה קלה
            # prev_total_minutes = prev_cell.hour * 60 + prev_cell.minute
            # curr_total_minutes = curr_cell.hour * 60 + curr_cell.minute

            # אם התא הנוכחי שווה או קודם לתא שלפניו - הזמנים לא עוקבים/תקינים
            # if curr_total_minutes <= prev_total_minutes:
            #     return False
        #
        # return True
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

    def update_cell_time(self, table_num, row_num, hour, minute):
        all_channels = self.get_all_channels(table_num)
        all_channels[row_num].set_cell_data(hour, minute)

    def set_prog_number(self, idx, row_num, prog_num):
        """
        This method set program number to a cell of a table
        """
        channels = self.all_schedule_tables[idx].get_all_channels()
        channels[row_num].prog_num = prog_num

    # ============================== Logic ============================== #
    def reset_model(self):
        """
        This method clear all the data in the model
        """
        self.all_schedule_tables.clear()
        for i in range(7):
            self.all_schedule_tables.append(_TableScheduleModel(i))

    def is_valid(self):
        self.is_empty()
        self.is_sequential()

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
        for table in self.all_schedule_tables:
            table.is_empty()

    def is_sequential(self):
        for table in self.all_schedule_tables:
            table.is_sequential()

    def get_data(self) -> list[dict]:
        """
        This method convert the data from the model to dictionary.
        """
        formatted_data = []

        for table in self.all_schedule_tables:
            table_dict = {
                "table_num": table.table_num,
                "channels": []
            }
            for ch in table.cell_list:
                table_dict["channels"].append({
                    "hour": ch.hour,
                    "minute": ch.minute,
                    "prog_num": ch.prog_num
                })
            formatted_data.append(table_dict)

        return formatted_data

    def rename_move(self, old_name:str, new_name:str):
        pass

    def remove_move(self, new_move_name):
        pass

