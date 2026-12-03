from PyQt6.QtWidgets import QDialog, QPlainTextEdit, QVBoxLayout

from Controllers.base_controller import BaseController
from Modules.Services.create_code import get_matrix_code
from Modules.Services.exceptions import MissingMatrixCell


class MatrixController(BaseController):
    def __init__(self, view, model):
        super().__init__(view, model)
        # fields
        self.is_three_added = False

        # Set View Methods
        self.view.update_wait_time_method   = self.update_wait_time
        self.view.add_three_method          = self.add_three
        self.view.get_code_method               = self.get_code

        # Controller Methods
        self.get_all_moves_without_blinkers = None
        self.get_all_traffic_flashing_moves_method = None

    def show_view(self) -> None:
        self.view.show_view(self.get_all_moves_without_blinkers(), self.get_model_data())

    # ============================== CRUD ============================== #
    def add_cells_json(self, data: list[list]) -> None:
        for triple in data:
            move_out = triple[0]
            move_in = triple[1]
            time = triple[2]
            self.model.set_wait_time(move_out, move_in, time)

    def add_cells(self, data: list[list]) -> None:
        for triple in data:
            move_out = triple[0]
            move_in = triple[1]
            t1 = triple[2]
            t2 = triple[3]

            self.model.set_wait_time(move_out, move_in, t1)
            self.model.set_wait_time(move_in, move_out, t2)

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
    def add_three(self):
        if self.is_three_added:
            return

        self.model.add_three(self.get_all_traffic_flashing_moves_method())
        self.is_three_added = True
        self.show_view()

    def get_code(self):
        code = get_matrix_code(self.get_model_data())

        if isinstance(code, list):
            code = "".join(code)

        dialog = QDialog()
        dialog.setWindowTitle("קוד")
        dialog.resize(900, 650)

        text = QPlainTextEdit(code)
        text.setReadOnly(True)

        layout = QVBoxLayout(dialog)
        layout.addWidget(text)

        dialog.exec()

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


