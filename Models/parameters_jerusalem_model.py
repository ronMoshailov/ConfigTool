import copy
import re
from enum import Enum
from typing import Any

from Models.base_model import BaseModel
from Modules.Services.exceptions import PlanAlreadyExist

# class ParameterType(Enum):
#     constant = "constant"
#     min = "min"
#     max = "max"
#     NONE = None

CONSTANT_OPTIONS = ["DesignVer", "ParmVer", "CycleTime", "GreWavOffset", "Struct"]
CONSTANT_COMMENT = {"DesignVer": "Dver", "ParmVer": "ver", "CycleTime": "cyc", "GreWavOffset": "gw", "Struct": "str"}
PREFIX_COMMENT = {"Ex_": "e", "Dm_": "d", "Ped_": "TP"}

GT_PATTERN = re.compile(r"^GT_(?:Min|Max)_(.+)_(?:Duration|Absolute)$")

class SetParameters:
    def __init__(self, name: str, values:dict[str, int] = None, comment: str = ""):
        self.name = name
        if values is None:
            self.values = {}
        else:
            self.values = values
        # self.param_type = param_type
        self.comment = comment

class ParametersJerusalemModel(BaseModel):
    CONSTANT_ORDER = ["DesignVer", "ParmVer", "CycleTime", "GreWavOffset", "Struct"]

    def __init__(self):
        super().__init__()
        self.parameters = []

    # ============================== CRUD ============================== #
    def add_json_data(self, json_data: list[dict], set_stage_min_max_method):
        """
        Get the data from the json and fill the models with sets of parameters.
        Min, Max, Type, Gap, Cycle
        """

        GT_PATTERN = re.compile(r"^GT_(?:Min|Max)_(.+)_(?:Duration|Absolute)$")

        def get_comment(name: str) -> str:
            # 1. constants
            if name in CONSTANT_COMMENT:
                return CONSTANT_COMMENT[name]

            # 2. Ex_ / Dm_ / Ped_
            for prefix, short in PREFIX_COMMENT.items():
                if name.startswith(prefix):
                    return short + name[len(prefix):]

            # 3. GT_Min / GT_Max
            match = GT_PATTERN.match(name)
            return match.group(1) if match else ""

        for data in json_data:
            name = data["name"]
            values = data["values"]
            comment = get_comment(name)

            self.parameters.append(SetParameters(name, values, comment))

            if name.lower().startswith("gt"):
                gt, min_max, stage_name, stage_type = name.split('_')
                set_stage_min_max_method(stage_name, stage_type, min_max)

    def get_programs(self) -> list[int]:
        return [int(key) for key in self.parameters[0].values.keys()]

        # for param_set in json_data:
        #     self._add_min_set(param_set["name"])
        #     self._add_max_set(param_set["name"], param_set["values"], param_set["type"])
        #     self._add_type_set(param_set["name"], param_set["type"])

    def add_plan(self, plan_number: int):
        if not 1 <= int(plan_number) <= 32:
            return
        keys = list(self.parameters[0].values)
        if plan_number in keys:
            raise PlanAlreadyExist("תוכנית זאת כבר קיימת במודל")

        for parameters_set in self.parameters:
            data = parameters_set.values
            data[str(plan_number)] = 0
            parameters_set.values = dict(sorted(data.items(), key=lambda kv: int(kv[0])))
    def add_constant(self, value):

        # already exists -> nothing to do
        for parameters_set in self.parameters:
            if parameters_set.name == value:
                return

        # not a known constant -> nothing to do
        if value not in self.CONSTANT_ORDER:
            return

        # insert right after the last existing constant that comes before value in CONSTANT_ORDER
        rank = self.CONSTANT_ORDER.index(value)
        insert_index = 0
        for i, parameters_set in enumerate(self.parameters):
            if parameters_set.name in self.CONSTANT_ORDER and self.CONSTANT_ORDER.index(parameters_set.name) < rank:
                insert_index = i + 1

        # same plans as the other parameters, with a default value
        plans = self.parameters[0].values.keys() if self.parameters else []
        new_set = SetParameters(name=value, values={plan: 0 for plan in plans})

        self.parameters.insert(insert_index, new_set)

    def update_parameter(self, param_name, plan_num, value):
        for parameters_set in self.parameters:
            if parameters_set.name == param_name:
                values = parameters_set.values
                dict_param = values.get(plan_num, None)
                if dict_param is not None:
                    values[plan_num] = int(value)
                    return


    def swap_parameters(self, current, target):
        self.parameters[current], self.parameters[target] = self.parameters[target], self.parameters[current]

    def remove_parameter(self, idx):
        self.parameters.pop(idx)

    def remove_plan(self, plan_number):
        for item in self.parameters:
            item.values.pop(plan_number, None)

    def add_detector_param(self, param_name):
        if not param_name in self.parameters:
            sample_dict = self.parameters[0].values
            new_dict = dict.fromkeys(sample_dict, 0)
            self.parameters.append(SetParameters(param_name, new_dict))

    def update_comment(self, param_name, comment):
        for set_param in self.parameters:
            if set_param.name == param_name:
                set_param.comment = comment

    def update_parameter_name(self, old_name, new_name):
        for set_param in self.parameters:
            if set_param.name == old_name:
                set_param.name = new_name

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
    def get_data(self) -> list:
        """
        Convert the data from the model to dictionary.
        """
        return copy.deepcopy(self.parameters)
