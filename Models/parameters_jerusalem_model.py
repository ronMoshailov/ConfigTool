from typing import Any

from Models.base_model import BaseModel
from Utilities.enums import ExtensionType
from Utilities.exceptions import IO24CardNotFound

class SetParameters:
    def __init__(self, name: str, param_type: str, values:dict[str, int] = None):
        self.name = name
        self.param_type = param_type
        if values is None:
            self.values = {}
        else:
            self.values = values

class ParametersJerusalemModel(BaseModel):
    def __init__(self):
        super().__init__()

        self.parameters = []
        self.programs = None
    # ============================== CRUD ============================== #
    def add_json_data(self, json_data: list[dict]):
        """
        Get the data from the json and fill the models with sets of parameters.
        Min, Max, Type, Gap, Cycle
        """
        for data in json_data:
            name = data["name"]
            category = data["type"]
            values = data["values"]
            if self.programs is None:
                self.programs = []
                for key, value in values.items():
                    self.programs.append(str(key))
            self.parameters.append(SetParameters(name, category, values))

        # for param_set in json_data:
        #     self._add_min_set(param_set["name"])
        #     self._add_max_set(param_set["name"], param_set["values"], param_set["type"])
        #     self._add_type_set(param_set["name"], param_set["type"])

    # def _add_min_set(self, name: str):
    #     zero_set = _ParamSet(name)
    #     self.min_list.append(zero_set)
    #
    # def _add_max_set(self, name: str, param_values: list, param_type: ExtensionType):
    #     values = {}
    #     for key in param_values:
    #         if 1 <= key <= 32:
    #             values[key] = key["time"]
    #
    #     max_set = _ParamSet(name, values)
    #     self.max_list.append(max_set)
    #
    # def _add_type_set(self, name: str, param_type: ExtensionType):
    #     type_set = _ParamSet(name)
    #
    #     if param_type == ExtensionType.DURATION:
    #         type_set.set_one_value(0)
    #     elif param_type == ExtensionType.ABSOLUTE:
    #         type_set.set_one_value(1)
    #     elif param_type == ExtensionType.COMPLETION:
    #         type_set.set_one_value(2)
    #
    #     self.type_list.append(type_set)
    #
    # def remove_set(self, group_name: str, name: str) -> None:
    #     for param_set in self.min_list:
    #         if param_set.name == name:
    #             self.min_list.remove(param_set)
    #             break
    #
    #     for param_set in self.max_list:
    #         if param_set.name == name:
    #             self.max_list.remove(param_set)
    #             break
    #
    #     for param_set in self.type_list:
    #         if param_set.name == name:
    #             self.type_list.remove(param_set)
    #             break
    #
    # def add_set(self):
    #     self.min_list.append(_ParamSet("new"))
    #     self.max_list.append(_ParamSet("new"))
    #     self.type_list.append(_ParamSet("new"))
    #
    # def update_param(self, value: str, group_name:str, name: str, row: int) -> None:
    #     if group_name == "min":
    #         for param_set in self.min_list:
    #             if param_set.name == name:
    #                 param_set.values[row] = value
    #                 return
    #
    #     if group_name == "max":
    #         for param_set in self.max_list:
    #             if param_set.name == name:
    #                 param_set.values[row] = value
    #                 return
    #
    #     if group_name == "type":
    #         for param_set in self.type_list:
    #             if param_set.name == name:
    #                 param_set.values[row] = value
    #                 return
    #
    # def update_set(self, group_name: str, name: str, combo_value: str):
    #     if group_name == "min":
    #         for param_set in self.min_list:
    #             if param_set.name == name:
    #                 param_set.set_one_value(int(combo_value))
    #                 return
    #
    #     if group_name == "max":
    #         for param_set in self.max_list:
    #             if param_set.name == name:
    #                 param_set.set_one_value(int(combo_value))
    #                 return
    #
    #     if group_name == "type":
    #         for param_set in self.type_list:
    #             if param_set.name == name:
    #                 param_set.set_one_value(int(combo_value))
    #                 return

    def reset_model(self):
        """
        This method clear all the data in the model
        """
        self.parameters.clear()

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
    # def get_data(self) -> dict[Any, Any]:
    #     """
    #     Convert the data from the model to dictionary.
    #     """
    #     formatted_data = {}
    #
    #     formatted_data["min"] = []
    #     formatted_data["max"] = []
    #     formatted_data["type"] = []
    #
    #     for set_data in self.min_list:
    #         data_dict = {"name": set_data.name, "values": set_data.values.copy()}
    #         formatted_data["min"].append(data_dict)
    #
    #     for set_data in self.max_list:
    #         data_dict = {"name": set_data.name, "values": set_data.values.copy()}
    #         formatted_data["max"].append(data_dict)
    #
    #     for set_data in self.type_list:
    #         data_dict = {"name": set_data.name, "values": set_data.values.copy()}
    #         formatted_data["type"].append(data_dict)
    #
    #     return formatted_data
