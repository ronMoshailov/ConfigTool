from PyQt6.QtWidgets import QDialog, QPlainTextEdit, QVBoxLayout

from Controllers.base_controller import BaseController
from Modules.Constants.enums import TrafficColor
from Modules.Services.create_code import get_old_sk_code
from Modules.Services.exceptions import SkCountNameException, SkCardNotFound, SkCountColorException


class SkController(BaseController):
    def __init__(self, view, model):
        super().__init__(view, model)

        # Set View Methods
        self.view.add_sk_card_method = self.add_sk_card
        self.view.remove_sk_method = self.remove_sk
        self.view.update_name_method = self.update_name
        self.view.update_color_method = self.update_color
        self.view.update_comment_method = self.update_comment
        self.view.auto_sort_method = self.auto_sort
        self.view.get_code_method = self.get_code

        # Controller Methods
        self.get_all_moves_name_method = None

    def show_view(self) -> None:
        self.view.show_view(self.get_model_data(), self.get_all_moves_name_method())

    # ============================== CRUD ============================== #
    def add_sk_card(self) -> None:
        """
        This method add new sk card to the model
        """
        self.model.add_sk_card()
        self.show_view()

    def remove_sk(self, card_num: int) -> None:
        """
        This method remove sk card from the model

        :param card_num: number card to remove
        """
        self.model.remove_sk(card_num)
        self.show_view()

    def update_name(self, card_number: int, idx: int, text: str, is_auto: bool):
        """
        This method manages the change of the name of the channel

        :param card_number:
        :param idx:
        :param text:
        :return:
        """
        try:
            if is_auto:
                self.model.auto_update_name(card_number, idx + 1, text)

            else:
                self.model.update_name(card_number, idx + 1, text)
        except SkCardNotFound as e:
            self.view.show_error(str(e))
        self.show_view()

    def update_color(self, card_number: int, row_num: int, col_num: int) -> None:
        """
        This method manages the change of the color of the channel
        """
        if col_num != 2:
            return
        try:
            self.model.update_color(card_number, row_num)
        except SkCardNotFound as e:
            self.view.show_error(str(e))
        self.show_view()

    def update_comment(self, card_number: int, row_num: int) -> None:
        """
        This method manages the change of the color of the channel
        """
        # try:
        #     self.model.update_comment(card_number, row_num)
        # except SkCardNotFound as e:
        #     self.view.show_error(str(e))
        # self.show_view()
        pass

    # ============================== Logic ============================== #
    def auto_sort(self):
        self.model.auto_sort(self.get_all_moves_name_method())
        self.show_view()

    def get_code(self):
        initialize_code, code = get_old_sk_code(self.get_model_data())

        if isinstance(code, list):
            code = "".join(code)
        if isinstance(initialize_code, list):
            initialize_code = "".join(initialize_code)

        code = initialize_code + "\n\n\n\n" + code
        dialog = QDialog()
        dialog.setWindowTitle("קוד")
        dialog.resize(900, 650)

        text = QPlainTextEdit(code)
        text.setReadOnly(True)

        layout = QVBoxLayout(dialog)
        layout.addWidget(text)

        dialog.exec()

    # ============================== Validation ============================== #
    def is_locally_valid(self) -> bool:
        try:
            return self.model.is_valid()
        except (SkCountNameException, SkCountColorException, SkCardNotFound) as e:
            self.view.show_error(str(e))
            return False

    # ============================== Debug ============================== #
    def add_sk_card_debug(self):
        self.model.add_sk_card()
        print("New sk card is added")

    def set_channel_debug(self, card_number: int, channel: int, move_name: str, color: TrafficColor, is_commented: bool) -> None:
        """
        This method sets values directly to the model.
        Used for debugging.

        :param card_number: Card number
        :param channel: channel number
        :param move_name: Move name
        :param color: color of the channel
        :param is_commented: comment state
        """
        self.model.set_channel_debug(card_number, channel, move_name, color, is_commented)
        print(f"New sk cell was update. card: {card_number} in channel {channel} for the move {move_name} with the color {color.name}")

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #




    # def init_model(self, path):
    #     sk_count = LoadDataManager.check_sk_count(path)
    #     for _ in range(sk_count):
    #         self.model.add_sk_card()
    #
    #     all_cells = LoadDataManager.load_sk_data(path)
    #     for card_number, move_name, color, channel, is_commented in all_cells:
    #         self.set_channel(card_number, move_name, color, channel, is_commented)


            #
        # return self.model._is_names_valid() and self._is_color_valid()
