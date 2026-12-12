from PyQt6.QtWidgets import QDialog, QPlainTextEdit, QVBoxLayout

from Controllers.base_controller import BaseController
from Modules.Services.create_code import get_stage_init_tk1_code, get_stage_tk1_code
from Modules.Services.exceptions import DuplicateImageName, EmptyImageListMovesName, DuplicateImageNumber


class ImageController(BaseController):
    def __init__(self, view, model):
        super().__init__(view, model)
        # Set View Methods
        self.view.add_image_method                  = self.add_image
        self.view.remove_image_method               = self.remove_image
        self.view.update_stop_point_method          = self.update_stop_point
        self.view.update_skeleton_method            = self.update_skeleton
        self.view.update_image_number_method        = self.update_image_number
        self.view.update_move_assignment_method     = self.update_move_assignment
        self.view.get_code_method                   = self.get_code

        # Controller Methods
        self.get_all_moves_names_method = None
        self.update_move_main_method = None

    def show_view(self) -> None:
        self.view.show_view(self.get_model_data(), self.get_all_moves_names_method())

    def is_locally_valid(self) -> bool:
        try:
            self.model.is_valid()
            return True
        except (EmptyImageListMovesName, DuplicateImageNumber) as e:
            self.view.show_error(str(e))
            self.show_view()
            return False

    # ============================== CRUD ============================== #
    def add_image(self, name: str) -> None:
        """
        This method add new image to the model
        """
        try:
            self.model.add_new_image(name)
        except DuplicateImageName as e:
            self.view.show_error(str(e))
            return
        self.show_view()

    def add_xml_data(self, data):
        for name, moves in data:
            try:
                self.model.add_new_image(name)
            except DuplicateImageName as e:
                print(str(e))
            for m in moves:
                self.model.update_move_assignment(name, m)

    def update_ext(self, image_name, type_text, is_min_nax):
        self.model.update_ext(image_name, type_text, is_min_nax)

    def add_json_data(self, data: list[dict]) -> None:
        """
        Add data to the model from data that came from JSON
        """
        for image in data:
            self.model.add_new_image(image["name"])
            self.model.set_skeleton(image["name"], image["length"])
            self.model.set_sp(image["name"], image["sp"])
            for move in image["sg"]:
                if move.startswith("B"):
                    continue
                self.model.update_move_assignment(image["name"], move)

    def get_all_images_names(self) -> list[str]:
        """
        Return all names of the images
        """
        return self.model.get_all_images_names()

    def update_stop_point(self, image_name:str, sp:str) -> None:
        """
        Updates the stop point of the image
        """
        self.model.set_sp(image_name, int(sp))
        self.show_view()

    def update_skeleton(self, image_name:str, skeleton:str) -> None:
        """
        Updates the skeleton number of the image
        """
        self.model.set_skeleton(image_name, int(skeleton))
        self.show_view()

    def update_image_number(self, image_name:str, image_num:str) -> None:
        """
        Updates the image number of the image
        """
        self.model.set_image_number(image_name, int(image_num))
        self.show_view()

    def update_move_assignment(self, image_name:str, move_name:str) -> None:
        """
        Toggle the assignment of a move to the image
        """
        self.model.update_move_assignment(image_name, move_name)
        self.show_view()

    # ============================== Logic ============================== #
    def remove_image(self, name:str) -> None:
        """
        This method removes image from the model
        """
        self.model.remove_image(name)
        self.show_view()

    def get_code(self):
        code2 = get_stage_tk1_code(self.get_model_data())
        codeA, codeStage = get_stage_init_tk1_code(self.get_model_data(), sp_flag=False)

        code = code2
        code.append("\n\n\n\n")
        code.append(codeA)
        code.extend("".join(map(str, codeStage)))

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

    # ============================== Validation ============================== #

    # ============================== Debug ============================== #
    def add_image_debug(self, name: str) -> None:
        """
        Add new image to the model
        """
        self.model.add_new_image(name)
        print(f"The image {name} has been added to the model successfully")

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #











    # def init_model(self, path, all_moves_names):
    #     all_images_data = LoadDataManager.load_images_data(path, all_moves_names)
    #     for image_name, image_num, image_skeleton, image_sp, is_police, collection in all_images_data:
    #         self.model.new_image(image_name, image_num, image_skeleton, image_sp, is_police, collection)


    # ============================== CRUD ============================== #

    # def fetch_images_by_sp(self):
    #     # Used By Parameters ta Controller
    #     """
    #     This method fetch all the images from the model in the order of SP
    #     """
    #     return self.model.get_images_by_sp()

    # def get_all_images(self):
    #     return self.model.all_images




    # def get_sp_by_image(self, image_name:str):
    #     # Used By Parameters ta Controller
    #     """
    #     This method returns a stop point by the image name
    #     """
    #     return self.model.get_sp_by_image(image_name)


    # ============================== Logic ============================== #
    # def is_sp_valid(self):
    #     try:
    #         self.model.is_sp_valid()
    #         return True
    #     except InvalidImagesSP as e:
    #         self.view.show_error(str(e))
    #         return False

    # ============================== Validation ============================== #

    # ============================== Write To File ============================== #
    # def write_to_file(self, path_tk, path_init_tk, phase_folder_dst):
    #     """
    #     This method write the data from the model to the project
    #     """
    #     # create files
    #     WriteDataManager.create_images_file_code(phase_folder_dst, self.model.get_all_images_names())
    #
    #     # tk1.java
    #     code = WriteDataManager.create_image_tk1_code(path_tk, self.model.get_all_images_names())
    #     WriteDataManager.write_code(path_tk, code)
    #
    #     # init_tk1.java
    #     code = WriteDataManager.create_image_init_tk1_code(path_init_tk, self.model.all_images)
    #     WriteDataManager.write_code(path_init_tk, code)





