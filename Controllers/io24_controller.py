from Controllers.base_controller import BaseController
from Managers.load_data_manager import LoadDataManager
from Managers.write_data_manager import WriteDataManager
from Utilities.enums import MoveType, DetectorType


class Io24Controller(BaseController):

    def __init__(self, view, model):
        super().__init__()
        #
        self.get_moves_data_method = None
        self.get_detectors_data_method = None

        # Fields
        self.view = view
        self.model = model

        #
        self.view.add_io_method     = self.add_io
        self.view.remove_io_method  = self.remove_io
        self.view.update_channel_method = self.update_channel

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


    def show_view(self):
        moves_data = self.get_moves_channels() + self.get_detectors_channels()
        self.view.show_view(self.model.get_data(), moves_data)

    def hide_view(self):
        self.view.hide_view()

    def reset(self):
        # Used By Main Controller
        """
        This method clear all the data in the model
        """
        self.model.reset_io_model()

    # ============================== CRUD ============================== #
    def add_io(self):
        print("Adding new IO24 card")
        self.model.add_io_card()
        self.show_view()

    def remove_io(self, card_number):
        self.model.remove_io(card_number)
        self.show_view()

    def _get_input_options(self, move_data, detector_data) -> list:
        data_list = []

        for move in move_data:
            continue

        for detector in detector_data:
            continue

        return data_list

    def _get_output_options(self, move_data, detector_data) -> list:
        data_list = []

        for move in move_data:
            continue

        for detector in detector_data:
            continue

        return data_list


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

    def update_channel(self, card_num, idx, value):
        self.model.update_channel(card_num, idx+1, value)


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

    # ============================== Write To File ============================== #
    # def write_io24_to_project(self, path_init_tk1):
    #     # update tk1.java file
    #     code = WriteDataManager.create_io24_code(path_init_tk1, self.model.get_io_list())
    #     WriteDataManager.write_code(path_init_tk1, code)


