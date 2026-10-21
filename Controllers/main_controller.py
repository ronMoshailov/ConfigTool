import json
from collections import Counter
from tkinter import filedialog

from PyQt6.QtWidgets import QMessageBox, QMainWindow

from Managers.setup_manager import SetupManager
from Managers.display_manager import DisplayManager
# from Managers.path_manager import PathManager
from Utilities.debug import Debug
from Utilities.enums import *
from Utilities.exceptions import InvalidMoveName, DuplicateMoveError, MoveNotFound
from Utilities.style import main_window_style
from Utilities.variables import Var


class MainController:
    def __init__(self):
        super().__init__()
        # Fields
        self.models             = SetupManager.build_models()
        self.views              = SetupManager.build_views()
        self.controllers        = SetupManager.build_controllers(self.models, self.views)

        self.shared_methods     = self._create_method_dict()
        self.display_manager    = DisplayManager(self.controllers)

        self._set_methods()
        self._create_main_window()

    # ============================== CRUD ============================== #
    def rename_move(self, old_name, new_name) -> None:
        """
        This method rename the move's name from all the relevant controllers.
        controllers["move"] must be the first to be changed.

        :param old_name: The old name of the move
        :param new_name: The new name of the move
        """
        try:
            ordered_controllers = [self.controllers["move"]] + [c for k, c in self.controllers.items() if k != "move"]
            for controller in ordered_controllers:
                controller.rename_move(old_name, new_name)
        except (InvalidMoveName, DuplicateMoveError, MoveNotFound):
            return

    def global_remove_move(self, move_name) -> None:
        """
        This method removes the move from all the relevant controllers

        :param move_name: The name of the move
        """
        keys = self.controllers.keys()
        for key in keys:
            if key != "move":
                self.controllers[key].remove_move(move_name)

    # ============================== Logic ============================== #
    def make_sure(self) -> bool:
        """
        This method asks the user if they are sure they want to proceed.

        :return: True if the user clicks Yes, False otherwise.
        """
        #                           |       view       |  title |    message     |                             options                           |            default           |
        reply = QMessageBox.question(self.views["main"], "אישור", "האם אתה בטוח?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.No:
            return False
        return True

    def _reset_models(self) -> None:
        """
        This method resets all the models in the app
        """
        for controller in self.controllers.values():
            controller.reset()

    def _set_methods(self) -> None:
        """
        This method set all the methods between the controllers and main controller
        """
        SetupManager.connect_controllers_methods(self.controllers, self.views, self.shared_methods)

    def _create_method_dict(self):
        return {
            "rename_move":          self.rename_move,
            "remove_move":          self.global_remove_move,
            "write":                self._write_to_code,
            "show_view":            self.show_view,
            "start_new_project":    self.start_new_project,
            "read_json":            self.read_json,
            "close_project":        self.close_project,
            "print_all":            lambda: Debug.print_all(self.models, self.root),
        }

    def _create_main_window(self):
        self.root = QMainWindow()
        self.root.setWindowTitle("Config Tool")
        self.root.setCentralWidget(self.views["main"])
        self.root.setStyleSheet(main_window_style)
        self.root.show()
        self.root.showMaximized()  # show in full-screen

    def read_json(self):
        file_path = filedialog.askopenfilename(
            title="Select JSON file",
            filetypes=[("JSON files", "*.json")]
        )

        if not file_path:
            return

        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        print(json.dumps(data, indent=4, ensure_ascii=False))

        return data

    # ============================== Validation ============================== #
    def _is_app_valid(self) -> bool:
        """
        This method checks if the data in all the application is valid.

        :return: True if the data is valid, False otherwise.
        """
        local_valid = self._valid_local_data()
        if not local_valid:
            return False

        cross_valid = self._valid_cross_data()
        if not cross_valid:
            return False

        return True

    def _valid_local_data(self) -> bool:
        """
        Each controller validate his own data

        :return: True if the data is valid, False otherwise.
        """
        for key, controller in self.controllers.items():
            if not controller.is_locally_valid():
                self.show_view(key)
                return False
        return True

    def _valid_cross_data(self):
        """
        Validate data from multiply controllers

        :return: True if the data is valid, False otherwise.
        """
        if not self._valid_io_data():
            return False

        return True

    def _valid_io_data(self):
        """
        Validate the data of both IO24 and IO64
        """

        # Counter - act like a dict, holds the object as a key and the number of existence as a value
        # Set     - act like a list, don't hold duplicate of values

        possible_channels   = self.controllers["io24"].get_moves_channels() + self.controllers["io24"].get_detectors_channels()

        io24_channels           = self.controllers["io24"].get_installed_channels()
        io64_channels           = self.controllers["io64"].get_installed_channels()
        installed_channels      = io24_channels + io64_channels

        installed_counter   = Counter(installed_channels)
        possible_counter    = Counter(possible_channels)

        duplicates = [channel for channel, count in installed_counter.items() if count > possible_counter.get(channel, 0)]
        missing     = set(possible_counter.keys()) - set(installed_counter.keys())
        extra       = set(installed_counter.keys()) - set(possible_counter.keys())

        if duplicates or missing or extra:
            if duplicates:
                msg = f"{duplicates} מופיע יותר מדי פעמים"
                self.controllers["io24"].show_error(msg)
                self.show_view("io24")
                return False

            if missing:
                msg = f"{missing} לא מופיעים בכלל"
                self.controllers["io24"].show_error(msg)
                self.show_view("io24")
                return False

            if extra:
                msg = f"{extra} מופיעים יותר מפעם אחת"
                self.controllers["io24"].show_error(msg)
                self.show_view("io24")
                return False

        return True

    # ============================== Debug ============================== #

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #






























    def show_view(self, act):
        """
        This method manage the flow of hide & display the view.

        :param act: fixed word that present the view
        :return: None
        """
        if not Var.IS_INITIALIZED:
            return

        if act == "init":
            # if self._initialize_app():
            #     Var.AUTHORITY = self.views["navigator"].authority_combo.currentData()
            #     self.views["navigator"].authority_combo.setDisabled(True)
            #     self.display_manager.show("settings")
            return
        elif act == "settings":
            self.display_manager.show(act)
        elif act == "move":
            self.display_manager.show(act)
        elif act == "matrix":
            self.display_manager.show(act)
        elif act == "sk":
            self.display_manager.show(act)
        elif act == "io24":
            self.display_manager.show(act)
        elif act == "io64":
            self.display_manager.show(act)
        elif act == "detector":
            self.display_manager.show(act)
        elif act == "schedule":
            self.display_manager.show(act)
        elif act == "image":
            self.display_manager.show(act)
        elif act == "phue":
            self.display_manager.show(act)
        # elif act == "parameters_ta":
        #     self.display_manager.show(act, self.models["image"].all_images)
        else:
            self.display_manager.hide_all()
            self.views["main"].show_error("מסך לא קיים")

    # ============================== CRUD ============================== #




    # ============================== Logic ============================== #
    def start_new_project(self):
        """
        This method starts a new empty project.

        :return: None
        """
        #
        if not self.make_sure():
            return

        #


        # self.path_manager.path_project              = True
        # self.views["schedule"].is_copy_sunday       = True
        self.views["navigator"].authority_combo.setDisabled(True)

        #
        if self.views["navigator"].authority_combo.currentData() == Authority.TEL_AVIV:
            Var.PROJECT_NUMBER = "ta000"
            Var.AUTHORITY = Authority.TEL_AVIV
        elif self.views["navigator"].authority_combo.currentData() == Authority.JERUSALEM:
            Var.PROJECT_NUMBER = "j0000"
            Var.AUTHORITY = Authority.JERUSALEM
        elif self.views["navigator"].authority_combo.currentData() == Authority.NETIVEI_ISRAEL_FALCON:
            Var.PROJECT_NUMBER = "m0000"
            Var.AUTHORITY = Authority.NETIVEI_ISRAEL_FALCON

        #
        self._reset_models()
        self.show_view("settings")

        Debug.add_samples(self.controllers)
        Var.IS_INITIALIZED = True


        self.display_manager.show("settings")
        QMessageBox.information(self.views["main"],"פרויקט חדש","הופעל פרויקט חדש")

    def close_project(self) -> None:
        """
        This method close the application (not exit)
        """
        if not self.make_sure():
            return

        self.show_view("")
        self._reset_models()
        # PathManager.reset()
        # self.path_manager.path_project          = None
        # self.views["schedule"].is_copy_sunday       = True
        self.views["navigator"].authority_combo.setDisabled(False)
        Var.IS_INITIALIZED = False
        QMessageBox.information(self.views["main"],"פרויקט חדש","הפרויקט נסגר")
        pass

    # ============================== Write to file ============================== #
    def _write_to_code(self):
    #     """
    #     This method writes all the data from the controllers to new project
    #     :return: None
    #     """
        if not self._is_app_valid():
            print("not valid")
            return
        print("valid")
    #
    #     if not PathManager.create_project(self.root):
    #         return
    #
    #     # self.write_phase_imports()
    #     # WriteDataManager.write_phase_imports(self.path_manager.path_init_tk1_dst, self.controllers["image"].get_all_images())
    #
    #     self.controllers["settings"].write_settings_to_project(self.path_manager.path_init_dst)
    #     # self.controllers["move"].write_moves_to_project(self.path_manager.path_tk1_dst, self.path_manager.path_init_tk1_dst)
    #     # self.controllers["matrix"].write_matrix_to_file(self.path_manager.path_init_tk1_dst)
    #     # self.controllers["sk"].write_to_file(self.path_manager.path_init_dst)
    #     # self.controllers["schedule"].write_to_file(self.path_manager.path_init_tk1_dst)
    #     # self.controllers["image"].write_to_file(self.path_manager.path_tk1_dst, self.path_manager.path_init_tk1_dst, self.path_manager.path_phase_folder_dst)
    #     # self.controllers["phue"].write_to_file(self.path_manager.path_tk1_dst, self.path_manager.path_init_tk1_dst, self.path_manager.path_phue_folder_dst)
    #     # self.controllers["detector"].write_to_file(self.path_manager.path_init_tk1_dst, self.path_manager.path_tk1_dst)
    #
    #     # WriteDataManager.write_json(self.path_manager.path_json_dst)
    #     #
    #     # if Var.AUTHORITY is Authority.TEL_AVIV:
    #     #     self.controllers["parameters_ta"].write_to_file(self.path_manager.path_parameters_ta_dst, self.path_manager.path_init_tk1_dst, self.controllers["image"].fetch_images_by_sp())
    #     #     WriteDataManager.write_ta_docs(self.path_manager)
        pass

    # ============================== Inner methods ============================== #
        # except ValidationException as e:
        #     self.views["main"].show_error(str(e))
        #     return False


    # def _init_models(self):
    #     for controller in self.controllers.values():
    #         controller.init_model()

    # def _initialize_app(self):
    #     if not PathManager.set_folder_path():
    #         self.views["main"].show_error("לא נבחרה תיקייה")
    #         return False
    #
    #     self._reset_models()
    #     self._init_models()
    #
    #     Var.IS_INITIALIZED = True
    #
    #     return True





