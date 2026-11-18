import copy
from datetime import datetime

from Models.base_model import BaseModel

JUNCTION_NUMBER = 0
JUNCTION_NAME_DEFAULT = "Name"
VERSION_DEFAULT = "G5tf.7"
FIRST_EXT_DEFAULT = -1  # "0 (Default)"

class SettingsModel(BaseModel):
    def __init__(self):
        super().__init__()

        self.junction_num   = JUNCTION_NUMBER        # anlagenName
        self.junction_name  = JUNCTION_NAME_DEFAULT     # tk1Name
        self.version        = VERSION_DEFAULT           # version
        self.first_ext      = FIRST_EXT_DEFAULT         # 2
        self.planing_date   = datetime.strptime('01.01.1000', '%d.%m.%Y')
        self.update_date    = datetime.strptime('01.01.1000', '%d.%m.%Y')
        self.history        = []

    # ============================== CRUD ============================== #
    def set_junction_number(self, junction_num:int):
        """
        This method set the junction number
        """
        self.junction_num = junction_num

    def set_junction_name(self, junction_name:str):
        """
        This method set the junction name
        """
        self.junction_name = junction_name

    def set_version(self, version: str):
        """
        This method set the version of the app (Operating System)
        """
        self.version = version

    def set_first_ext(self, first_ext:int):
        """
        This method set the first time extension
        """
        self.first_ext = first_ext

    def push_to_history(self, date, author):
        """
        Push date and author to the history
        """
        self.history.append((date, author))

    def pop_from_history(self, date, author):
        """
        Pop out item from the history
        """
        for item in self.history:
            if item[0] == date and item[1] == author:
                self.history.remove(item)
                return

    # ============================== Logic ============================== #
    def reset_model(self):
        """
        This method reset the data of the model
        """
        self.junction_num = JUNCTION_NUMBER
        self.junction_name = JUNCTION_NAME_DEFAULT
        self.version = VERSION_DEFAULT
        self.first_ext = FIRST_EXT_DEFAULT
        self.history.clear()

    def is_empty(self):
        """
        This method check if the model has value
        :return: True if empty, False otherwise
        """
        if self.junction_num == JUNCTION_NUMBER or self.junction_name == JUNCTION_NAME_DEFAULT or self.first_ext == FIRST_EXT_DEFAULT:
            return True
        return False

    def get_data(self):
        return {
            'junction_num': self.junction_num,
            'junction_name': self.junction_name,
            'version': self.version,
            'first_ext': self.first_ext,
            'history': copy.deepcopy(self.history)
        }
