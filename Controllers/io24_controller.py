from Controllers.base_controller import BaseController
from Modules.Constants.enums import MoveType, DetectorType
from Modules.Services.exceptions import IO24CardNotFound


class Io24Controller(BaseController):

    def __init__(self, view, model):
        super().__init__(view, model)

        # Set View Methods
        self.view.add_io_method = self.add_io_card
        self.view.remove_io_method = self.remove_io_card
        self.view.update_channel_method = self.update_channel
        self.view.get_code_method               = self.get_code

        # Controller Methods
        self.get_moves_data_method = None
        self.get_detectors_data_method = None

    def show_view(self) -> None:
        possible_channels = self.get_moves_channels() + self.get_detectors_channels()
        self.view.show_view(self.model.get_data(), possible_channels)

    # ============================== CRUD ============================== #
    def add_io_card(self) -> None:
        """
        Add new io24 card to the model
        """
        self.model.add_io_card()
        self.show_view()

    def get_installed_channels(self):
        return self.model.get_installed_channels()

    def remove_io_card(self, card_number: int) -> None:
        """
        Remove io24 card from the model

        :param card_number: number of the io24 card to remove
        """
        try:
            self.model.remove_io(card_number)
        except IO24CardNotFound as e:
            self.show_error(str(e))
        self.show_view()

    # ============================== Logic ============================== #
    def get_moves_channels(self) -> list[str]:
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

    def get_detectors_channels(self) -> list[str]:
        """
        return list of string that holds the channels that should be for the detectors
        """
        detectors_data = self.get_detectors_data_method()

        channels = []

        for detector in detectors_data:
            if detector["class_name"] == DetectorType.D or detector["class_name"] == DetectorType.E or detector["class_name"] == DetectorType.DE:
                name = "DSY" + detector["var_name"]
                channels.append(name)
                channels.append(detector["var_name"])
            if detector["class_name"] == DetectorType.TP:
                dsy = "DSY" + detector["var_name"]
                skp = "SKP" + detector["var_name"][3:]
                channels.append(dsy)
                channels.append(skp)
                channels.append(detector["var_name"])
            if detector["class_name"] == DetectorType.Q:
                continue

        return channels

    def update_channel(self, card_num, idx, name) -> None:
        """
        Update the value of the channel

        :param card_num: number of the IO24 card
        :param idx: index of the channel from the view
        :param name: new name value of the channel
        """
        # if 14<= idx <= 16:
        #     is_special = True
        # else:
        #     is_special = False
        #
        if name == "-":
            self.model.update_channel(card_num, idx+1, "", "", False)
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

        self.model.update_channel(card_num, idx+1, name, code, False)

    def get_code(self):
        self.show_error("בפיתוח")

    # ============================== Validation ============================== #
    # def is_locally_valid(self) -> bool:
    #     """
    #     This method check if the matrix has valid logic
    #     * if (x,y) has value so the method check if (y,x) has also value
    #
    #     Used by Main Controller before writing to project
    #     """
    #     # Used by Main Controller
    #     try:
    #         self.model.is_valid()
    #         return True
    #     except IO24CardNotFound as e:
    #         self.show_error(str(e))
    #         return False

    # ============================== Debug ============================== #
    def add_io_card_debug(self) -> None:
        """
        Add new io card to the model
        Used for debugging
        """
        self.model.add_io_card()
        print("Adding new io24 card successfully")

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


