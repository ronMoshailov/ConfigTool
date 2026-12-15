from PyQt6.QtWidgets import QMessageBox, QMainWindow, QFileDialog, QApplication

from Modules.Services.load_json_manager import JsonManager
from Modules.Services import setup_manager
from Modules.Services.display_manager import DisplayManager
from Modules.Constants.flags import PASS_VALIDATION
from Modules.CreateProjects.create_jerusalem_project import create_jerusalem_project
from Modules.CreateProjects.create_nta_project import create_nta_project
from Modules.Services.debug import Debug
from Modules.Constants.enums import Authority, Entity
from Modules.Services.exceptions import InvalidMoveName, MoveNotFound, DuplicateMoveError
from Modules.Constants.style import main_window_style
from Modules.Constants.variables import Var
from Modules.xml_parser import get_xml_settings_data, get_xml_moves_data, get_xml_matrix_data, get_xml_stages_data, \
    get_xml_interstages_data, get_xml_schedule_data


class MainController:
    def __init__(self):
        # Fields
        self.models = setup_manager.build_models()
        self.views = setup_manager.build_views()
        self.controllers = setup_manager.build_controllers(self.models, self.views)

        self.display_manager = DisplayManager(self.controllers)
        self._set_methods()

        # Self
        self.root = QMainWindow()
        self.root.setWindowTitle("SVETA")
        self.root.setCentralWidget(self.views["main"])
        self.root.setStyleSheet(main_window_style)
        self.root.show() # show the main window
        self.root.showMaximized()  # show in full-screen

    # ============================== CRUD ============================== #
    def rename_move(self, old_name, new_name) -> None:
        """
        Rename the move's name from all the relevant controllers.
        controllers["move"] must be the first to be changed.
        """
        try:
            ordered_controllers = [self.controllers[Entity.SIGNAL_GROUP]] + [c for k, c in self.controllers.items() if k != Entity.SIGNAL_GROUP]
            for controller in ordered_controllers:
                controller.rename_move(old_name, new_name)
        except (InvalidMoveName, DuplicateMoveError, MoveNotFound):
            return

    def global_remove_move(self, move_name) -> None:
        """
        Removes the move from all the relevant controllers (Instead from the move controller)
        """
        for key, controller in self.controllers.items():
            if key != "move":
                controller.remove_move(move_name)

    # ============================== Logic ============================== #
    def make_sure(self) -> bool:
        """
        Asks the user if he is sure that he want to proceed

        :return: True if the user clicks Yes, False otherwise.
        """
        #                           |       view       |  title |    message     |                             options                           |            default           |
        reply = QMessageBox.question(self.views["main"], "אישור", "האם אתה בטוח?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.No:
            return False
        return True

    def _reset_models(self) -> None:
        """
        Resets all the models in the app
        """
        for controller in self.controllers.values():
            controller.reset()

    def _set_methods(self) -> None:
        """
        Set all the methods between the controllers and main controller
        """
        shared_methods = {
            "rename_move":          self.rename_move,
            "remove_move":          self.global_remove_move,
            "write":                self._write_to_code,
            "show_view":            self.show_view,
            "start_new_project":    self.start_new_project,
            "read_json":            self.read_json,
            "close_project":        self.close_project,
            "parser_xml":           self.parser_xml,
            "print_all":            lambda: Debug.print_all(self.models, self.root),
        }

        setup_manager.connect_controllers_methods(self.controllers, self.views, shared_methods)

    def parser_xml(self):
        window_parent = QApplication.activeWindow()
        window_title = "Select XML file"
        window_directory = "" # starting folder ("" = last used / current)
        window_filter = "XML files (*.xml)"

        path, _ = QFileDialog.getOpenFileName(window_parent, window_title,window_directory, window_filter)
        if not path:
            return None

        self._reset_models()

        junction_name, junction_number, planning_date, update_date = get_xml_settings_data(path)
        self.models[Entity.SETTINGS].set_values(junction_name=junction_name, junction_num=junction_number, planning_date=planning_date, update_date=update_date)

        moves_data = get_xml_moves_data(path)
        self.controllers[Entity.SIGNAL_GROUP].add_xml_data(moves_data)



        matrix_data = get_xml_matrix_data(path)
        self.controllers[Entity.MATRIX].add_cells(matrix_data)

        stage_data = get_xml_stages_data(path)
        self.controllers[Entity.IMAGE].add_xml_data(stage_data)

        phue_data = get_xml_interstages_data(path)
        self.controllers[Entity.PHUE].add_xml_data(phue_data)

        schedule_data = get_xml_schedule_data(path)
        self.controllers[Entity.SCHEDULE].add_xml_data(schedule_data)

        Var.IS_INITIALIZED = True



    def show_view(self, act):
        """
        Manage the flow of hide & display the view.
        """
        if not Var.IS_INITIALIZED:
            return
        self.display_manager.show(act)

    def start_new_project(self):
        """
        Starts a new empty project.
        """
        #
        if not self.make_sure():
            return

        self.views["navigator"].authority_combo.setDisabled(True)

        chosen_authority = self.views["navigator"].authority_combo.currentData()
        Var.set_default_values(chosen_authority)

        self._reset_models()

        Debug.add_samples(self.controllers)
        Var.IS_INITIALIZED = True

        self.show_view("settings")
        QMessageBox.information(self.views["main"],"פרויקט חדש","הופעל פרויקט חדש")

    def close_project(self) -> None:
        """
        Close the application (not exit)
        """
        if not self.make_sure():
            return

        self.display_manager.hide_all()
        self._reset_models()
        self.views["navigator"].authority_combo.setDisabled(False)
        Var.IS_INITIALIZED = False
        QMessageBox.information(self.views["main"],"הודעה","הפרויקט נסגר")

    def read_json(self):
        self._reset_models()

        JsonManager.load_json()

        if JsonManager.json_data is None:
            return

        self.controllers[Entity.SIGNAL_GROUP].add_signal_groups_json(JsonManager.get_moves_data())
        self.controllers[Entity.MATRIX].add_cells_json(JsonManager.get_matrix_data())
        self.controllers[Entity.IMAGE].add_json_data(JsonManager.get_image_data())
        self.controllers[Entity.SCHEDULE].add_json_data(JsonManager.get_schedule_data())
        self.controllers[Entity.PHUE].add_json_data(JsonManager.get_phue_data())
        self.controllers[Entity.DETECTOR].add_json_data(JsonManager.get_detectors_data())
        self.controllers[Entity.SETTINGS].add_json_data(JsonManager.get_settings_data(), JsonManager.get_comments_data())

        self.controllers[Entity.IO24].model.init()
        self.controllers[Entity.IO64].model.init()

        if JsonManager.json_data["junction"]["authority"] == "Jerusalem":
            Var.AUTHORITY = Authority.JERUSALEM
            self.controllers[Entity.PARAM_JERUSALEM].add_json_data(JsonManager.get_parameters_jerusalem_data())
        elif JsonManager.json_data["junction"]["authority"] == "Tel-Aviv":
            Var.AUTHORITY = Authority.NTA
            self.controllers["param_nta"].add_json_data(JsonManager.get_parameters_nta_data())
        elif JsonManager.json_data["junction"]["authority"] == "Netivei-Israel":
            Var.AUTHORITY = Authority.NETIVEI_ISRAEL_FALCON
            print("no parameters for Netivei Israal")
            # self.controllers["param_nta"].add_json_data(JsonManager.get_parameters_nta_data())
        elif JsonManager.json_data["junction"]["authority"] == "NTA":
            Var.AUTHORITY = Authority.NTA
            self.controllers[Entity.PARAM_NTA].add_json_data(JsonManager.get_parameters_nta_data())

        Var.IS_INITIALIZED = True

    # ============================== Validation ============================== #
    def _is_app_valid(self) -> bool:
        """
        Checks if the data in all the models are valid
        """
        if PASS_VALIDATION:
            print("Validation passed automatically!")
            return True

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
        """
        for key, controller in self.controllers.items():
            if not controller.is_locally_valid():
                self.show_view(key)
                return False
        return True

    def _valid_cross_data(self):
        """
        Validate data from multiply controllers
        """
        if not self._valid_io_data():
            return False

        return True

    def _valid_io_data(self):
        """
        Validate the data of both IO24 and IO64
        """
        # # Counter - act like a dict, holds the object as a key and the number of existence as a value
        # # Set     - act like a list, don't hold duplicate of values
        # possible_channels   = self.controllers[Entity.IO24].get_moves_channels() + self.controllers[Entity.IO24].get_detectors_channels()
        #
        # io24_channels           = self.controllers[Entity.IO24].get_installed_channels()
        # io64_channels           = self.controllers[Entity.IO64].get_installed_channels()
        # installed_channels      = io24_channels + io64_channels
        #
        # installed_counter   = Counter(installed_channels)
        # possible_counter    = Counter(possible_channels)
        #
        # duplicates = [channel for channel, count in installed_counter.items() if count > possible_counter.get(channel, 0)]
        # missing     = set(possible_counter.keys()) - set(installed_counter.keys())
        # extra       = set(installed_counter.keys()) - set(possible_counter.keys())
        #
        # if duplicates or missing or extra:
        #     if duplicates:
        #         msg = f"{duplicates} מופיע יותר מדי פעמים"
        #         self.controllers[Entity.IO24].show_error(msg)
        #         self.show_view(Entity.IO24)
        #         return False
        #
        #     if missing:
        #         msg = f"{missing} לא מופיעים בכלל"
        #         self.controllers[Entity.IO24].show_error(msg)
        #         self.show_view(Entity.IO24)
        #         return False
        #
        #     if extra:
        #         msg = f"{extra} מופיעים יותר מפעם אחת"
        #         self.controllers[Entity.IO24].show_error(msg)
        #         self.show_view(Entity.IO24)
        #         return False

        return True

    # ============================== Debug ============================== #

    # ============================== Write to file ============================== #
    def _write_to_code(self):
        """
        Writes all the data from the controllers to new project
        """
        if not self._is_app_valid():
            print("not valid")
            return

        if Var.AUTHORITY == Authority.NTA:
            create_nta_project(setup_manager.get_all_data(self.controllers))
        elif Var.AUTHORITY == Authority.JERUSALEM:
            create_jerusalem_project(setup_manager.get_all_data(self.controllers))
        print("valid")

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #































    # ============================== CRUD ============================== #



    # ============================== Logic ============================== #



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
    #     pass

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





