from Utilities.exceptions import DuplicateMoveError, DuplicatePhueError


class _Transition:
    def __init__(self, move_name, state, duration):
        self.move_name      = move_name
        self.state          = state
        self.duration       = duration

class _Phue:
    def __init__(self, move_out: str, move_in: str, length: int, transitions: list = None):
        self.image_out      = move_out
        self.image_in       = move_in
        self.length         = length
        if transitions is None:
            transitions = []
        self.transitions = transitions

    def is_dash_exist(self):
        for t in self.transitions:
            if t.move_name == "-":
                return True
        return False
class PhueModel:
    def __init__(self):
        self.all_phue       = []
        # self.phue_paths     = []

    # ============================== CRUD ============================== #
    def create_new_phue(self, image_out_arg, image_in_arg, length = 0, transitions = None):
        """
        This method create new phue in the model with length of 0 and empty transitions
        """
        for phue in self.all_phue:
            img_out = phue.image_out
            img_in = phue.image_in
            if img_out == image_out_arg and img_in == image_in_arg:
                raise DuplicatePhueError("המעבר כבר קיים במערכת")
        if transitions is None:
            transitions = []
        phue = _Phue(image_out_arg, image_in_arg, length, transitions)
        self.all_phue.append(phue)
        return True

    def create_new_transition(self, move, state, duration):
        """
        This method create a new transition
        """
        transition = _Transition(move, state, duration)
        return transition

    def add_transition(self, img_out, img_in):
        """
        This method add a new transition to the model with default data
        """
        phue = self._get_phue(img_out, img_in)
        if phue.is_dash_exist():
            return
        t = self.create_new_transition("-", "TurnOff", 0)
        phue.transitions.append(t)

    def remove_move(self, move_name):
        # Used By Main Controller
        """
        This method remove all transitions that has the same 'move_name'
        """
        for phue in self.all_phue:
            for transition in phue.transitions:
                if transition.move_name == move_name:
                    phue.transitions.remove(transition)

    def remove_phue(self, img_out, img_in):
        """
        This method remove phue from the model
        """
        for phue in self.all_phue:
            if phue.image_out == img_out and phue.image_in == img_in:
                self.all_phue.remove(phue)
                return

    def remove_transition(self, img_out, img_in, move_name):
        """
        This method removes a transition from the phue
        """
        for phue in self.all_phue:
            if phue.image_out == img_out and phue.image_in == img_in:
                for t in phue.transitions:
                    if t.move_name == move_name:
                        phue.transitions.remove(t)
                        return

    def set_transition_move(self, image_out, image_in, old_name, new_name):
        """
        This method set a new value for the transition move
        """
        transition_to_change = None

        phue = self._get_phue(image_out, image_in)
        for t in phue.transitions:
            if t.move_name == old_name:
                if transition_to_change is None:
                    transition_to_change = t
            elif t.move_name == new_name:
                raise DuplicateMoveError("המופע כבר קיים במעבר")
        transition_to_change.move_name = new_name
        return

    def set_duration(self, img_out, img_in, move_name, duration):
        """
        This method set a new value for the duration
        """
        for phue in self.all_phue:
            if phue.image_out == img_out and phue.image_in == img_in:
                for t in phue.transitions:
                    if t.move_name == move_name:
                        t.duration = duration

    def swap_move_color(self, image_out, image_in, move_name):
        """
        This method swap the value for the color
        """
        for phue in self.all_phue:
            if phue.image_out == image_out and phue.image_in == image_in:
                for t in phue.transitions:
                    if t.move_name == move_name:
                        if t.state == "TurnOn":
                            t.state = "TurnOff"
                        else:
                            t.state = "TurnOn"
                        return

    def set_phue_len(self, img_out, img_in, length):
        """
        This method set a new value for the phue length
        """
        for phue in self.all_phue:
            if phue.image_out == img_out and phue.image_in == img_in:
                phue.length = length
                return

    def _get_phue(self, img_out, img_in):
        for phue in self.all_phue:
            if phue.image_out == img_out and phue.image_in == img_in:
                return phue
        raise Exception("מעבר לא נמצא, תקלה שלא הייתה אמורה להתרחש")

    # ============================== Logic ============================== #
    def reset_phue_model(self):
        """
        This method clear all the data in the model
        """
        self.all_phue.clear()
        # self.phue_paths.clear()

    def rename_move(self, old_name, new_name):
        """
        This method rename a move in all the cells
        """
        for phue in self.all_phue:
            for transition in phue.transitions:
                if transition.move_name == old_name:
                    transition.move_name = new_name

    def is_names_valid(self):
        """
        This method check if the names contain "-"
        """
        for phue in self.all_phue:
            for transition in phue.transitions:
                if transition.move_name == "-":
                    return False
        return True

    def is_empty(self):
        """
        This method check if the model has value
        :return: True if empty, False otherwise
        """
        # if not self.all_phue and not self.phue_paths:
        #     return True
        # return False
        pass

    def get_data(self) -> list[dict]:
        """
        This method convert the data from the model to dictionary.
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

    # ============================== Debug ============================== #
    def add_transition_debug(self, img_out, img_in, move_name):
        phue = self._get_phue(img_out, img_in)
        t = self.create_new_transition(move_name, "TurnOff", 0)
        phue.transitions.append(t)

