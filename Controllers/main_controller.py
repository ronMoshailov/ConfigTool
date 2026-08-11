from PyQt6.QtWidgets import QMessageBox, QMainWindow, QDialog, QTextEdit, QVBoxLayout

from Managers.builder import SetupBuilder
from Managers.display_manager import DisplayManager
from Managers.path_manager import PathManager
from Utilities.enums import *
from Utilities.exceptions import InvalidMoveName, DuplicateMoveError
from Utilities.style import main_window_style
from Utilities.variables import Var


class MainController:
    def __init__(self):
        # =============== Build =============== #
        self.models             = SetupBuilder.build_models()                               # create all models
        self.views              = SetupBuilder.build_views()                                # create all views
        self.controllers        = SetupBuilder.build_controllers(self.models, self.views)   # create all controllers

        self.path_manager       = PathManager()                                             # create path manager
        self.display_manager    = DisplayManager(self.controllers)                          # create display manager

        self._set_all_methods()                                                              # set all methods

        self.is_initialized     = False

        # =============== Root Widget =============== #
        self.root = QMainWindow()
        self.root.setWindowTitle("Config Tool")
        self.root.setCentralWidget(self.views["main"])
        self.root.setStyleSheet(main_window_style)
        self.root.show()
        self.root.showMaximized()  # show in full-screen

    def show_view(self, act):
        # Initialize app
        if act == "init":
            if self._initialize_app():
                Var.AUTHORITY = self.views["navigator"].authority_combo.currentData()
                self.views["navigator"].authority_combo.setDisabled(True)
                self.display_manager.show("settings")
            return

        if not self.is_initialized:
            return

        # Check if the project initialized
        if self.path_manager.path_project is None:
            self.views["main"].show_error("פרויקט לא מאותחל")
            return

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
        This method rename the move's name from all the relevant controllers
        :param old_name: The old name of the move
        :param new_name: The new name of the move
        :return: None
        """
        try:
            # self.controllers["move"].rename_move(old_name, new_name)  # must be first
            # self.controllers["matrix"].rename_move(old_name, new_name)
            # self.controllers["sk"].rename_move(old_name, new_name)
            # self.controllers["detector"].rename_move(old_name, new_name)
            # self.controllers["image"].rename_move(old_name, new_name)
            # self.controllers["phue"].rename_move(old_name, new_name)
            pass
        except (InvalidMoveName, DuplicateMoveError):
            return

    def global_remove_move(self, move_name):
        """
        This method removes the move from all the relevant controllers
        :param move_name: The name of the move
        :return: None
        """
        # self.detector_model.remove_move(move_name)
        # self.controllers["image"].remove_move(move_name)
        # self.controllers["phue"].remove_move(move_name)
        # self.controllers["matrix"].remove_move(move_name)
        # self.controllers["sk"].remove_move(move_name)
        # self.controllers["detector"].remove_move(move_name)
        pass

    # ============================== Logic ============================== #
    def start_new_project(self):
        """
        This method starts a new empty project
        :return: None
        """
        reply = QMessageBox.question(self.views["main"], "אישור", "האם אתה בטוח?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No           # default
        )

        if reply == QMessageBox.StandardButton.No:
            return

        self.path_manager.path_project              = True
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
        self.is_initialized = True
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
        self.path_manager.path_project          = None
        # self.views["schedule"].is_copy_sunday       = True
        self.views["navigator"].authority_combo.setDisabled(False)
        self.is_initialized = False
        QMessageBox.information(self.views["main"],"פרויקט חדש","הפרויקט נסגר")
        pass

    # ============================== Write to file ============================== #
    def write_to_code(self):
        """
        This method writes all the data from the controllers to new project
        :return: None
        """
        if not self._is_app_valid():
            return

        if not self.path_manager.create_project(self.root):
            return

        # self.write_phase_imports()
        # WriteDataManager.write_phase_imports(self.path_manager.path_init_tk1_dst, self.controllers["image"].get_all_images())

        self.controllers["settings"].write_settings_to_project(self.path_manager.path_init_dst)
        # self.controllers["move"].write_moves_to_project(self.path_manager.path_tk1_dst, self.path_manager.path_init_tk1_dst)
        # self.controllers["matrix"].write_matrix_to_file(self.path_manager.path_init_tk1_dst)
        # self.controllers["sk"].write_to_file(self.path_manager.path_init_dst)
        # self.controllers["schedule"].write_to_file(self.path_manager.path_init_tk1_dst)
        # self.controllers["image"].write_to_file(self.path_manager.path_tk1_dst, self.path_manager.path_init_tk1_dst, self.path_manager.path_phase_folder_dst)
        # self.controllers["phue"].write_to_file(self.path_manager.path_tk1_dst, self.path_manager.path_init_tk1_dst, self.path_manager.path_phue_folder_dst)
        # self.controllers["detector"].write_to_file(self.path_manager.path_init_tk1_dst, self.path_manager.path_tk1_dst)

        # WriteDataManager.write_json(self.path_manager.path_json_dst)
        #
        # if Var.AUTHORITY is Authority.TEL_AVIV:
        #     self.controllers["parameters_ta"].write_to_file(self.path_manager.path_parameters_ta_dst, self.path_manager.path_init_tk1_dst, self.controllers["image"].fetch_images_by_sp())
        #     WriteDataManager.write_ta_docs(self.path_manager)

    # ============================== Inner methods ============================== #
    def _is_app_valid(self):
        """
        This method checks if the data in all the application is valid.
        :return: True if the data is valid, False otherwise.
        """
        # if not self.controllers["matrix"].is_matrix_valid():
        #     self.show_view("matrix")
        #     return False
        #
        # if not self.controllers["phue"].is_names_valid():
        #     self.show_view("phue")
        #     return False
        #
        # if not self.controllers["image"].is_sp_valid():
        #     self.show_view("image")
        #     return False
        #
        # if not self.controllers["detector"].is_detectors_valid():
        #     self.show_view("detector")
        #     return False
        return True

    def _reset_models(self):
        """
        This method resets all the models in the app
        :return: None
        """
        for controller in self.controllers.values():
            controller.reset()

    def _initialize_app(self):
        # Set Project Path
        if not self.path_manager.set_folder_path():
            self.views["main"].show_error("לא נבחרה תיקייה")
            return False

        # Reset
        self._reset_models()

        # Initialize Controllers
        # self.path_manager.set_files_path(self.models["phue"].phue_paths)
        self.controllers["settings"].init_model(self.path_manager.path_init_src)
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
        self.is_initialized = True
        return True

    def _set_all_methods(self):
        """
        This method set all the methods between the controllers and main controller
        :return: None
        """
        SetupBuilder.connect_controllers_methods(self.controllers)

        # self.controllers["move"].view.rename_move_method    = self.rename_move
        # self.controllers["move"].global_remove_move         = self.global_remove_move
        self.views["navigator"].write_to_code_method        = self.write_to_code
        self.views["navigator"].show_view_method            = self.show_view
        self.views["navigator"].start_new_project_method    = self.start_new_project
        self.views["navigator"].close_project_method        = self.close_project
        self.views["navigator"].print_all_method            = self.print_all

    # ============================== Debug ============================== #
    def print_all(self):
        """
        This method prints all the data for the window.
        :return: None
        """
        if not self.is_initialized:
            return

        out = ["\n============================== App =============================="]
        out.append(f"Var.AUTHORITY: {Var.AUTHORITY.value}")

        # out.append("\n============================== Moves ==============================")
        # if self.models["move"].is_empty():
        #     out.append(f"Moves model is empty!!!!!")
        # else:
        #     for move in self.models["move"].all_moves:
        #         out.append(
        #             f"name: {move.name:<5}, move_type: {move.type:<25}, is_main: {move.is_main:<8}, min_green: {move.min_green:<3}")
        #
        out.append("\n============================== Settings ==============================")
        if self.models["settings"].is_empty():
            out.append(f"Settings model is empty!!!!!")
        else:
            junction_num = self.models["settings"].junction_num
            junction_name = self.models["settings"].junction_name
            version = self.models["settings"].version
            first_ext = self.models["settings"].first_ext

            out.append(f"junction_num: {junction_num:<5}\n")
            out.append(f"junction_name: {junction_name:<25}\n")
            out.append(f"version: {version:<8}\n")
            out.append(f"first_ext: {first_ext:<3}\n")

            for h in self.models["settings"].history:
                date, author = h
                out.append(f"date: {date:<5}, author: {author:<25}")

        # out.append("\n============================== Matrix ==============================")
        # if self.models["matrix"].is_empty():
        #     out.append(f"Matrix model is empty!!!!!")
        # else:
        #     for cell in self.models["matrix"].all_cells:
        #         out.append(f"out: {cell.move_out:<5}, in: {cell.move_in:<5}, wait: {cell.wait_time:<5}")
        #
        # out.append("\n============================== SK ==============================")
        # if self.models["sk"].is_empty():
        #     out.append(f"SK model is empty!!!!!")
        # else:
        #     for sk_card in self.models["sk"].sk_list:
        #         out.append(f"----------------------------- sk:{sk_card.card_number} -----------------------------")
        #         for channel in sk_card.all_channels:
        #             out.append(
        #                 f"name: {channel.name:<5}, color: {channel.color:<10}, channel: {channel.channel:<5}, is_comment: {channel.is_comment}")
        #         out.append("")
        #
        # out.append("\n============================== Detector ==============================")
        # if self.models["detector"].is_empty():
        #     out.append(f"Detector model is empty!!!!!")
        # else:
        #     for detector in self.models["detector"].all_detectors:
        #         out.append(
        #             f"var_name: {detector.var_name:<5}, class_name: {detector.class_name:<10}, datector_name: {detector.datector_name:<5}, move_name: {detector.move_name:<10}, ext_unit: {detector.ext_unit:<10}")
        #
        # out.append("\n============================== Schedule ==============================")
        # if self.models["schedule"].is_empty():
        #     out.append(f"Schedule model is empty!!!!!")
        # else:
        #     for schedule_table in self.models["schedule"].all_schedule_tables:
        #         out.append(f"----- table: {schedule_table.table_num} -----")
        #         for cell in schedule_table.cell_list:
        #             out.append(f"hour: {cell.hour:<5}, minute: {cell.minute:<5}, program_num: {cell.prog_num:<5}")
        #
        # out.append("\n============================== Image ==============================")
        # if self.models["image"].is_empty():
        #     out.append(f"Image model is empty!!!!!")
        # else:
        #     for image in self.models["image"].all_images:
        #         if image.image_name == 'A':
        #             out.append(
        #                 f"name: {image.image_name:<5}, number: {image.image_num:<5}, skeleton: {image.skeleton:<5}, is_police: {image.is_police:<5}")
        #         else:
        #             out.append(
        #                 f"name: {image.image_name:<5}, number: {image.image_num:<5}, skeleton: {image.skeleton:<5}, sp: {image.sp:<5}, is_police: {image.is_police:<5}")
        #         move_str = ", ".join(image.move_names_list)
        #         out.append(f"moves: {move_str}\n")
        #
        # out.append("\n============================== Phue ==============================")
        # if self.models["phue"].is_empty():
        #     out.append(f"Phue model is empty!!!!!")
        # else:
        #     for phue in self.models["phue"].all_phue:
        #         out.append(f"{phue.image_out:<4} → {phue.image_in:<4}, length: {phue.length:<3}")
        #         for tran in phue.transitions:
        #             out.append(f"move: {tran.move_name:<4}, state: {tran.state:<5}, duration: {tran.duration:<5}")
        #         out.append("")
        #
        # out.append("\n============================== Parameters ==============================")
        # if self.models["parameters_ta"].is_empty():
        #     out.append(f"Parameters TA model is empty!!!!!")
        # else:
        #     for parameter in self.models["parameters_ta"].parameters:
        #         out.append(f"Program number: {parameter.program_number:<4}")
        #         min_str = ""
        #         for min_param in parameter.min_list:
        #             min_str += f"{min_param:<4}"
        #         out.append(f"Min: {min_str}")
        #         max_str = ""
        #         for max_param in parameter.max_list:
        #             max_str += f"{max_param:<4}"
        #         out.append(f"Max: {max_str}")
        #         type_str = ""
        #         for type_param in parameter.type_list:
        #             type_str += f"{type_param:<4}"
        #         out.append(f"Type: {type_str}")
        #
        #         out.append(f"str: {parameter.str:<4}")
        #         out.append(f"cycle: {parameter.cycle:<4}")
        #         out.append("")

        text_to_show = "\n".join(out)

        # create window for the data
        dialog = QDialog(self.root)
        dialog.setWindowTitle("Print All Output")
        dialog.resize(800, 600)

        text_edit = QTextEdit()
        text_edit.setReadOnly(True)
        text_edit.setText(text_to_show)

        layout = QVBoxLayout()
        layout.addWidget(text_edit)

        dialog.setLayout(layout)
        dialog.exec()
