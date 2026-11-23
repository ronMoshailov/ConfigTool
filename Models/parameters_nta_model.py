import copy
from typing import Any

from Models.base_model import BaseModel
from Modules.Constants.enums import ExtensionType
from Modules.Services.exceptions import PlanAlreadyExist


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

    def add_plan(self, plan_number: int):
        key = str(plan_number)
        if key in self.parameters:
            raise PlanAlreadyExist("תוכנית זאת כבר קיימת במודל")

        parameters_len = len(next(iter(self.parameters.values()), []))
        self.parameters[key] = [0] * parameters_len

        # מיון לפי מספר התוכנית
        sorted_items = sorted(self.parameters.items(), key=lambda kv: int(kv[0]))
        self.parameters.clear()
        self.parameters.update(sorted_items)

    def remove_plan(self, plan_number: int):
        del self.parameters[str(plan_number)]

    def add_row(self):
        for values in self.parameters.values():
            values.extend([0, 0, 0])

    def remove_row(self, start):
        for values in self.parameters.values():
            del values[start:start + 3]

    def set_parameter_for_all_plans(self, idx, value):
        for values in self.parameters.values():
            values[idx] = value

    def update_parameter(self, p, idx, value):
        """

        :param p: Number of the plan
        :param idx: Index of the row (number row - 1)
        :param value: The new value
        """
        self.parameters.get(str(p), [])[idx] = value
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
