import copy

from Models.base_model import BaseModel
from Modules.Constants.enums import Day
from Modules.Services.exceptions import EmptyScheduleException, ScheduleContinuousException


class _CellScheduleModel:
    def __init__(self, hour: int, minute: int, prog_num: int):
        self.hour = hour
        self.minute = minute
        self.prog_num = prog_num

class _TableScheduleModel:
    def __init__(self, day: Day):
        self.cell_list = []
        self.day = day

    def add_cell(self, hour: int, minute: int, prog_num: int) -> None:
        """
        Add cell to the table
        """
        self.cell_list.append(_CellScheduleModel(hour, minute, prog_num))

    def get_all_cells(self) -> list[int]:
        """
        Return all cells that belong to this table
        """
        return self.cell_list

    def update_time(self, row_num:int, hour: int, minute: int) -> None:
        """
        Update the time of the cell

        :param row_num: Number of the row in the cells list
        :param hour: Number of the hour
        :param minute: Number of the minute
        """
        self.cell_list[row_num].hour = hour
        self.cell_list[row_num].minute = minute

    def update_program(self, row_num:int, program_num: int) -> None:
        """
        Update the time of the cell

        :param row_num: Number of the row in the cells list
        :param program_num: Number of the program
        """
        self.cell_list[row_num].prog_num = program_num

    # ============================== Validation ============================== #
    def is_empty(self) -> None:
        """
        Check if the model has value
        """
        if not self.cell_list:
            raise EmptyScheduleException(f"הטבלה של יום {self.day.get_heb_name()} ריקה")

    def is_sequential(self) -> None:
        """
        Check if each table has continuous Schedule
        """
        if len(self.cell_list) < 2:
            return

        perv = None
        curr = None

        for cell_list in self.cell_list:
            if perv is None:
                perv = cell_list.hour * 60 + cell_list.minute
                continue
            curr = cell_list.hour * 60 + cell_list.minute

            if curr < perv:
                raise ScheduleContinuousException(f"השעות של יום {self.day.get_heb_name()} לא עיקביות")
            perv = curr

    def is_table_equal(self, tbl) -> bool:
        """
        Check if two tables have the same schedule

        :param tbl: Table schedule to compare with
        """
        for cell1, cell2 in zip(self.cell_list, tbl.cell_list):
            if cell1.prog_num != cell2.prog_num:
                return False
            if cell1.hour != cell2.hour:
                return False
            if cell1.minute != cell2.minute:
                return False
        return True

