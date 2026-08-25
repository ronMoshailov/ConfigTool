from Controllers.base_controller import BaseController
from Managers.load_data_manager import LoadDataManager
from Managers.path_manager import PathManager
from Managers.write_data_manager import WriteDataManager
from datetime import datetime

from Utilities.enums import Authority
from Utilities.variables import Var


class SettingsController(BaseController):
    def __init__(self, view, model):
        # Fields
        super().__init__()
        self.view           = view
        self.model          = model

        # Set View Methods
        self.view.update_junction_number_method = self.update_junction_number
        self.view.update_junction_name_method   = self.update_junction_name
        self.view.update_version_method         = self.update_version
        self.view.update_first_cycle_ext_method = self.update_first_ext
        self.view.push_to_history_method        = self.push_to_history
        self.view.remove_from_history_method    = self.remove_from_history
        self.view.get_date_method               = self.get_date


    def init_model(self):
        """
        This method initialize the settings model
        """
        anlagenName, tk1Name, version, first_time_ext, history = LoadDataManager.load_settings_data(PathManager.path_init_src)
        self.model.set(anlagenName, tk1Name, version, first_time_ext, history)

    def show_view(self):
        """
        This method show the view
        """
        self.view.show_view(self.model.junction_num, self.model.junction_name, self.model.version, self.model.first_ext, self.model.history)

    def hide_view(self):
        """
        This method hide the view
        """
        self.view.hide_view()

    # ============================== CRUD ============================== #
    def push_to_history(self, date, author):
        """
        This method add to the history and date and the author
        """
        self.model.push_to_history(date, author)
        self.show_view()

    def remove_from_history(self, date, author):
        """
        This method removes date and author from the history
        """
        self.model.pop_from_history(date, author)
        self.show_view()

    def update_junction_number(self, text):
        """
        This method update the junction number
        """
        self.model.set_junction_number(text)

    def update_junction_name(self, text):
        """
        This method update the junction name
        """
        self.model.set_junction_name(text)

    def update_version(self, text):
        """
        This method update the version of the app
        """
        self.model.set_version(text)

    def update_first_ext(self, text):
        """
        This method update the first extension
        """
        self.model.set_first_ext(text)

    # ============================== Logic ============================== #
    def reset(self):
        # Used By Main Controller
        """
        This method clear all the data in the model
        """
        self.model.reset_settings_model()

    def get_date(self):
        return datetime.now().strftime("%d/%m/%Y")

    # ============================== Write To File ============================== #
    def write_settings_to_project(self, path):
        """
        This method write the data from the model to the project
        """
        if Var.AUTHORITY == Authority.TEL_AVIV:
            code = WriteDataManager.get_moves_code_tk1_ta(path, self.model.to_dict())
            WriteDataManager.write_code(path, code)

        elif Var.AUTHORITY == Authority.JERUSALEM:
            code = WriteDataManager.get_settings_code_init_jerusalem(path, self.model.to_dict())
            WriteDataManager.write_code(path, code)

        elif Var.AUTHORITY == Authority.NETIVEI_ISRAEL_FALCON:
            code = WriteDataManager.get_settings_code_init_maatz_falcon(path, self.model.to_dict())
            WriteDataManager.write_code(path, code)



