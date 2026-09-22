from typing import List

from Controllers.base_controller import BaseController
from Managers.load_data_manager import LoadDataManager
from Managers.write_data_manager import WriteDataManager
from Utilities.exceptions import SkCountNameException
from Utilities.variables import Var


class SkController(BaseController):
    def __init__(self, view, model):
        # Fields
        super().__init__()
        self.view = view
        self.model = model
        self.all_moves = None

        # Controller Methods
        self.view.add_sk_card_method = self.add_sk_card
        self.view.remove_sk_method = self.remove_sk_card_card
        self.view.set_channel_method = self.set_channel
        self.view.change_color_method = self.change_color
        self.view.update_comment_method = self.update_comment
        self.view.update_name_method = self.update_name


    def init_model(self, path):
        sk_count = LoadDataManager.check_sk_count(path)
        for _ in range(sk_count):
            self.model.add_sk_card()

        all_cells = LoadDataManager.load_sk_data(path)
        for card_number, move_name, color, channel, is_commented in all_cells:
            self.set_channel(card_number, move_name, color, channel, is_commented)

    def show_view(self, all_moves=None):
        if all_moves is not None:
            self.all_moves  = all_moves
        formatted_data  = self._convert_model_data()
        self.view.show_view(formatted_data, self.all_moves)

    def hide_view(self):
        self.view.hide_view()

    # ============================== CRUD ============================== #
    def add_sk_card(self):
        """
        This method add new sk card to the model
        """
        self.model.add_sk_card()
        if Var.IS_INITIALIZED:
            self.show_view()

    def set_channel(self, card_number, move_name, color, channel, is_commented):
        self.model.set_channel(card_number, move_name, color, channel, is_commented)

    def remove_sk_card_card(self, card_num):
        """
        This method remove sk card from the model
        """
        self.model.remove_sk(card_num)
        print("sk removed")
        self.show_view()

    def rename_move(self, old_name, new_name):
        # Used By Main Controller
        """
        This method rename a move from all the sk cards in the model
        """
        self.model.rename_move(old_name, new_name)

    def remove_move(self, move_name):
        # Used By Main Controller
        """
        This method set a removed move as comment
        """
        self.model.remove_move(move_name)

    # ============================== Logic ============================== #
    def reset(self):
        # Used By Main Controller
        """
        This method clear all the data in the model
        """
        self.model.reset_sk_model()

    def _convert_model_data(self) -> list[dict]:
        """
        This method convert the data from the model to dictionary.
        """
        formatted_data = []

        for card in self.model.sk_list:
            card_dict = {
                "card_number": card.card_number,
                "channels": []
            }
            for ch in card.all_channels:
                card_dict["channels"].append({
                    "channel": ch.channel,
                    "name": ch.name,
                    "color": ch.color,
                    "is_comment": ch.is_comment
                })
            formatted_data.append(card_dict)

        return formatted_data

    def update_comment(self, card_number, row_num):
        """
        This method manages the change of the color of the channel
        """
        card = self.model.get_sk_card(card_number)
        all_channels = card.get_all_channels()

        all_channels[row_num].is_comment = not all_channels[row_num].is_comment
        self.show_view()

    def change_color(self, card_number, row_num, col_num):
        """
        This method manages the change of the color of the channel
        """
        if col_num != 2:
            return

        card = self.model.get_sk_card(card_number)
        all_channels = card.get_all_channels()

        move_name = all_channels[row_num].name
        color_txt = all_channels[row_num].color

        if move_name == "":
            return

        nxt_color = "error"
        if move_name.startswith("k"):
            nxt_color = {"hwRed200": "hwAmber200", "hwAmber200": "hwGreen200", "hwGreen200": "hwRed200",
                         "": "hwRed200"}.get(color_txt, "hwRed200")
        elif move_name.startswith("p"):
            nxt_color = {"hwRed200": "hwGreen200", "hwGreen200": "hwRed200", "": "hwRed200"}.get(color_txt,
                                                                                                 "hwRed200")
        elif move_name.startswith("B"):
            nxt_color = "hwAmber200"

        all_channels[row_num].color = nxt_color

        self.show_view()

    def update_name(self, card_number, row_num, text):
        card = self.model.get_sk_card(card_number)
        all_channels = card.get_all_channels()

        if text == "-":
            all_channels[row_num].name = ""
            all_channels[row_num].color = ""
            all_channels[row_num].is_comment = False
        else:
            # name
            all_channels[row_num].name = text
            # color
            if text.startswith("k") or text.startswith("p"):
                all_channels[row_num].color = "hwRed200"
            elif text.startswith("B"):
                all_channels[row_num].color = "hwAmber200"
            else:
                raise Exception("Invalid color")


        self.show_view()

    def is_valid(self):
        try:
            return self.model.is_valid()
        except SkCountNameException as e:
            self.view.show_error(str(e))
            return False
            #
        # return self.model._is_names_valid() and self._is_color_valid()

    # def _is_names_valid(self):
    #     """
    #     This method check if names has exactly the count instances he needs.
    #     """
    #     dict_count = {}
    #
    #     for sk_card in self.model.sk_list:
    #         all_channels = sk_card.get_all_channels()
    #         for channel in all_channels:
    #             move_name = channel.name
    #             if move_name != "":
    #                 if move_name in dict_count:
    #                     dict_count[move_name] += 1
    #                 else:
    #                     dict_count[move_name] = 1
    #
    #     for key, val in dict_count.items():
    #         if key.startswith("k"):
    #             if val != 3:
    #                 self.view.show_error(f"המופע {key} מופיע {val} פעמים")
    #                 return False
    #         elif key.startswith("p"):
    #             if val != 2:
    #                 self.view.show_error(f"המופע {key} מופיע {val} פעמים")
    #                 return False
    #         elif key.startswith("B"):
    #             if val != 1:
    #                 self.view.show_error(f"המופע {key} מופיע {val} פעמים")
    #                 return False
    #     return True

    # def _is_color_valid(self):
    #     """
    #     This method check if color has exactly the count instances he needs (Traffics - 3, Pedestrians-2, Blinkers - 1).
    #     """
    #     dict_count = {}
    #
    #     for sk_card in self.model.sk_list:
    #         all_channels = sk_card.get_all_channels()
    #         for channel in all_channels:
    #             move_name = channel.name
    #             move_color = channel.color
    #
    #             if move_name != "":
    #                 if move_name in dict_count:
    #                     if move_color in dict_count[move_name]:
    #                         self.view.show_error(f"המופע {move_name} בעל מספר שגוי של הצבע ה-{self._color_name_to_icon(move_color)}")
    #                         return False
    #                     dict_count[move_name].append(move_color)
    #                 else:
    #                     dict_count[move_name] = []
    #                     dict_count[move_name].append(move_color)
    #     return True


    # ============================== Write To File ============================== #
    def write_to_file(self, path):
        code = WriteDataManager.create_sk_init_code(path, self.model.sk_list)
        WriteDataManager.write_code(path, code)

