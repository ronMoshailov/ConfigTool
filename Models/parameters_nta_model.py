from Models.base_model import BaseModel
from Utilities.enums import ExtensionType
from Utilities.exceptions import IO24CardNotFound


class _ParamSet:
    def __init__(self, name: str = None, values: dict = None):
        self.name = name
        # self.type = type
        if values is None:
            values = {key: 0 for key in range(1, 33)}
        self.values = values

    def set_one_value(self, value):
        self.values = {key: value for key in self.values}

class ParametersNtaModel(BaseModel):
    def __init__(self):
        super().__init__()
        self.min_list = []
        self.max_list = []
        self.type_list = []

    # ============================== CRUD ============================== #
    def add_json_data(self, json_data: list[dict]):
        """
        Get the data from the json and fill the models with sets of parameters.
        Min, Max, Type, Gap, Cycle

        :param json_data:
        """
        for param_set in json_data:
            name = param_set["name"]

            # min set
            zero_set = _ParamSet(name)
            self.min_list.append(zero_set)

            # max set
            values = {}
            for key in param_set["values"]:
                if 1 <= key["plan"] <= 32:
                    values[key["plan"]] =  key["time"]

            max_set = _ParamSet(name, values)
            self.max_list.append(max_set)

            # type set
            type_set = _ParamSet(name)

            if param_set["type"] == ExtensionType.DURATION:
                type_set.set_one_value(0)
            elif param_set["type"] == ExtensionType.ABSOLUTE:
                type_set.set_one_value(1)
            elif param_set["type"] == ExtensionType.COMPLETION:
                type_set.set_one_value(2)

            self.type_list.append(type_set)

        print(1)
    # def add_io_card(self) -> None:
    #     """
    #     Add new io card to the model
    #     """
    #     io_card = _IoCard(len(self.io_list) + 1)
    #     self.io_list.append(io_card)
    #
    # def remove_io(self, card_num) -> None:
    #     """
    #     Removes io card from the model
    #
    #     :param card_num: Number of card to remove
    #     """
    #     is_removed = False
    #     io_to_remove = None
    #
    #     for card in self.io_list:
    #         if card.card_number == card_num and is_removed is False:
    #             io_to_remove = card
    #             is_removed = True
    #             continue
    #         if is_removed:
    #             card.card_number = card.card_number - 1
    #     self.io_list.remove(io_to_remove)
    #
    # def _get_card_by_number(self, card_num) -> _IoCard | None:
    #     """
    #     Find a card from the model that match the number card
    #
    #     :param card_num: Number of card to find
    #     """
    #     for card in self.io_list:
    #         if card.card_number == card_num:
    #             return card
    #     raise IO24CardNotFound(f"{card_num} לא נמצא")
    #
    # def update_channel(self, card_num, idx, value) -> None:
    #     """
    #     Update the value of a channel
    #
    #     :param card_num: Number of card to update
    #     :param idx: Number of index to update
    #     :param value: New value to update
    #     """
    #     card = self._get_card_by_number(card_num)
    #     channel = card.get_channel_by_number(idx)
    #     channel.name = value
    #
    # # ============================== Logic ============================== #
    # def rename_move(self, old_name:str, new_name:str):
    #     for io_card in self.io_list:
    #         for channel in io_card.all_channels:
    #             if channel.name == old_name:
    #                 channel.name.replace(old_name, new_name)
    #
    #
    # def reset_model(self):
    #     """
    #     This method removes all the data in the model
    #     """
    #     self.io_list.clear()
    #
    # def get_data(self) -> list[dict]:
    #     """
    #     This method convert the data from the model to dictionary.
    #     """
    #     formatted_data = []
    #
    #     for io in self.io_list:
    #         io_dict = {
    #             "card_number": io.card_number,
    #             "channels": []
    #         }
    #         for channel in io.all_channels:
    #             io_dict["channels"].append({
    #                 "name": channel.name,
    #                 "channel": channel.channel,
    #             })
    #
    #         formatted_data.append(io_dict)
    #
    #     return formatted_data
    #
    # def get_installed_channels(self):
    #     """
    #     This method convert the data from the model to dictionary.
    #     """
    #     # Used by main controller
    #     installed_channels = []
    #
    #     for io in self.io_list:
    #         for channel in io.all_channels:
    #             if channel.name == "":
    #                 continue
    #             installed_channels.append(channel.name)
    #
    #     return installed_channels
    #
    # # ============================== Logic ============================== #