class ScheduleModel(BaseModel):
    def __init__(self):
        super().__init__()
        self.all_schedule_tables = []

        for day in Day:
            self.all_schedule_tables.append(_TableScheduleModel(day))

    # ============================== CRUD ============================== #
    def add_new_cell(self, day: Day) -> None:
        """
        Add empty cell to the table

        :param day: Enum object that present the day
        """
        table = self.get_table_by_day(day)
        if table is None:
            return
        table.add_cell(0, 0, 1)

    def add_new_data(self, data):
        for day, table_data in data.items():
            table = self.get_table_by_day(day)
            for triple in table_data:
                hour = triple[0]
                minute = triple[1]
                prog_num = triple[2]

                table.add_cell(hour, minute, prog_num)

    def get_table_by_day(self, day: Day) -> _TableScheduleModel | None:
        """
        Search and return the table that match the day

        :param day: Enum object that present the day
        """
        for table in self.all_schedule_tables:
            if table.day == day:
                return table
        return None

    def update_cell_time(self, day: Day, row_num: int, hour: int, minute: int):
        """
        Update the time of the cell

        :param day: Enum object that present the day
        :param row_num: Number of the row in the cells list
        :param hour: Hour of the cell
        :param minute: Minute of the cell
        """
        table = self.get_table_by_day(day)
        if table is None:
            return
        table.update_time(row_num, hour, minute)

    def update_cell_program(self, day: Day, row_num: int, prog_num: int):
        """
        This method set program number to a cell of a table
        """
        table = self.get_table_by_day(day)
        if table is None:
            return
        table.update_program(row_num, prog_num)

    def remove_cell(self, day: Day, row):
        """
        Remove cell from table

        :param day: Enum object that present the day
        :param row: Number of the row to remove
        """
        table = self.get_table_by_day(day)
        if table is None:
            return
        table.cell_list.pop(row)

    # ============================== Logic ============================== #
    def reset_model(self) -> None:
        """
        Clear all the data in the model
        """
        self.all_schedule_tables.clear()
        for day in Day:
            self.all_schedule_tables.append(_TableScheduleModel(day))

    def copy_sunday(self) -> None:
        """
        Copy the data from the table of Sunday to Monday up to Thursday
        """
        sunday_table = self.get_table_by_day(Day.SUNDAY)

        self.get_table_by_day(Day.MONDAY).cell_list = copy.deepcopy(sunday_table.cell_list)
        self.get_table_by_day(Day.TUESDAY).cell_list = copy.deepcopy(sunday_table.cell_list)
        self.get_table_by_day(Day.WEDNESDAY).cell_list = copy.deepcopy(sunday_table.cell_list)
        self.get_table_by_day(Day.THURSDAY).cell_list = copy.deepcopy(sunday_table.cell_list)

    def is_sunday_thursday_equal(self):
        sunday_table = self.get_table_by_day(Day.SUNDAY)
        monday_table = self.get_table_by_day(Day.MONDAY)
        tuesday_table = self.get_table_by_day(Day.THURSDAY)
        wednesday_table = self.get_table_by_day(Day.WEDNESDAY)
        thursday_table = self.get_table_by_day(Day.THURSDAY)

        if sunday_table.is_table_equal(monday_table) and sunday_table.is_table_equal(tuesday_table) and sunday_table.is_table_equal(wednesday_table) and sunday_table.is_table_equal(thursday_table):
            return True
        return False

    def get_data(self) -> list[dict]:
        """
        Convert the data from the model to dictionary.
        """
        formatted_data = []

        for table in self.all_schedule_tables:
            table_dict = {
                "day": table.day,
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

    # ============================== Validation ============================== #
    def is_locally_valid(self) -> None:
        """
        Check if the local data in the model is valid
        """
        self._is_empty()
        self._is_sequential()

    def _is_empty(self) -> None:
        """
        Validate if the model has value
        """
        for table in self.all_schedule_tables:
            table.is_empty()

    def _is_sequential(self) -> None:
        """
        Validate if the time of the table are continuously
        """
        for table in self.all_schedule_tables:
            table.is_sequential()

    # ============================== Debug ============================== #
    def insert_new_cells_debug(self, day: Day, data_list: list[tuple[int, int, int]]):
        """
        Insert new cells fast to the table
        Used for debugging

        :param day: Enum object that present the day
        :param data_list: list of tuple (hour, minute, prog_num)
        """
        table = self.get_table_by_day(day)
        if table is None:
            return
        table.cell_list.clear()
        for (hour, minute, prog_num) in data_list:
            table.add_cell(hour, minute, prog_num)

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #




















    # ============================== Logic ============================== #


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


    # def is_sunday_to_thursday_equal(self):
    #     sunday_table = self.get_table_by_day(Day.SUNDAY)
    #     monday_table = self.get_table_by_day(Day.SUNDAY)
    #     tuesday_table = self.get_table_by_day(Day.SUNDAY)
    #     wednesday_table = self.get_table_by_day(Day.SUNDAY)
    #     thursday_table = self.get_table_by_day(Day.SUNDAY)
    #
    #     if not sunday_table.is_table_equal(monday_table) or not sunday_table.is_table_equal(tuesday_table) or not sunday_table.is_table_equal(wednesday_table) or not sunday_table.is_table_equal(thursday_table):
    #             return False
    #     return True



