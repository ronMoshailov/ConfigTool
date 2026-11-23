from Models.base_model import BaseModel
from Modules.Constants.enums import TransitionState
from Modules.Services.exceptions import DuplicateMoveError, DuplicatePhueError


class _Transition:
    def __init__(self, move_name: str, state: TransitionState, duration: int):
        self.move_name = move_name
        self.state = state
        self.duration = duration

class _Phue:
    def __init__(self, move_out: str, move_in: str, length: int = 0, transitions: list[_Transition] = None):
        self.image_out = move_out
        self.image_in = move_in
        self.length = length

        if transitions is None:
            transitions = []
        self.transitions = transitions

    # ============================== CRUD ============================== #
    def add_new_transition(self, move: str = "-", state:TransitionState = TransitionState.OFF , duration: int = 0) -> None:
        """
        Create a new transition and append it to the transitions list
        """
        transition = _Transition(move, state, duration)
        self.transitions.append(transition)

    def _get_transition(self, move_name: str) -> _Transition | None:
        """
        Search and return the transition from the transitions list that match with the move_name
        """
        for t in self.transitions:
            if t.move_name == move_name:
                return t
        return None

    def update_duration(self, move_name: str, length: int) -> None:
        """
        Update the length of the transition
        """
        t = self._get_transition(move_name)
        if t is None:
            return
        t.duration = length

    def remove_transition(self, move_name: str) -> None:
        """
        Remove the transition from the transitions list
        """
        t = self._get_transition(move_name)
        if t is None:
            return
        self.transitions.remove(t)

    # ============================== Logic ============================== #
    def is_dash_exist(self) -> bool:
        """
        Check if "-" already exist as move name
        """
        for t in self.transitions:
            if t.move_name == "-":
                return True
        return False

    def swap_color(self, move_name):
        """
        Swap the state of the transition (ON <---> OFF)
        """
        t = self._get_transition(move_name)
        if t is None:
            return

        if t.state == TransitionState.OFF:
            t.state = TransitionState.ON
        else:
            t.state = TransitionState.OFF

    def set_color(self, move_name, state):
        t = self._get_transition(move_name)
        if t is None:
            return
        t.state = state

