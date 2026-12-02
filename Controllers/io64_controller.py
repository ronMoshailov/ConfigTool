from Controllers.base_controller import BaseController
from Modules.Constants.enums import MoveType, DetectorType, Authority
from Modules.Constants.variables import Var


class Io64Controller(BaseController):

    def __init__(self, view, model):
        super().__init__(view, model)
        # Set View Methods
        self.view.update_channel_method = self.update_channel
        self.view.get_code_method               = self.get_code

        # Controller Methods
        self.get_moves_data_method = None
        self.get_detectors_data_method = None

    def show_view(self) -> None:
        if Var.AUTHORITY == Authority.NTA:
            self.view.show_error("מסך זה לא רלוונטי לרשות נת\"ע")
            return
        possible_channels = self.get_moves_channels() + self.get_detectors_channels()
        self.view.show_view(self.get_model_data(), possible_channels)

    # ============================== CRUD ============================== #
    def get_installed_channels(self):
        return self.model.get_installed_channels()

    def update_channel(self, channel, name):
        """
        Update the value of the channel

        :param channel: number of channel to update
        :param value: new value of the channel
        """
        if name == "-":
            self.model.update_channel(channel, "", "", False)
            return

        if name.startswith("RM_Gr"):
            move_name = name.split("RM_Gr")[1]
            if move_name.isdigit():
                code = f"Var.tk1.k{move_name}.rm_gr"
            else:
                code = f"Var.tk1.p{move_name}.rm_gr"

        elif name.startswith("DSY"):
            detector_name = name.split("DSY")[1]
            code = f"Var.tk1.{detector_name}.mapInput"

        elif name.startswith("DSY"):
            detector_name = name.split("DSY")[1]
            code = f"Var.tk1.{detector_name}.mapInput"

        elif name.startswith("SKP"):
            detector_name = name.split("SKP")[1]
            code = f"Var.tk1.tp_{detector_name}.feedback"

        else:
            code = f"Var.tk1.{name}"

        self.model.update_channel(channel, name, code)

    # ============================== Logic ============================== #
    def get_moves_channels(self):
        """
        return list of string that holds the channels that should be for the moves
        """
        moves_data = self.get_moves_data_method()

        traffic_list = []
        pedestrian_list = []

        for move in moves_data:
            if move["type"] == MoveType.T or move["type"] == MoveType.TF:
                name = "RM_Gr" + move["name"][1:]
                traffic_list.append(name)
            if move["type"] == MoveType.P:
                name = "RM_Gr" + move["name"][1:]
                pedestrian_list.append(name)
            if move["type"] == MoveType.B or move["type"] == MoveType.BC:
                continue

        return traffic_list + pedestrian_list

    def get_detectors_channels(self):
        """
        return list of string that holds the channels that should be for the detectors
        """
        detectors_data = self.get_detectors_data_method()

        channels = []

        for detector in detectors_data:
            if detector["class_name"] == DetectorType.D or detector["class_name"] == DetectorType.E or detector["class_name"] == DetectorType.DE:
                name = "DSY" + detector["var_name"]
                channels.append(name)
            if detector["class_name"] == DetectorType.TP:
                dsy = "DSY" + detector["var_name"]
                skp = "SKP" + detector["var_name"][3:]
                channels.append(dsy)
                channels.append(skp)
                channels.append(detector["var_name"])
            if detector["class_name"] == DetectorType.Q:
                continue

        return channels

    def get_code(self):
        self.show_error("בפיתוח")

















    # def init_model(self, path):
    #     all_cells = LoadDataManager.load_io_data(path)
    #     for card_number, var_name, channel, is_commented, comment in all_cells:
    #         if not card_number == 64:
    #             continue
    #         self.model.set_channel(var_name, channel, comment, is_commented)





    # def set_comment(self, state, channel):
    #     self.model.update_comment(state, channel)

    # ============================== Write To File ============================== #
    # def write_io24_to_project(self, path_init_tk1):
    #     # update tk1.java file
    #     code = WriteDataManager.create_io24_code(path_init_tk1, self.model.get_io_list())
    #     WriteDataManager.write_code(path_init_tk1, code)


