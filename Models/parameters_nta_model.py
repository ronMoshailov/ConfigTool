import copy
from typing import Any

from Models.base_model import BaseModel
from Modules.Constants.enums import ExtensionType


class ParametersNtaModel(BaseModel):
    def __init__(self):
        super().__init__()
        self.parameters = {} # [{"number plan", ["list of the parameters"]}]

    # ============================== CRUD ============================== #
    def add_json_data(self, json_data: list[dict]):
        """
        Get the data from the json and fill the models with sets of parameters.
        Min, Max, Type, Gap, Cycle
        """
        for item in json_data:
            for key, value in item.items():
                self.parameters[key] = value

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

    # def add_set(self):
    #     self.min_list.append(_ParamSet("new"))
    #     self.max_list.append(_ParamSet("new"))
    #     self.type_list.append(_ParamSet("new"))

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

    def get_data(self):
        """
        Convert the data from the model to dictionary.
        """
        return copy.deepcopy(self.parameters)
