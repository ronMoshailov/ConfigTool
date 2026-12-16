from Controllers.base_controller import BaseController
from Modules.Constants.enums import Authority
from Modules.Constants.variables import Var
from Modules.CreateProjects import create_jerusalem_project
from Modules.Services import create_code
from Modules.Services.exceptions import DuplicateImageName, EmptyImageListMovesName, DuplicateImageNumber


class ImageController(BaseController):
    """
    Controller for the images (stages) screen.

    Connects the images view to the images model: handles adding, removing
    and editing images, assigning moves to images, validation, generating
    the images code and exporting project files.
    """

    def __init__(self, view, model):
        """
        Initialize the controller and bind the view callbacks to the controller methods.

        :param view: The images view
        :param model: The images model
        """
        super().__init__(view, model)
        # Set View Methods
        self.view.add_image_method                  = self.add_image
        self.view.remove_image_method               = self.remove_image
        self.view.update_stop_point_method          = self.update_stop_point
        self.view.update_skeleton_method            = self.update_skeleton
        self.view.update_image_number_method        = self.update_image_number
        self.view.update_move_assignment_method     = self.update_move_assignment
        self.view.get_code_method                   = self.get_code
        self.view.export_method                     = self.export_files

        # Controller Methods
        self.get_all_moves_names_method = None
        self.update_move_main_method = None

    def show_view(self) -> None:
        """
        Refresh the view with the current model data and the list of all move names.

        Note: get_all_moves_names_method must be set before calling this method.
        """
        self.view.show_view(self.get_model_data(), self.get_all_moves_names_method())

    # def is_locally_valid(self) -> bool:
    #     """
    #     Check that the images data in the model is valid.
    #
    #     If the data is invalid, an error is shown in the view and the view is refreshed.
    #
    #     :return: True if the data is valid, False otherwise
    #     """
    #     try:
    #         self.model.is_valid()
    #         return True
    #     except (EmptyImageListMovesName, DuplicateImageNumber) as e:
    #         self.view.show_error(str(e))
    #         self.show_view()
    #         return False

    # ============================== CRUD ============================== #
    def add_image(self, name: str) -> None:
        """
        Add a new image to the model and refresh the view.

        If an image with the same name already exists, an error is shown
        in the view and the view is not refreshed.

        :param name: The name of the new image
        """
        try:
            self.model.add_new_image(name)
        except DuplicateImageName as e:
            self.view.show_error(str(e))
            return
        self.show_view()

    def add_xml_data(self, data):
        """
        Load images and their move assignments from XML data into the model.

        Duplicate image names are skipped (printed to the console), but their
        moves are still assigned to the existing image. The view is not refreshed.

        :param data: Iterable of (image_name, moves) pairs, where moves is a list of move names
        """
        for name, moves in data:
            try:
                self.model.add_new_image(name)
            except DuplicateImageName as e:
                print(str(e))
            for m in moves:
                self.model.update_move_assignment(name, m)

    def update_ext(self, image_name, type_text, is_min_nax):
        """
        Update the extension settings of an image.

        :param image_name: The name of the image
        :param type_text: The extension type, as text
        :param is_min_nax: Whether the value is a min or max extension
        """
        self.model.update_ext(image_name, type_text, is_min_nax)

    def add_json_data(self, data: list[dict]) -> None:
        """
        Load images from JSON data into the model.

        Each item must contain the keys: "name", "length", "sp" and "sg".
        Moves whose name starts with "B" (blinkers) are not assigned.
        The view is not refreshed.

        :param data: List of image dictionaries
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
        Get the names of all images in the model.

        :return: List of image names
        """
        return self.model.get_all_images_names()

    def update_stop_point(self, image_name:str, sp:str) -> None:
        """
        Update the stop point of an image and refresh the view.

        :param image_name: The name of the image
        :param sp: The new stop point (converted to int)
        :raises ValueError: If sp is not a valid integer
        """
        self.model.set_sp(image_name, int(sp))
        self.show_view()

    def update_skeleton(self, image_name:str, skeleton:str) -> None:
        """
        Update the skeleton number of an image and refresh the view.

        :param image_name: The name of the image
        :param skeleton: The new skeleton number (converted to int)
        :raises ValueError: If skeleton is not a valid integer
        """
        self.model.set_skeleton(image_name, int(skeleton))
        self.show_view()

    def update_image_number(self, image_name:str, image_num:str) -> None:
        """
        Update the number of an image and refresh the view.

        :param image_name: The name of the image
        :param image_num: The new image number (converted to int)
        :raises ValueError: If image_num is not a valid integer
        """
        self.model.set_image_number(image_name, int(image_num))
        self.show_view()

    def update_move_assignment(self, image_name:str, move_name:str) -> None:
        """
        Toggle the assignment of a move to an image and refresh the view.

        If the move is assigned to the image it is removed, otherwise it is added.

        :param image_name: The name of the image
        :param move_name: The name of the move
        """
        self.model.update_move_assignment(image_name, move_name)
        self.show_view()

    def remove_image(self, name:str) -> None:
        """
        Remove the image with the given name from the model and refresh the view.

        :param name: The name of the image
        """
        self.model.remove_image(name)
        self.show_view()

    # ============================== Logic ============================== #
    def get_code(self):
        """
        Generate the images code (declarations and initialization)
        and show it in a window.
        """
        code2 = create_code.get_stage_tk1_code(self.get_model_data())
        codeA, codeStage = create_code.get_stage_init_tk1_code(self.get_model_data(), sp_flag=False)

        code = code2
        code.append("\n\n\n\n")
        code.append(codeA)
        code.extend("".join(map(str, codeStage)))

        self.view.display_window(code)

    def export_files(self):
        """
        Export the images data to project files, according to the current authority.

        Currently supported only for Authority.JERUSALEM; for other authorities nothing is exported.
        """
        if Var.AUTHORITY == Authority.JERUSALEM:
            create_jerusalem_project.create_stages(self.get_model_data())

    # ============================== Validation ============================== #

    # ============================== Debug ============================== #
    def add_image_debug(self, name: str) -> None:
        """
        Add a new image to the model without refreshing the view.
        Used for debugging.

        :param name: The name of the new image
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





