from datetime import datetime

from PyQt6.QtWidgets import QDialog, QPlainTextEdit, QVBoxLayout

from Controllers.base_controller import BaseController
from Modules.Services.create_code import get_settings_code_v2
from Modules.Services.exceptions import EmptyHistory


class SettingsController(BaseController):
    def __init__(self, view, model):
        super().__init__(view, model)

        # Set View Methods
        self.view.update_junction_number_method = self.update_junction_number
        self.view.update_junction_name_method   = self.update_junction_name
        self.view.update_version_method         = self.update_version
        self.view.update_first_cycle_ext_method = self.update_first_ext
        self.view.get_code_method               = self.get_code

        self.view.push_to_history_method        = self.push_to_history
        self.view.remove_from_history_method    = self.remove_from_history

        self.view.update_planning_date_method   = self.update_planning_date
        self.view.update_update_date_method     = self.update_update_date

    def show_view(self) -> None:
        self.view.show_view(self.get_model_data())

    # ============================== CRUD ============================== #
    def update_junction_number(self, text:str) -> None:
        """
        Update the junction number
        """
        self.model.set_junction_number(text)

    def update_junction_name(self, text:str) -> None:
        """
        Update the junction name
        """
        self.model.set_junction_name(text)

    def update_version(self, text:str) -> None:
        """
        Update the version of the app
        """
        self.model.set_version(text)

    def update_first_ext(self, text:str) -> None:
        """
        Update the first extension
        """
        self.model.set_first_ext(int(text))

    def push_to_history(self, date:str, author:str):
        """
        Add to the history and date and the author
        """
        try:
            date = datetime.strptime(date.strip(), "%d/%m/%Y").strftime("%d/%m/%Y")
            self.model.push_to_history(date, author)
            self.show_view()
        except ValueError:
            self.view.show_error("תאריך לא תקין")


    def remove_from_history(self, date, author):
        """
        Removes date and author from the history
        """
        self.model.pop_from_history(date, author)
        self.show_view()

    def update_planning_date(self, text) -> None:
        """
        Update the planning date

        :param text: Text that present the date
        """
        try:
            date = datetime.strptime(text.strip(), "%d.%m.%Y")
        except (ValueError, TypeError):
            # תאריך לא תקין: לא מעדכנים את המודל
            self.show_view()
            return
        self.model.set_planning_date(date)

    def update_update_date(self, text) -> None:
        """
        Update the update date

        :param text: Text that present the date
        """
        try:
            date = datetime.strptime(text.strip(), "%d.%m.%Y")
        except (ValueError, TypeError):
            # תאריך לא תקין: לא מעדכנים את המודל
            self.show_view()
            return
        self.model.set_update_date(date)

    # ============================== Validation ============================== #
    def is_locally_valid(self) -> bool:
        """
        This method check if the matrix has valid logic
        * if (x,y) has value so the method check if (y,x) has also value

        Used by Main Controller before writing to project
        """
        # Used by Main Controller
        try:
            self.model.is_valid()
            return True
        except EmptyHistory as e:
            self.show_error(str(e))
            return False

    # ============================== Logic ============================== #
    def add_json_data(self, json_data: dict, comments) -> None:
        """
        Update the model with the json data

        :param json_data: Dictionary with the data from the JSON
        :return:
        """
        self.model.set_junction_name(json_data['name'].strip())
        self.model.set_junction_number(int(json_data['number']))
        self.model.set_planning_date(datetime.strptime(json_data['planning_date'].strip(), "%d.%m.%Y"))
        self.model.set_update_date(datetime.strptime(json_data['last_update'].strip(), "%d.%m.%Y"))
        self.model.set_ai_comments(comments)

    def get_code(self):
        code = get_settings_code_v2(self.get_model_data())
        if isinstance(code, list):
            code = "".join(code)

        dialog = QDialog()
        dialog.setWindowTitle("קוד")
        dialog.resize(900, 650)

        text = QPlainTextEdit(code)
        text.setReadOnly(True)

        layout = QVBoxLayout(dialog)
        layout.addWidget(text)

        dialog.exec()