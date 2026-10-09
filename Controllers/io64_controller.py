from Controllers.base_controller import BaseController
from Managers.load_data_manager import LoadDataManager
from Managers.write_data_manager import WriteDataManager
from Utilities.enums import MoveType, DetectorType


class Io64Controller(BaseController):

    def __init__(self, view, model):
        super().__init__()
        # Fields
        self.view = view
        self.model = model

        # Set View Methods
        self.view.update_channel_method = self.update_channel
        self.view.set_comment_method    = self.set_comment

        # Controller Methods
        self.get_moves_data_method = None
        self.get_detectors_data_method = None

    def show_view(self):
        possible_channels = self.get_moves_channels() + self.get_detectors_channels()
        self.view.show_view(self.model.get_data(), possible_channels)

    def hide_view(self):
        self.view.hide_view()


















    # def init_model(self, path):
    #     all_cells = LoadDataManager.load_io_data(path)
    #     for card_number, var_name, channel, is_commented, comment in all_cells:
    #         if not card_number == 64:
    #             continue
    #         self.model.set_channel(var_name, channel, comment, is_commented)


    def reset(self):
        # Used By Main Controller
        """
        This method clear all the data in the model
        """
        self.model.reset()

    def get_moves_channels(self):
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

    def update_channel(self, channel, value):
        if value == "-":
            value = ""

        self.model.update_channel(channel, value)

    def set_comment(self, state, channel):
        self.model.update_comment(state, channel)

    # ============================== Write To File ============================== #
    # def write_io24_to_project(self, path_init_tk1):
    #     # update tk1.java file
    #     code = WriteDataManager.create_io24_code(path_init_tk1, self.model.get_io_list())
    #     WriteDataManager.write_code(path_init_tk1, code)


