from Models.base_model import BaseModel
from Utilities.enums import MoveType
from Utilities.exceptions import DuplicateMoveError


class _Move:
    def __init__(self, name: str, move_type: MoveType, is_main: bool, min_green: int):
        self.name       = name
        self.type       = move_type
        self.is_main    = is_main
        self.min_green  = min_green


class MoveModel(BaseModel):
    def __init__(self):
        super().__init__()
        self.all_moves = []

    # ============================== CRUD ============================== #
    def add_move(self, name: str, move_type: MoveType, is_main: bool, min_green: int = 0):
        """
        This method add new move to the model
        """
        # Check if the move already exist
        if self._is_move_exist(name):
            raise DuplicateMoveError("המופע כבר קיים במערכת")

        # Create move
        new_move  = _Move(name, move_type, is_main, min_green)
        self.all_moves.append(new_move)
        self._sort_moves()

    def get_move_type(self, move_name):
        """
        This method return the type of the move
        """
        for move in self.all_moves:
            if move.name == move_name:
                return move.type
        return None

    def remove_move(self, move_name):
        """
        This method removes the move from the model
        """
        for move in self.all_moves:
            if move.name == move_name:
                self.all_moves.remove(move)
                return True
        return False

    def set_min_green(self, move_name, min_green):
        """
        This method set a new value of the minimum green of the move
        """
        for move in self.all_moves:
            if move.name == move_name:
                move.min_green = min_green
                return

    def set_main(self, move_name, new_state):
        """
        This method set new state for the move
        """
        for move in self.all_moves:
            if move.name == move_name:
                move.is_main = new_state
                return

    def get_all_moves_names(self):
        """
        This method return all the names of the moves in the model
        """
        return [m.name for m in self.all_moves]

    def get_all_moves_names_without_blinkers(self):
        """
        This method return all the names of the moves in the model
        """
        return [m.name for m in self.all_moves if not m.name.startswith("B")]

    def update_name(self, old_name, new_name):
        """
        This method change the name of the move
        """
        # Check if move name already exist
        if self._is_move_exist(new_name):
            raise DuplicateMoveError("המופע כבר קיים במערכת")

        for move in self.all_moves:
            if move.name == old_name:
                move.name = new_name

                # Update type depend on the name
                if move.name.startswith("k") and (move.type != MoveType.T and move.type != MoveType.TF):
                    self.set_type(move.name, MoveType.T)
                if move.name.startswith("p") and move.type != MoveType.P:
                    self.set_type(move.name, MoveType.P)
                if move.name.startswith("B") and (move.type != MoveType.BC and move.type != MoveType.B):
                    self.set_type(move.name, MoveType.B)

                # Sort the moves
                self._sort_moves()

    def set_type(self, move_name,  new_type):
        """
        This method change set new type for the move
        """
        for move in self.all_moves:
            if move.name == move_name:
                move.type = new_type
                return

    # ============================== Logic ============================== #
    def reset_move_model(self):
        """
        This method reset the data of the model
        """
        self.all_moves.clear()

    def _sort_moves(self):
        """
        This method sort the moves in the model
        """
        traffic_list    = [m for m in self.all_moves if m.name.startswith("k")]
        pedestrian_list = [m for m in self.all_moves if m.name.startswith("p")]
        blinker_list    = [m for m in self.all_moves if m.name.startswith("B")]

        traffic_list    = sorted(traffic_list,    key=lambda m: m.name)
        pedestrian_list = sorted(pedestrian_list, key=lambda m: m.name)
        blinker_list    = sorted(blinker_list,    key=lambda m: m.name)

        self.all_moves = traffic_list + pedestrian_list + blinker_list

    def _is_move_exist(self, move_name):
        """
        This method check if the move already exist in the model
        """
        for move in self.all_moves:
            if move.name == move_name:
                return True
        return False

    def is_empty(self):
        """
        This method check if the model has value
        :return: True if empty, False otherwise
        """
        if not self.all_moves:
            return True
        return False

    def get_data(self) -> list[dict]:
        """
        This method convert the data from the model to dictionary.
        """
        formatted_data = []

        for move in self.all_moves:
            img_dict = {
                "name": move.name,
                "type": move.type,
                "main": move.is_main,
                "min_green": move.min_green
            }
            formatted_data.append(img_dict)

        return formatted_data
