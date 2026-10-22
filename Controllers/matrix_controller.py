from Controllers.base_controller import BaseController
from Managers.load_data_manager import LoadDataManager
from Managers.write_data_manager import WriteDataManager
from Utilities.enums import Authority
from Utilities.exceptions import MissingMatrixCell
from Utilities.variables import Var


class MatrixController(BaseController):
    def __init__(self, view, model):
        super().__init__(view, model)

        # Set View Methods
        self.view.update_wait_time_method   = self.update_wait_time

        # Controller Methods
        self.get_all_moves_without_blinkers = None

    def show_view(self) -> None:
        self.view.show_view(self.get_all_moves_without_blinkers(), self.get_model_data())

    # ============================== CRUD ============================== #
    def add_cells_json(self, data: list[list]) -> None:
        for triple in data:
            move_out = triple[0]
            move_in = triple[1]
            time = triple[2]
            self.model.set_wait_time(move_out, move_in, time)

    def update_wait_time(self, out_name:str, in_name:str, val:str|int) -> None:
        """
        This method update the cell
        """
        if val == "":
            self.model.remove_cell(out_name, in_name)
            self.show_view()
            return

        if isinstance(val, str) and not val.isdigit():
            self.view.show_error("הערך במטריצה חייב להיות מספר")
        else:
            self.model.set_wait_time(out_name, in_name, int(val))
        self.show_view()

    # ============================== Logic ============================== #

    # ============================== Validation ============================== #
    def is_locally_valid(self) -> bool:
        """
        This method check if the matrix has valid logic
        * if (x,y) has value so the method check if (y,x) has also value

        Used by Main Controller before writing to project
        """
        # Used by Main Controller
        try:
            self.model.is_valid()
            return True
        except MissingMatrixCell as e:
            self.view.show_error(str(e))
            return False

    # ============================== Debug ============================== #
    def add_cell_debug(self, out_name:str, in_name:str, val:int) -> None:
        """
        This method update the cell
        """
        self.model.set_wait_time(out_name, in_name, val)
        print(f"The move cell {out_name} -> {in_name} with value {val} has been added successfully")

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #






























    # ============================== Logic ============================== #




















    # def init_model(self, path):
    #     """
    #     This method initialize the matrix model
    #     """
    #     all_cells = LoadDataManager.load_matrix_data(path)
    #     for move_out, move_in, t1, t2 in all_cells:
    #         self.model.new_cell(move_out, move_in, t1)
    #         self.model.new_cell(move_in, move_out, t2)


    # ============================== CRUD ============================== #



    # ============================== Write To File ============================== #
    # def write_matrix_to_file(self, path_init_tk1):
    #     """
    #     This method write the data from the model to the project
    #     """
    #     if Var.AUTHORITY == Authority.TEL_AVIV:
    #         code = WriteDataManager.get_matrix_code_init_tk1_ta(path_init_tk1, self.model.all_cells)
    #         WriteDataManager.write_code(path_init_tk1, code)
    #
    #     elif Var.AUTHORITY == Authority.JERUSALEM:
    #         code = WriteDataManager.get_matrix_code_init_tk1_jerusalem(path_init_tk1, self.model.all_cells)
    #         WriteDataManager.write_code(path_init_tk1, code)
    #     #
    #     elif Var.AUTHORITY == Authority.NETIVEI_ISRAEL_FALCON:
    #         code = WriteDataManager.get_matrix_code_init_tk1_maatz_falcon(path_init_tk1, self.model.all_cells)
    #         WriteDataManager.write_code(path_init_tk1, code)


