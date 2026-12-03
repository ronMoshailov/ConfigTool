from PyQt6.QtWidgets import QDialog, QPlainTextEdit, QVBoxLayout

from Controllers.base_controller import BaseController
from Modules.Constants.enums import MoveType
from Modules.Services.create_code import get_moves_tk1_code, get_moves_init_tk1_code
from Modules.Services.exceptions import DuplicateMoveError, InvalidMoveName, MoveNotFound



class MoveController(BaseController):
    def __init__(self, view, model):
        super().__init__(view, model)

        # Set View Methods
        self.view.add_move_method               = self.add_new_move
        self.view.remove_move_method            = self.remove_move
        self.view.update_type_method            = self.update_type
        self.view.update_min_green_method       = self.update_min_green
        self.view.update_main_method            = self.update_main
        self.view.fix_min_green_method          = self.fix_min_green
        self.view.get_code_method               = self.get_code

        # Controller Methods
        self.remove_move_from_matrix_method     = None
        self.global_remove_move                 = None

    def show_view(self) -> None:
        self.view.show_view(self.get_model_data())

    # ============================== CRUD ============================== #
    def add_new_move(self) -> None:
        """
        This method add new move to the model
        """
        # Used by the view
        try:
            self.model.add_move("k0", MoveType.T, False, 0)
            self.show_view()
        except DuplicateMoveError:
            return

    def add_xml_data(self, data):
        for move_name, min_green, move_type, is_main in data:
            move_name = self.model.fix_name(move_name, move_type)
            self.add_signal_group(move_name, move_type, is_main, min_green)


    def add_signal_groups_json(self, data: list[dict]) -> None:
        """
        Add new signal groups to the model from the given data
        """
        for signal_group in data:
            try:
                if signal_group["type"] == MoveType.B or signal_group["type"] == MoveType.BC:
                    signal_group["min_green"] = 0
                self.model.add_move(signal_group["name"], signal_group["type"], signal_group["main"], signal_group["min_green"])
            except DuplicateMoveError:
                print(f"Duplicate move: {signal_group['name']}")

    def add_signal_group(self, name: str, move_type: MoveType, is_main: bool, min_green: int) -> None:
        try:
            self.model.add_move(name, move_type, is_main, min_green)
        except DuplicateMoveError:
            return

    def get_all_moves_names_without_blinkers(self) -> list[str]:
        """
        This method return all the moves names without the blinkers
        :return: List of all moves names without the blinkers
        """
        # Used by Matrix Controller
        return self.model.get_all_moves_names_without_blinkers()

    def get_all_moves_names(self) -> list[str]:
        """
        This method return all the moves names
        """
        # Used by (SK, Detector, Image, Phue) Controller
        return self.model.get_all_moves_names()

    def get_all_traffic_flashing_moves_names(self):
        return self.model.get_all_traffic_flashing_moves_names()

    def update_type(self, move_name,  new_type) -> None:
        """
        This method set a type to move
        """
        # Used by the view
        enum_type = MoveType.get_key_by_value(new_type)
        if enum_type is None:
            self.view.show_error("סוג מופע לא קיים")
            self.show_view()
            return

        # Update
        self.model.set_type(move_name,  enum_type)

        # If it's blinker fix the matrix and min green time
        if new_type == MoveType.B or new_type == MoveType.BC:
            self.remove_move_from_matrix_method(move_name)
            self.model.set_min_green(move_name, 0)

        self.show_view()

    def update_min_green(self, move, value) -> None:
        """
        This method set the new min green time to the move
        """
        # Used by the view
        if not value.isdigit():
            self.view.show_error(str("הערך יכול להכיל מספרים בלבד"))
            self.show_view()
        else:
            try:
                self.model.set_min_green(move, int(value))
            except MoveNotFound as e:
                self.view.show_error(str(e))

    def get_code(self):
        code_tk1 = get_moves_tk1_code(self.get_model_data())
        code_init_tk1 = get_moves_init_tk1_code(self.get_model_data())

        if isinstance(code_tk1, list):
            code_tk1 = "".join(code_tk1)
        if isinstance(code_init_tk1, list):
            code_init_tk1 = "".join(code_init_tk1)

        code = code_tk1 + "\n\n\n\n" + code_init_tk1

        dialog = QDialog()
        dialog.setWindowTitle("קוד")
        dialog.resize(900, 650)

        text = QPlainTextEdit(code)
        text.setReadOnly(True)

        layout = QVBoxLayout(dialog)
        layout.addWidget(text)

        dialog.exec()

    def update_main(self, move_name, new_state) -> None:
        """
        This method set the new state to the move
        """
        # Used by the view
        try:
            self.model.set_main(move_name, new_state)
        except MoveNotFound as e:
            self.view.show_error(str(e))

    def remove_move(self, move_name) -> None:
        """
        This method removes the move from all the models
        """
        if self.model.remove_move(move_name):
            self.global_remove_move(move_name)
            self.show_view()

    # ============================== Logic ============================== #
    def rename_move(self, old_name, new_name) -> None:
        """
        This method rename a move
        """
        # Used By Main Controller
        if old_name == new_name:
            return

        try:
            self.model.set_name(old_name, new_name)
            self.show_view()

        except (InvalidMoveName, DuplicateMoveError, MoveNotFound) as e:
            self.view.show_error(str(e))
            self.show_view()
            raise e

    def fix_min_green(self):
        self.model.fix_min_green()
        self.show_view()

    # ============================== Validation ============================== #
    # TODO: Add validation for moves data

    # ============================== Debug ============================== #
    def add_move_debug(self, move_name: str, move_type: MoveType, is_main: bool, min_green: int) -> None:
        """
        This method add new move to the model.
        Used just for debugging.
        """
        try:
            self.model.add_move(move_name, move_type, is_main, min_green)
            print(f"The move {move_name} has been added successfully")
        except DuplicateMoveError as e:
            print(str(e))

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #






























    # def init_model(self, path):
    #     """
    #     This method initialize the model from the data in the file
    #     """
    #     # Used in Main Controller
    #     all_moves = LoadDataManager.load_moves_data(path)
    #     for variable_name, move_type, is_main, min_green in all_moves:
    #         try:
    #             self.model.add_move(variable_name, move_type, is_main, int(min_green))
    #         except DuplicateMoveError:
    #             self.view.show_error(f"המופע {variable_name} כבר קיים במערכת")


    # ============================== CRUD ============================== #
    # def get_move_type(self, move_name):
    #     # Used by Matrix Controller
    #     """
    #     This method return the type of the move
    #     """
    #     return self.model.get_move_type(move_name)


















    # ============================== debug ============================== #

    # ============================== Write To File ============================== #
    # def write_moves_to_project(self, path_tk1, path_init_tk1):
    #     # update tk1.java file
    #     if Var.AUTHORITY == Authority.TEL_AVIV:
    #         code = WriteDataManager.get_moves_code_tk1_ta(path_tk1, self.model.get_all_moves_names())
    #         WriteDataManager.write_code(path_tk1, code)
    #
    #     elif Var.AUTHORITY == Authority.JERUSALEM:
    #         code = WriteDataManager.get_moves_code_tk1_jerusalem(path_tk1, self.model.get_all_moves_names())
    #         WriteDataManager.write_code(path_tk1, code)
    #     #
    #     elif Var.AUTHORITY == Authority.NETIVEI_ISRAEL_FALCON:
    #         code = WriteDataManager.get_moves_code_tk1_maatz_falcon(path_tk1, self.model.get_all_moves_names())
    #         WriteDataManager.write_code(path_tk1, code)
    #
    #     # update init_tk1.java file
    #     if Var.AUTHORITY == Authority.TEL_AVIV:
    #         code = WriteDataManager.get_moves_code_init_tk1_ta(path_init_tk1, self.model.all_moves)
    #         WriteDataManager.write_code(path_init_tk1, code)
    #
    #     elif Var.AUTHORITY == Authority.JERUSALEM:
    #         code = WriteDataManager.get_moves_code_init_tk1_jerusalem(path_init_tk1, self.model.all_moves)
    #         WriteDataManager.write_code(path_init_tk1, code)
    #
    #     elif Var.AUTHORITY == Authority.NETIVEI_ISRAEL_FALCON:
    #         code = WriteDataManager.get_moves_code_init_tk1_maatz_falcon(path_init_tk1, self.model.all_moves)
    #         WriteDataManager.write_code(path_init_tk1, code)




