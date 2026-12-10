from Models.base_model import BaseModel
from Modules.Constants.enums import MoveType
from Modules.Services.exceptions import DuplicateMoveError, InvalidMoveName, MoveNotFound


class _Move:
    def __init__(self, name: str, move_type: MoveType, is_main: bool, min_green: int, min_red: int = 0):
        self.name       = name
        self.type       = move_type
        self.is_main    = is_main
        self.min_green  = min_green
        self.min_red    = min_red

class MoveModel(BaseModel):
    def __init__(self):
        super().__init__()
        self.all_moves = []

    # ============================== CRUD ============================== #
    def add_move(self, name: str, move_type: MoveType, is_main: bool, min_green: int = 0) -> None:
        """
        This method add new move to the model
        """
        self._is_move_exist(name)
        new_move  = _Move(name, move_type, is_main, min_green)
        self.all_moves.append(new_move)
        self._sort_moves()

    def get_all_moves_names(self) -> list[str]:
        """
        This method return all the names of the moves in the model
        """
        return [m.name for m in self.all_moves]

    def get_all_moves_names_without_blinkers(self) -> list[str]:
        """
        This method return all the names of the moves in the model
        """
        return [m.name for m in self.all_moves if not m.name.startswith("B")]

    def get_all_traffic_flashing_moves_names(self) -> list[str]:
        """
        This method return all the names of the moves in the model that is traffic flashing
        """
        return [m.name for m in self.all_moves if m.type == MoveType.TF]

    def _get_move_by_name(self, name) -> _Move:
        """
        This method search for move by move name
        """
        for move in self.all_moves:
            if move.name == name:
                return move
        raise MoveNotFound("המופע לא נמצא במודל")

    def set_name(self, old_name, new_name) -> None:
        """
        This method change the name of the move
        """
        self._validate_move_prefix(new_name)
        self._is_move_exist(new_name)

        move = self._get_move_by_name(old_name)
        move.name = new_name

        # # Update type depend on the name
        # if move.name.startswith("k") and (move.type != MoveType.T and move.type != MoveType.TF):
        #     self.set_type(move.name, MoveType.T)
        # if move.name.startswith("p") and move.type != MoveType.P:
        #     self.set_type(move.name, MoveType.P)
        # if move.name.startswith("B") and (move.type != MoveType.BC and move.type != MoveType.B):
        #     self.set_type(move.name, MoveType.B)

        # Sort the moves
        self._sort_moves()

    def set_min_green(self, move_name, min_green) -> None:
        """
        This method set a new value of the minimum green of the move
        """
        move = self._get_move_by_name(move_name)
        move.min_green = min_green

    def set_main(self, move_name, new_state) -> None:
        """
        This method set new state for the move
        """
        move = self._get_move_by_name(move_name)
        move.is_main = new_state

    def set_type(self, move_name,  new_type) -> None:
        """
        This method change set new type for the move
        """
        move = self._get_move_by_name(move_name)
        move.type = new_type

    def remove_move(self, move_name)  -> bool:
        """
        This method removes the move from the model
        """
        move = self._get_move_by_name(move_name)
        if move is None:
            return False
        self.all_moves.remove(move)
        return True

    # ============================== Logic ============================== #
    def reset_model(self) -> None:
        """
        This method reset the data of the model
        """
        self.all_moves.clear()

    def _sort_moves(self) -> None:
        """
        This method sort the moves in the model so first all be the traffic move, then pedestrian, then blinker.
        """
        traffic_list    = [m for m in self.all_moves if m.name.startswith("k")]
        pedestrian_list = [m for m in self.all_moves if m.name.startswith("p")]
        blinker_list    = [m for m in self.all_moves if m.name.startswith("B")]

        traffic_list    = sorted(traffic_list,    key=lambda m: m.name)
        pedestrian_list = sorted(pedestrian_list, key=lambda m: m.name)
        blinker_list    = sorted(blinker_list,    key=lambda m: m.name)

        self.all_moves = traffic_list + pedestrian_list + blinker_list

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
                "min_green": move.min_green,
                "min_red": move.min_red
            }
            formatted_data.append(img_dict)

        return formatted_data

    @staticmethod
    def fix_name(move_name:str, move_type:MoveType) -> str:
        if move_type == MoveType.T or move_type == MoveType.TF:
            return f"k{move_name}"
        elif move_type == MoveType.P:
            return f"p{move_name}"
        elif (move_type == MoveType.B or move_type == MoveType.BC) and not move_name.endswith("P"):
            return move_name
        elif (move_type == MoveType.B or move_type == MoveType.BC) and move_name.endswith("P"):
            return f"B{move_name}"
        else:
            print(f"There is no type for the move. [{move_name}]")
            return move_name

    def fix_min_green(self):
        for move in self.all_moves:
            time = move.min_green

            if move.type == MoveType.TF:
                time -= 3

            if not move.is_main:
                if (move.type == MoveType.TF or move.type == MoveType.T) and time > 5:
                    time = 5

            if move.type == MoveType.P and time < 6:
                time = 6

            if move.type == MoveType.B and move.type == MoveType.BC:
                time = 0

            move.min_green = time
    # ============================== Validation ============================== #
    def _is_move_exist(self, move_name) -> None:
        """
        This method check if the move already exist in the model
        """
        for move in self.all_moves:
            if move.name == move_name:
                raise DuplicateMoveError("המופע כבר קיים במערכת")

    def _validate_move_prefix(self, new_name) -> None:
        # Check if start with k/p/B
        if not (new_name.startswith("k") or new_name.startswith("p") or new_name.startswith("B")):
            error_str = "מופע חייב להתחיל עם k/p/B"
            raise InvalidMoveName(error_str)

    # ============================== Debug ============================== #
    def is_empty(self) -> bool:
        """
        This method check if the model has value
        :return: True if empty, False otherwise
        """
        if not self.all_moves:
            return True
        return False

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #

    @staticmethod
    def normalize_xml_name(raw: str) -> str:
        """'5' -> 'k5', 'A' -> 'pA', 'B1' -> 'B1'"""
        if raw.isdigit():
            return f"k{raw}"
        if raw.startswith("B"):
            return raw
        if raw[0].isascii() and raw[0].isalpha():
            return f"p{raw}"
        raise InvalidMoveName(raw)



















    # def get_move_type(self, move_name):
    #     """
    #     This method return the type of the move
    #     """
    #     for move in self.all_moves:
    #         if move.name == move_name:
    #             return move.type
    #     return None








    # ============================== Logic ============================== #







