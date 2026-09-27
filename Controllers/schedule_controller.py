from Managers.load_data_manager import LoadDataManager
from Managers.write_data_manager import WriteDataManager


class ScheduleController:
    def __init__(self, view, model):
        # Fields
        self.view               = view
        self.model              = model
        self.is_copy_sunday     = None

        # Set View Methods
        self.view.remove_row_method             = self.remove_row
        self.view.add_row_method                = self.add_row
        self.view.set_prog_number_method        = self.set_prog_number
        self.view.copy_sunday_method            = self.copy_sunday
        # self.view.set_new_cells_method          = self.set_new_cells

    def init_model(self, path):
        data = LoadDataManager.load_schedule_data(path)
        for day, hour, minute, program_number in data:
            self.model.create_cell(day, hour, minute, program_number)
        self.is_copy_sunday = self.model.is_sunday_to_thursday_equal()
        self.view.is_copy_sunday = self.is_copy_sunday

    def show_view(self):
        self.view.show_view(self._convert_model_data(), self.is_copy_sunday)

    def hide_view(self):
        """
        This method hide the view
        """
        self.view.hide_view()

    # ============================== CRUD ============================== #
    def set_new_cells(self, idx, data_list):
        """
        This method reset and add new cells of program and time

        :param idx: the day
        :param data_list: [(hours, minutes, num_prog)]
        """
        self.model.set_new_cells(idx, data_list)

    def remove_row(self, table_number, row_index):
        """
        This method removes a row (time & program number) from the table
        """
        self.model.remove_cell_from_table(table_number, row_index)
        self.show_view()

    def add_row(self, table_number):
        """
        This method add new row (time & program number) to the table
        """
        self.model.add_cell_to_table(table_number)
        self.show_view()

    def set_prog_number(self, idx, row_num, prog_num):
        self.model.set_prog_number(idx, row_num, prog_num)
        self.show_view()

    # ============================== Logic ============================== #
    def _convert_model_data(self) -> list[dict]:
        """
        This method convert the data from the model to dictionary.
        """
        formatted_data = []

        for table in self.model.all_schedule_tables:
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

    def reset(self):
        # Used By Main Controller
        """
        This method clear all the data in the model
        """
        self.model.reset_schedule_model()


    def copy_sunday(self, state):
        """
        This method swap the value of the variable "is_copy_sunday"
        """
        if not state:
            return
        self.model.copy_sunday()
        self.is_copy_sunday = True
        self.show_view()

    # ============================== Write To File ============================== #
    def write_to_file(self, path):
        """
        This method write the data from the model to the project
        """
        code = WriteDataManager.create_schedule_init_tk1_code(path, self.is_copy_sunday, self.model.all_schedule_tables)

        with open(path, 'w', encoding='utf-8') as file:
            file.writelines(code)
