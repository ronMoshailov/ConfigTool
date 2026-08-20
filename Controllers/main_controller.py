from PyQt6.QtWidgets import QMessageBox, QMainWindow

from Managers.setup_manager import SetupManager
from Managers.display_manager import DisplayManager
from Managers.path_manager import PathManager
from Utilities.debug import Debug
from Utilities.enums import *
from Utilities.exceptions import InvalidMoveName, DuplicateMoveError, ValidationException
from Utilities.style import main_window_style
from Utilities.variables import Var


class MainController:
    def __init__(self):
        # =============== Build =============== #
        self.models         = SetupManager.build_models()
        self.views          = SetupManager.build_views()
        self.controllers    = SetupManager.build_controllers(self.models, self.views)

        self.display_manager    = DisplayManager(self.controllers)

        self._set_methods()  # set all methods
        self._create_main_window()

    def show_view(self, act):
        # Initialize app
        if act == "init":
            if self._initialize_app():
                Var.AUTHORITY = self.views["navigator"].authority_combo.currentData()
                self.views["navigator"].authority_combo.setDisabled(True)
                self.display_manager.show("settings")
            return

        if not Var.IS_INITIALIZED:
            return

        # Check if the project initialized
        # if self.path_manager.path_project is None:
        #     self.views["main"].show_error("פרויקט לא מאותחל")
        #     return

        # Choose which view to show
        if act == "matrix":
            self.display_manager.show(act, self.models["move"].all_moves)
        elif act == "image":
            self.display_manager.show(act, self.controllers["move"].get_all_moves_names())
        elif act == "phue":
            self.display_manager.show(act, self.models["image"].all_images, self.controllers["move"].get_all_moves_names())
        elif act == "parameters_ta":
            self.display_manager.show(act, self.models["image"].all_images)
        elif act == "sk":
            self.display_manager.show(act, self.models["move"].all_moves)
        else:
            self.display_manager.show(act)

    # ============================== CRUD ============================== #
    def rename_move(self, old_name, new_name):
        """
        This method rename the move's name from all the relevant controllers.
        controllers["move"] must be the first to be changed.

        :param old_name: The old name of the move
        :param new_name: The new name of the move

        :return: None
        """
        try:
            ordered_controllers = [self.controllers["move"]] + [c for k, c in self.controllers.items() if k != "move"]
            for controller in ordered_controllers:
                controller.rename_move(old_name, new_name)
        except (InvalidMoveName, DuplicateMoveError):
            return

    def global_remove_move(self, move_name):
        """
        This method removes the move from all the relevant controllers

        :param move_name: The name of the move

        :return: None
        """
        for controller in self.controllers.values():
            controller.remove_move(move_name)
        pass

    # ============================== Logic ============================== #
    def start_new_project(self):
        """
        This method starts a new empty project.

        :return: None
        """
        reply = QMessageBox.question(self.views["main"], "אישור", "האם אתה בטוח?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No           # default
        )

        if reply == QMessageBox.StandardButton.No:
            return

        # self.path_manager.path_project              = True
        # self.views["schedule"].is_copy_sunday       = True
        self.views["navigator"].authority_combo.setDisabled(True)
        if self.views["navigator"].authority_combo.currentData() == Authority.TEL_AVIV:
            Var.PROJECT_NUMBER = "ta000"
            Var.AUTHORITY = Authority.TEL_AVIV
        elif self.views["navigator"].authority_combo.currentData() == Authority.JERUSALEM:
            Var.PROJECT_NUMBER = "j0000"
            Var.AUTHORITY = Authority.JERUSALEM
        elif self.views["navigator"].authority_combo.currentData() == Authority.NETIVEI_ISRAEL_FALCON:
            Var.PROJECT_NUMBER = "m0000"
            Var.AUTHORITY = Authority.NETIVEI_ISRAEL_FALCON

        self._reset_models()
        self.show_view("settings")
        Var.IS_INITIALIZED = True

        Debug.add_samples(self.controllers)

        QMessageBox.information(self.views["main"],"פרויקט חדש","הופעל פרויקט חדש")

    def close_project(self):
        """
        This method close the application (not exit)
        :return:
        """
        reply = QMessageBox.question(self.views["main"], "אישור", "האם אתה בטוח?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No           # default
        )

        if reply == QMessageBox.StandardButton.No:
            return

        self.show_view("")
        self._reset_models()
        self.path_manager.reset()
        # self.path_manager.path_project          = None
        # self.views["schedule"].is_copy_sunday       = True
        self.views["navigator"].authority_combo.setDisabled(False)
        Var.IS_INITIALIZED = False
        QMessageBox.information(self.views["main"],"פרויקט חדש","הפרויקט נסגר")
        pass

    # ============================== Write to file ============================== #
    def write_to_code(self):
    #     """
    #     This method writes all the data from the controllers to new project
    #     :return: None
    #     """
    #     if not self._is_app_valid():
    #         return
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
    def _is_app_valid(self):
        """
        This method checks if the data in all the application is valid.
        :return: True if the data is valid, False otherwise.
        """
        try:
            for controller in self.controllers.values():
                controller.is_matrix_valid()
            return True
        except ValidationException:
            self.views["main"].show_error(str(ValidationException))
            return False

    def _reset_models(self):
        """
        This method resets all the models in the app
        :return: None
        """
        for controller in self.controllers.values():
            controller.reset()

    def _initialize_app(self):
        # Set Project Path
        if not PathManager.set_folder_path():
            self.views["main"].show_error("לא נבחרה תיקייה")
            return False

        # Reset
        self._reset_models()

        # Initialize Controllers
        for controller in self.controllers.values():
            controller.init_model()

        # self.path_manager.set_files_path(self.models["phue"].phue_paths)
        # self.controllers["move"].init_model(self.path_manager.path_init_tk1_src)
        # self.controllers["matrix"].init_model(self.path_manager.path_init_tk1_src)
        # self.controllers["sk"].init_model(self.path_manager.path_init_src)
        # self.controllers["io24"].init_model(self.path_manager.path_init_src)
        # self.controllers["io64"].init_model(self.path_manager.path_init_src)
        # self.controllers["detector"].init_model(self.path_manager.path_init_tk1_src)
        # self.controllers["image"].init_model(self.path_manager.path_init_tk1_src, self.controllers["move"].get_all_moves_names())
        # self.controllers["phue"].init_model(self.models["phue"].phue_paths, self.path_manager.path_init_tk1_src)
        # self.controllers["schedule"].init_model(self.path_manager.path_init_tk1_src)
        # self.controllers["parameters_ta"].init_model(self.path_manager.path_parameters_ta_src, len(self.models["image"].all_images))

        # self.path_manager.load_project_number_and_name()
        Var.IS_INITIALIZED = True
        return True

    def _set_methods(self):
        """
        This method set all the methods between the controllers and main controller
        :return: None
        """
        SetupManager.connect_controllers_methods(self.controllers)

        self.controllers["move"].view.rename_move_method    = self.rename_move
        self.controllers["move"].global_remove_move         = self.global_remove_move
        self.views["navigator"].write_to_code_method        = self.write_to_code
        self.views["navigator"].show_view_method            = self.show_view
        self.views["navigator"].start_new_project_method    = self.start_new_project
        self.views["navigator"].close_project_method        = self.close_project
        self.views["navigator"].print_all_method            = lambda: Debug.print_all(self.models, self.root)

    def _create_main_window(self):
        self.root = QMainWindow()
        self.root.setWindowTitle("Config Tool")
        self.root.setCentralWidget(self.views["main"])
        self.root.setStyleSheet(main_window_style)
        self.root.show()
        self.root.showMaximized()  # show in full-screen

