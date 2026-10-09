import re

from Controllers.base_controller import BaseController
from Utilities.enums import Authority, MoveType
from Utilities.exceptions import DuplicateMoveError, InvalidMoveName

from Managers.load_data_manager import LoadDataManager
from Managers.write_data_manager import WriteDataManager
from Utilities.variables import Var


class MoveController(BaseController):
    def __init__(self, view, model):
        # Fields
        super().__init__()
        self.view   = view
        self.model  = model

        # Set View Methods
        self.view.add_move_method               = self.add_new_move
        self.view.remove_move_method            = self.remove_move
        self.view.update_type_method            = self.update_type
        self.view.update_min_green_method       = self.update_min_green
        self.view.update_main_method            = self.update_main

        # Controller Methods
        self.remove_move_from_matrix_method     = None
        self.global_remove_move                 = None

    def show_view(self):
        self.view.show_view(self.get_model_data())

    def hide_view(self):
        self.view.hide_view()




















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
    def add_new_move(self):
        """
        This method add new move to the model
        """
        try:
            self.model.add_move("k0", MoveType.T, False, 0)
            self.show_view()
        except DuplicateMoveError:
            return

    def get_move_type(self, move_name):
        # Used by Matrix Controller
        """
        This method return the type of the move
        """
        return self.model.get_move_type(move_name)

    def get_all_moves_names_without_blinkers(self):
        return self.model.get_all_moves_names_without_blinkers()

    def get_all_moves_names(self):
        # Used also in Main Controller
        """
        This method return all the moves names
        """
        return self.model.get_all_moves_names()

    def get_model_data(self):
        return self.model.get_data()

    def rename_move(self, old_name, new_name):
        # Used By Main Controller
        """
        This method rename a move
        """
        if old_name == new_name:
            return

        # Check if start with k/p/B
        if not (new_name.startswith("k") or new_name.startswith("p") or new_name.startswith("B")):
            error_str = "מופע חייב להתחיל עם k/p/B"
            self.view.show_error(error_str)
            self.show_view()
            raise InvalidMoveName(error_str)

        # Check if new name contain just words and numbers
        if not re.fullmatch(r"[A-Za-z0-9]+", new_name):
            error_str = "השם יכול להכיל רק אותיות, מספרים"
            self.view.show_error(error_str)
            self.show_view()
            raise InvalidMoveName(error_str)

        # Update model
        try:
            self.model.update_name(old_name, new_name)
        except DuplicateMoveError as e:
            self.view.show_error(str(e))
            self.show_view()
            raise e

        # If it's blinker fix the matrix and min green time
        if new_name.startswith("B"):
            self.remove_move_from_matrix_method(new_name)
            self.model.set_min_green(new_name, 0)

        # Refresh view
        self.show_view()

    def update_type(self, move_name,  new_type):
        """
        This method set a type to move
        """
        self.model.set_type(move_name,  new_type)

    def update_main(self, move_name, new_state):
        """
        This method set the new state to the move
        """
        self.model.set_main(move_name, new_state)

    def update_min_green(self, move, value):
        """
        This method set the new min green time to the move
        """
        if not value.isdigit():
            self.view.show_error(str("הערך יכול להכיל מספרים בלבד"))
            self.show_view()
        else:
            self.model.set_min_green(move, int(value))

    def remove_move(self, move_name):
        """
        This method removes the move from all the models
        """
        if self.model.remove_move(move_name):
            self.global_remove_move(move_name)
            self.show_view()

    # ============================== Logic ============================== #
    def reset(self):
        # Used By Main Controller
        """
        This method clear all the data in the model
        """
        self.model.reset_move_model()


    # ============================== debug ============================== #
    def add_move(self, move_name:str, move_type:MoveType, is_main:bool, min_green:int):
        self.model.add_move(move_name, move_type, is_main, min_green)

    # ============================== Write To File ============================== #
    def write_moves_to_project(self, path_tk1, path_init_tk1):
        # update tk1.java file
        if Var.AUTHORITY == Authority.TEL_AVIV:
            code = WriteDataManager.get_moves_code_tk1_ta(path_tk1, self.model.get_all_moves_names())
            WriteDataManager.write_code(path_tk1, code)

        elif Var.AUTHORITY == Authority.JERUSALEM:
            code = WriteDataManager.get_moves_code_tk1_jerusalem(path_tk1, self.model.get_all_moves_names())
            WriteDataManager.write_code(path_tk1, code)
        #
        elif Var.AUTHORITY == Authority.NETIVEI_ISRAEL_FALCON:
            code = WriteDataManager.get_moves_code_tk1_maatz_falcon(path_tk1, self.model.get_all_moves_names())
            WriteDataManager.write_code(path_tk1, code)

        # update init_tk1.java file
        if Var.AUTHORITY == Authority.TEL_AVIV:
            code = WriteDataManager.get_moves_code_init_tk1_ta(path_init_tk1, self.model.all_moves)
            WriteDataManager.write_code(path_init_tk1, code)

        elif Var.AUTHORITY == Authority.JERUSALEM:
            code = WriteDataManager.get_moves_code_init_tk1_jerusalem(path_init_tk1, self.model.all_moves)
            WriteDataManager.write_code(path_init_tk1, code)

        elif Var.AUTHORITY == Authority.NETIVEI_ISRAEL_FALCON:
            code = WriteDataManager.get_moves_code_init_tk1_maatz_falcon(path_init_tk1, self.model.all_moves)
            WriteDataManager.write_code(path_init_tk1, code)