class PhueModel(BaseModel):
    def __init__(self):
        super().__init__()
        self.all_phue       = []
        # self.phue_paths     = []

    # ============================== CRUD ============================== #

    # ======== Phue ======== #
    def create_new_phue(self, image_out_arg, image_in_arg) -> None:
        """
        Create new phue in the model with default values
        """
        self._is_phue_exist(image_out_arg, image_in_arg)
        phue = _Phue(image_out_arg, image_in_arg)
        self.all_phue.append(phue)

    def get_phue(self, img_out, img_in) -> _Phue | None:
        """
        Search the phue that match with the img_out & img_in and return him
        """
        for phue in self.all_phue:
            if phue.image_out == img_out and phue.image_in == img_in:
                return phue
        return None

    def update_phue_len(self, img_out, img_in, length):
        """
        Set a new value for the phue length
        """
        phue = self.get_phue(img_out, img_in)
        if phue is None:
            return
        phue.length = length

    def remove_phue(self, img_out, img_in):
        """
        Remove phue from the model that match the img_out & img_in
        """
        phue = self.get_phue(img_out, img_in)
        self.all_phue.remove(phue)


    # ===== Transition ===== #
    def add_new_transition(self, img_out, img_in):
        """
        Add new transition to the model with default data
        """
        phue = self.get_phue(img_out, img_in)
        if phue is None:
            return
        if phue.is_dash_exist():
            return
        phue.add_new_transition()

    def update_transition_move(self, image_out, image_in, old_name, new_name):
        """
        Set a new value for the transition move
        """
        transition_to_change = None

        phue = self.get_phue(image_out, image_in)
        for t in phue.transitions:
            if t.move_name == old_name:
                if transition_to_change is None:
                    transition_to_change = t
            elif t.move_name == new_name:
                raise DuplicateMoveError("המופע כבר קיים במעבר")
        transition_to_change.move_name = new_name

    def update_duration(self, img_out: str, img_in: str, move_name: str, duration: int) -> None:
        """
        Set a new value for the duration
        """
        phue = self.get_phue(img_out, img_in)
        if phue is None:
            return
        phue.update_duration(move_name, duration)

    def swap_color(self, image_out, image_in, move_name):
        """
        Swap the value for the color
        """
        phue = self.get_phue(image_out, image_in)
        if phue is None:
            return
        phue.swap_color(move_name)

    def set_color(self, image_out: str, image_in: str, move_name: str, state: TransitionState):
        """
        Swap the value for the color
        """
        phue = self.get_phue(image_out, image_in)
        if phue is None:
            return
        phue.set_color(move_name, state)

    def remove_transition(self, img_out, img_in, move_name):
        """
        Removes a transition from the phue
        """
        phue = self.get_phue(img_out, img_in)
        if phue is None:
            return
        phue.remove_transition(move_name)

    # ============================== Logic ============================== #
    def rename_move(self, old_name, new_name):
        """
        Rename a move in all the model
        """
        for phue in self.all_phue:
            for transition in phue.transitions:
                if transition.move_name == old_name:
                    transition.move_name = new_name

    def remove_move(self, move_name):
        # Used By Main Controller
        """
        Remove all transitions that has the same 'move_name'
        """
        for phue in self.all_phue:
            for transition in phue.transitions:
                if transition.move_name == move_name:
                    phue.transitions.remove(transition)

    def get_data(self) -> list[dict]:
        """
        Convert the data from the model to dictionary.
        """
        formatted_data = []

        for phue in self.all_phue:
            phue_dict = {
                "image_out": phue.image_out,
                "image_in": phue.image_in,
                "length": phue.length,
                "transitions": []
            }
            for transition in phue.transitions:
                phue_dict["transitions"].append({
                    "move": transition.move_name,
                    "state": transition.state,
                    "duration": transition.duration
                })

            formatted_data.append(phue_dict)

        return formatted_data

    def reset_model(self):
        """
        Clear all the data in the model
        """
        self.all_phue.clear()
        # self.phue_paths.clear()

    # ============================== Validation ============================== #
    def _is_phue_exist(self, img_out, img_in) -> None:
        """
        Check if the phue already exist in the model and throw exception if not
        """
        phue = self.get_phue(img_out, img_in)
        if phue is None:
            return
        raise DuplicatePhueError("המעבר כבר קיים במערכת")

    # ============================== Debug ============================== #
    def add_transition_debug(self, img_out:str, img_in: str, move_name: str, state: TransitionState = TransitionState.OFF, duration: int  = 0) -> None:
        """
        Fast insert of data to the model
        Used for debugging
        """
        phue = self.get_phue(img_out, img_in)
        phue.add_new_transition(move_name, state, duration)

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #

    # def _get_phue(self, img_out, img_in):
    #     for phue in self.all_phue:
    #         if phue.image_out == img_out and phue.image_in == img_in:
    #             return phue
    #     raise Exception("מעבר לא נמצא, תקלה שלא הייתה אמורה להתרחש")

















    # ============================== CRUD ============================== #






        # return





    # ============================== Logic ============================== #


    # def is_names_valid(self):
    #     """
    #     This method check if the names contain "-"
    #     """
    #     for phue in self.all_phue:
    #         for transition in phue.transitions:
    #             if transition.move_name == "-":
    #                 return False
    #     return True

    # def is_empty(self):
    #     """
    #     This method check if the model has value
    #     :return: True if empty, False otherwise
    #     """
    #     # if not self.all_phue and not self.phue_paths:
    #     #     return True
    #     # return False
    #     pass


    # ============================== Validation ============================== #

    # ============================== Debug ============================== #

