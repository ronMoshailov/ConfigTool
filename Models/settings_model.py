import copy
from copy import deepcopy
from datetime import datetime

from Models.base_model import BaseModel
from Modules.Services.exceptions import EmptyHistory

JUNCTION_NUMBER = 0
JUNCTION_NAME_DEFAULT = "Name"
VERSION_DEFAULT = "G5tf.7"
FIRST_EXT_DEFAULT = 0
PLANNING_DATE_DEFAULT = datetime.strptime('01.01.1000', '%d.%m.%Y')
UPDATE_DATE_DEFAULT = datetime.strptime('01.01.1000', '%d.%m.%Y')

class SettingsModel(BaseModel):
    def __init__(self):
        super().__init__()

        self.junction_num = JUNCTION_NUMBER
        self.junction_name = JUNCTION_NAME_DEFAULT
        self.version = VERSION_DEFAULT
        self.first_ext = FIRST_EXT_DEFAULT
        self.planning_date = PLANNING_DATE_DEFAULT
        self.update_date = UPDATE_DATE_DEFAULT
        self.history = []
        self.comments = []

    # ============================== CRUD ============================== #
    def set_values(self, junction_num=None, junction_name=None, version=None, first_ext=None, planning_date=None, update_date=None, history=None):
        self.junction_num  = junction_num  if junction_num  is not None else JUNCTION_NUMBER
        self.junction_name = junction_name if junction_name is not None else JUNCTION_NAME_DEFAULT
        self.version       = version       if version       is not None else VERSION_DEFAULT
        self.first_ext     = first_ext     if first_ext     is not None else FIRST_EXT_DEFAULT
        self.planning_date = planning_date if planning_date is not None else PLANNING_DATE_DEFAULT
        self.update_date   = update_date   if update_date   is not None else UPDATE_DATE_DEFAULT
        self.history       = history       if history       is not None else []


    def set_junction_number(self, junction_num:int) -> None:
        """
        Set the junction number
        """
        self.junction_num = junction_num

    def set_junction_name(self, junction_name:str) -> None:
        """
        Set the junction name
        """
        self.junction_name = junction_name

    def set_version(self, version: str) -> None:
        """
        Set the version of the app (Operating System)
        """
        self.version = version

    def set_first_ext(self, first_ext:int) -> None:
        """
        Set the first time extension
        """
        self.first_ext = first_ext

    def set_planning_date(self, new_date:datetime) -> None:
        """
        Set the planning date
        """
        self.planning_date = new_date

    def set_update_date(self, new_date:datetime) -> None:
        """
        Set the update date
        """
        self.update_date = new_date

    def push_to_history(self, date, programmer) -> None:
        """
        Push date and author to the history
        """
        self.history.append((date, programmer))

    def pop_from_history(self, date, programmer) -> None:
        """
        Pop out item from the history
        """
        for item in self.history:
            if item[0] == date and item[1] == programmer:
                self.history.remove(item)
                return

    def set_ai_comments(self, comments):
        self.comments = copy.deepcopy(comments)

    # ============================== Validation ============================== #
    def is_valid(self) -> None:
        if len(self.history) == 0:
            raise EmptyHistory("טבלת המתכנתים ריקה")

    # ============================== Logic ============================== #
    def reset_model(self) -> None:
        """
        Reset the data of the model
        """
        self.junction_num = JUNCTION_NUMBER
        self.junction_name = JUNCTION_NAME_DEFAULT
        self.version = VERSION_DEFAULT
        self.first_ext = FIRST_EXT_DEFAULT
        self.planning_date = PLANNING_DATE_DEFAULT
        self.update_date = UPDATE_DATE_DEFAULT
        self.history.clear()

    def get_data(self) -> dict:
        return {
            'junction_num': self.junction_num,
            'junction_name': self.junction_name,
            'version': self.version,
            'first_ext': self.first_ext,
            'planning_date': self.planning_date,
            'update_date': self.update_date,
            'history': copy.deepcopy(self.history),
            'comments': copy.deepcopy(self.comments)
        }

