from PyQt6.QtWidgets import QDialog, QPlainTextEdit, QVBoxLayout

from Controllers.base_controller import BaseController
from Modules.Constants.enums import DetectorType
from Modules.Services.create_code import get_jerusalem_parameters_code, get_detectors_gap_code, \
    get_stage_parameters_code, get_stage_parameters_declaration_code
from Modules.Services.exceptions import PlanAlreadyExist


class ParametersJerusalemController(BaseController):

    def __init__(self, view, model):
        super().__init__(view, model)

        # Controller Methods
        # self.get_all_image_names_method = None
        # self.get_all_detectors_names_method = None
        self.get_detector_method = None
        self.get_detector_data_method = None
        self.set_stage_min_max_method = None
        # self.get_moves_data_method = None
        # self.get_detectors_data_method = None

        # Set View Methods
        self.view.add_plan_method = self.add_plan
        self.view.add_constant_method = self.add_constant
        self.view.swap_parameters_method = self.swap_parameters
        self.view.remove_parameter_method = self.remove_parameter
        self.view.remove_plan_method = self.remove_plan
        self.view.update_parameter_method = self.update_parameter
        # self.view.add_parameter_method = self.add_detector_parameter
        self.view.add_new_parameter_method = self.add_new_parameter
        self.view.update_comment_method = self.update_comment
        self.view.update_parameter_name_method = self.update_parameter_name
        # self.view.add_set_method = self.add_set
        # self.view.remove_set_method = self.remove_set
        # self.view.update_param_method = self.update_param
        # self.view.update_set_method = self.update_set
        self.view.get_code_method               = self.get_code


    def show_view(self) -> None:
        # possible_channels = self.get_moves_channels() + self.get_detectors_channels()
        # self.view.show_view(self.model.get_data())
        self.view.show_view(self.model.get_data(), self.model.get_programs())

    # ============================== CRUD ============================== #
    def add_json_data(self, json_data: list[dict]):
        self.model.add_json_data(json_data, self.set_stage_min_max_method)

    def add_plan(self, plan_number: int) -> None:
        """
        Create new plan with the given plan number

        :param plan_number: Number plan to add
        """
        try:
            self.model.add_plan(plan_number)
            self.show_view()
        except PlanAlreadyExist as e:
            self.show_error(str(e))

    def add_constant(self, value):
        self.model.add_constant(value)
        self.show_view()

    def remove_parameter(self, idx):
        self.model.remove_parameter(idx)
        self.show_view()

    def remove_plan(self, plan_number: int):
        self.model.remove_plan(plan_number)
        self.show_view()

    def get_code(self):
        programs_parameters_code = get_jerusalem_parameters_code(self.get_model_data(), True)
        detectors_gap_code = get_detectors_gap_code(self.get_detector_data_method())
        stage_parameters_code = get_stage_parameters_code(self.get_model_data())
        stage_parameters_declaration_code = get_stage_parameters_declaration_code(self.get_model_data())

        code = []

        code.append(f"Programs:\n")
        code.extend(programs_parameters_code)

        code.append(f"\n\n")

        code.append(f"Detectors Gap:\n")
        code.extend(detectors_gap_code)

        code.append(f"\n\n")

        code.append(f"Stage Variables:\n")
        code.extend(stage_parameters_declaration_code)
        code.append(f"\n")
        code.append(f"Stage Variables:\n")
        code.extend(stage_parameters_code)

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

    # def add_detector_parameter(self, parameter_kind, value):
    #     detector = self.get_detector_method(value)
    #     detector_class = detector.class_name
    #
    #     #
    #     if detector_class == DetectorType.D:
    #         param_name = "Dm_" + detector.detector_name[1:]
    #     elif detector_class == DetectorType.E:
    #         param_name = "Ex_" + detector.detector_name[1:]
    #     elif detector_class == DetectorType.TP:
    #         param_name = "Ped_" + detector.detector_name[2:]
    #     elif detector_class == DetectorType.DE:
    #         param_name = "DmEx_" + detector.detector_name[1:]
    #     elif detector_class == DetectorType.Q:
    #         param_name = "Q_" + detector.detector_name[1:]
    #
    #     #
    #     self.model.add_detector_param(param_name)
    #     self.show_view()

    def add_new_parameter(self):
        self.model.add_detector_param("new")
        self.show_view()

    def update_comment(self, param_name, comment):
        self.model.update_comment(param_name, comment)
        self.show_view()

    def update_parameter_name(self, old_name, new_name):
        self.model.update_parameter_name(old_name, new_name)
        self.show_view()

    # def add_set(self):
    #     self.model.add_set()
    #     self.show_view()
    #
    # def remove_set(self, group_name: str, name: str) -> None:
    #     self.model.remove_set(group_name, name)
    #     self.show_view()
    #
    # def update_param (self, value: str, group_name: str, key: str, row: int) -> None:
    #     self.model.update_param(value, group_name, key, row)
    #     self.show_view()
    #
    # def update_set(self, group_name: str, name: str, combo_value: str) -> None:
    #     self.model.update_set(group_name, name, combo_value)
    #     self.show_view()

    # def add_io_card(self) -> None:
    #     """
    #     Add new io24 card to the model
    #     """
    #     self.model.add_io_card()
    #     self.show_view()
    #
    # def get_installed_channels(self):
    #     return self.model.get_installed_channels()
    #
    # def remove_io_card(self, card_number: int) -> None:
    #     """
    #     Remove io24 card from the model
    #
    #     :param card_number: number of the io24 card to remove
    #     """
    #     try:
    #         self.model.remove_io(card_number)
    #     except IO24CardNotFound as e:
    #         self.show_error(str(e))
    #     self.show_view()
    #
    # # ============================== Logic ============================== #
    def swap_parameters(self, current, target):
        self.model.swap_parameters(current, target)
        self.show_view()

    def update_parameter(self, param_name, plan_num, value):
        self.model.update_parameter(param_name, plan_num, value)
        self.show_view()

    # def get_moves_channels(self) -> list[str]:
    #     """
    #     return list of string that holds the channels that should be for the moves
    #     """
    #     moves_data = self.get_moves_data_method()
    #
    #     traffic_list = []
    #     pedestrian_list = []
    #
    #     for move in moves_data:
    #         if move["type"] == MoveType.T or move["type"] == MoveType.TF:
    #             name = "RM_Gr" + move["name"][1:]
    #             traffic_list.append(name)
    #         if move["type"] == MoveType.P:
    #             name = "RM_Gr" + move["name"][1:]
    #             pedestrian_list.append(name)
    #         if move["type"] == MoveType.B or move["type"] == MoveType.BC:
    #             continue
    #
    #     return traffic_list + pedestrian_list
    #
    # def get_detectors_channels(self) -> list[str]:
    #     """
    #     return list of string that holds the channels that should be for the detectors
    #     """
    #     detectors_data = self.get_detectors_data_method()
    #
    #     channels = []
    #
    #     for detector in detectors_data:
    #         if detector["class_name"] == DetectorType.D or detector["class_name"] == DetectorType.E or detector["class_name"] == DetectorType.DE:
    #             name = "DSY" + detector["var_name"]
    #             channels.append(name)
    #         if detector["class_name"] == DetectorType.TP:
    #             dsy = "DSY" + detector["var_name"]
    #             skp = "SKP" + detector["var_name"][3:]
    #             channels.append(dsy)
    #             channels.append(skp)
    #             channels.append(detector["var_name"])
    #         if detector["class_name"] == DetectorType.Q:
    #             continue
    #
    #     return channels
    #
    # def update_channel(self, card_num, idx, value) -> None:
    #     """
    #     Update the value of the channel
    #
    #     :param card_num: number of the IO24 card
    #     :param idx: index of the channel from the view
    #     :param value: new value of the channel
    #     """
    #     self.model.update_channel(card_num, idx+1, value)
    #
    # # ============================== Validation ============================== #
    #
    # # ============================== Debug ============================== #
    # def add_io_card_debug(self) -> None:
    #     """
    #     Add new io card to the model
    #     Used for debugging
    #     """
    #     self.model.add_io_card()
    #     print("Adding new io24 card successfully")

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #





    # def init_model(self, path):
    #     io_count = LoadDataManager.check_io_count(path)
    #     for _ in range(io_count):
    #         self.model.add_io_card()
    #
    #     all_cells = LoadDataManager.load_io_data(path)
    #     for card_number, var_name, channel, is_commented, comment in all_cells:
    #         if card_number == 64:
    #             continue
    #         self.model.set_channel(var_name, card_number, channel, is_commented)




    # ============================== CRUD ============================== #








    # ============================== Write To File ============================== #
    # def write_io24_to_project(self, path_init_tk1):
    #     # update tk1.java file
    #     code = WriteDataManager.create_io24_code(path_init_tk1, self.model.get_io_list())
    #     WriteDataManager.write_code(path_init_tk1, code)


