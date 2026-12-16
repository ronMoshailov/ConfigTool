
from PyQt6.QtCore import QTime

from Controllers.base_controller import BaseController
from Modules.Constants.enums import Day
from Modules.Services.exceptions import EmptyScheduleException, ScheduleContinuousException


class ScheduleController(BaseController):
    def __init__(self, view, model):
        super().__init__(view, model)
        # Fields
        self.is_copy_sunday = None

        # Set View Methods
        self.view.add_row_method = self.add_row
        self.view.update_prog_number_method = self.update_prog_number
        self.view.update_time_method = self.update_time
        self.view.remove_row_method = self.remove_row
        self.view.copy_sunday_method = self.copy_sunday

    def show_view(self) -> None:
        self.view.show_view(self.get_model_data(), self.is_copy_sunday)

    # ============================== CRUD ============================== #
    def add_row(self, day: Day) -> None:
        """
        Add new row (time & program number) to the table

        :param day: Enum object that present the day
        """
        self.model.add_new_cell(day)
        self.show_view()

    def add_json_data(self, data):
        for day, triple in data.items():
            if not isinstance(day, Day):
                continue

            row_num = 0
            for hour, minute, program in triple:
                self.model.add_new_cell(day)
                self.model.update_cell_program(day, row_num, program)
                self.model.update_cell_time(day, row_num, int(hour), int(minute))
                row_num = row_num + 1

        self.model.copy_sunday()
        self.is_copy_sunday = data["copy_sunday"]

        # if days["sunday"] == days["monday"] == days["tuesday"] == days["wednesday"] == days["thursday"]:
        #
        #     for image in data:
        #         for i, _ in enumerate(image["phases"]):
        #             image["phases"][i] = JsonMananger._fix_move_name(image["phases"][i])

    def add_xml_data(self, data):
        self.model.add_new_data(data)
        self.is_copy_sunday = self.model.is_sunday_thursday_equal()

    def is_sunday_copied(self):
        """
        Return the boolean value that say if sunday was copied
        """
        return self.is_copy_sunday

    def update_prog_number(self, day: Day, row_num: int, prog_num: int) -> None:
        """
        Update the number of the program to row

        :param day: Enum object that present the day
        :param row_num: Number of the row
        :param prog_num: Number of the program
        """
        self.model.update_cell_program(day, row_num, prog_num)
        self.copy_sunday(self.is_copy_sunday)
        self.show_view()

    def update_time(self, day: Day, row_num: int, qtime: QTime) -> None:
        """
        Update the time of the row

        :param day: Enum object that present the day
        :param row_num: Row number of the table
        :param qtime: QTime that holds the time
        :return:
        """
        hour   = qtime.hour()
        minute = qtime.minute()
        # second = qtime.second()

        self.model.update_cell_time(day, row_num, hour, minute)
        self.copy_sunday(self.is_copy_sunday)
        self.show_view()

    def remove_row(self, day: Day, row_index: int) -> None:
        """
        Removes a row (time & program number) from the table

        :param day: Enum object that present the day
        :param row_index: Row number re remove
        """
        self.model.remove_cell(day, row_index)
        self.show_view()

    # ============================== Logic ============================== #
    def copy_sunday(self, state) -> None:
        """
        This method swap the value of the variable "is_copy_sunday"
        """
        if not state:
            self.is_copy_sunday = False
            return
        self.model.copy_sunday()
        self.is_copy_sunday = True
        self.show_view()

    # ============================== Validate ============================== #
    # def is_locally_valid(self) -> bool:
    #     """
    #     Validate if data in the model
    #     :return:
    #     """
    #     try:
    #         self.model.is_locally_valid()
    #         return True
    #
    #     except EmptyScheduleException as e:
    #         self.view.show_error(str(e))
    #         return False
    #
    #     except ScheduleContinuousException as e:
    #         self.view.show_error(str(e))
    #         return False

    # ============================== Debug ============================== #
    def insert_new_cells_debug(self, day, data_list) -> None:
        """
        This method reset and add new cells of program and time

        :param day: the day
        :param data_list: [(hours, minutes, num_prog)]
        """
        self.model.insert_new_cells_debug(day, data_list)
        print(f"Day '{day}' added to schedule with cells")

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #


















    # def init_model(self, path):
    #     data = LoadDataManager.load_schedule_data(path)
    #     for day, hour, minute, program_number in data:
    #         self.model.create_cell(day, hour, minute, program_number)
    #     self.is_copy_sunday = self.model.is_sunday_to_thursday_equal()
    #     self.view.is_copy_sunday = self.is_copy_sunday


    # ============================== CRUD ============================== #





    # ============================== Logic ============================== #




    # ============================== Write To File ============================== #
    # def write_to_file(self, path):
    #     """
    #     This method write the data from the model to the project
    #     """
    #     code = WriteDataManager.create_schedule_init_tk1_code(path, self.is_copy_sunday, self.model.all_schedule_tables)
    #
    #     with open(path, 'w', encoding='utf-8') as file:
    #         file.writelines(code)
