from Models.base_model import BaseModel
from Utilities.enums import Authority
from Utilities.variables import Var

JUNCTION_NUM_TA_DEFAULT             = "Tel-Aviv Junc. 000 (Default)"
JUNCTION_NUM_MAATZ_FALCON_DEFAULT   = "Netivei-Israel Junc.0000 (Default)"
JUNCTION_NUM_JERUSALEM_DEFAULT      = "Jerusalem Junc. 000 (Default)"
JUNCTION_NAME_DEFAULT               = "HaShalomn / HaTayasim (Default)"
VERSION_DEFAULT                     = "G5tf.7 (Default)"
FIRST_EXT_DEFAULT                   = "0 (Default)"

class SettingsModel(BaseModel):
    def __init__(self):
        super().__init__()
        self.junction_num   = JUNCTION_NUM_TA_DEFAULT      # anlagenName
        self.junction_name  = JUNCTION_NAME_DEFAULT     # tk1Name
        self.version        = VERSION_DEFAULT           # version
        self.first_ext      = FIRST_EXT_DEFAULT         # 2
        self.history        = []

    # ============================== CRUD ============================== #
    def set(self, junction_num, junction_name, version, first_ext, history):
        """
        This method set the data of the model
        """
        self.junction_num   = junction_num
        self.junction_name  = junction_name
        self.version        = version
        self.first_ext      = first_ext
        self.history        = history

    def push_to_history(self, date, author):
        """
        This method add date and author to the history
        """
        self.history.append((date, author))

    def pop_from_history(self, date, author):
        """
        This method pop out item from the history
        """
        for item in self.history:
            if item[0] == date and item[1] == author:
                self.history.remove(item)
                return

    def set_junction_number(self, junction_num):
        """
        This method set the junction number
        """
        self.junction_num = junction_num

    def set_junction_name(self, junction_name):
        """
        This method set the junction name
        """
        self.junction_name = junction_name

    def set_version(self, version):
        """
        This method set the version of the app (Operating System)
        """
        self.version = version

    def set_first_ext(self, first_ext):
        """
        This method set the first time extension
        """
        self.first_ext = first_ext

    # ============================== Logic ============================== #
    def reset_model(self):
        """
        This method reset the data of the model
        """
        if Var.AUTHORITY == Authority.TEL_AVIV:
            self.junction_num = JUNCTION_NUM_TA_DEFAULT
        elif Var.AUTHORITY == Authority.JERUSALEM:
            self.junction_num  = JUNCTION_NUM_JERUSALEM_DEFAULT
        elif Var.AUTHORITY == Authority.NETIVEI_ISRAEL_FALCON:
            self.junction_num   = JUNCTION_NUM_MAATZ_FALCON_DEFAULT

        self.junction_name  = JUNCTION_NAME_DEFAULT
        self.version        = VERSION_DEFAULT
        self.first_ext      = FIRST_EXT_DEFAULT
        self.history.clear()

    def is_empty(self):
        """
        This method check if the model has value
        :return: True if empty, False otherwise
        """
        if (self.junction_num == JUNCTION_NUM_TA_DEFAULT or self.junction_num == JUNCTION_NUM_MAATZ_FALCON_DEFAULT or self.junction_num == JUNCTION_NUM_JERUSALEM_DEFAULT) and self.junction_name == JUNCTION_NAME_DEFAULT and self.version == VERSION_DEFAULT and self.first_ext == "" and self.history == []:
            return True
        return False

    def get_data(self):
        return {
            'junction_num': self.junction_num,
            'junction_name': self.junction_name,
            'version': self.version,
            'first_ext': self.first_ext,
            'history': self.history
        }

    def rename_move(self, old_name:str, new_name:str):
        pass

    def remove_move(self, new_move_name):
        pass
