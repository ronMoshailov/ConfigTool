from Utilities.exceptions import DuplicateMoveError, DuplicatePhueError
from Managers.load_data_manager import LoadDataManager
from Managers.write_data_manager import WriteDataManager
from Utilities.variables import Var


class PhueController:

    def __init__(self, view, model):
        # Fields
        self.view               = view
        self.model              = model

        # Data
        self.all_images         = None
        self.all_moves_names    = None

        # Set View Methods
        self.view.add_phue_method                   = self.add_phue
        self.view.add_transition_method             = self.add_transition
        self.view.remove_phue_method                = self.remove_phue
        self.view.remove_transition_method          = self.remove_transition
        self.view.update_transition_move_method     = self.update_transition_move
        self.view.update_color_method               = self.update_color
        self.view.update_duration_method            = self.update_duration
        self.view.update_phue_len_method            = self.update_phue_len

        # Controller Methods
        self.get_all_moves_names_method = None
        self.get_all_image_names_method = None

    # def init_model(self, phue_paths, path_init_tk1): # self.phue_model.phue_paths, self.path_init_tk1
    #
    #     data = LoadDataManager.load_phue_data(phue_paths)
    #     for img_out, img_in, transitions_data in data:
    #         transitions = []
    #         for move, state, time in transitions_data:
    #             transition = self.model.create_new_transition(move, state, time)
    #             transitions.append(transition)
    #         try:
    #             self.model.create_new_phue(img_out, img_in, 0, transitions)
    #         except DuplicatePhueError as e:
    #             self.view.show_error(f"נמצא אותו מעבר פעמיים ולכן השני דולג (מצב שלא אמור היה להתקיים)")
    #
    #     data = LoadDataManager.load_phue_length(path_init_tk1)
    #     for img_out, img_in, length in data:
    #         self.model.set_phue_len(img_out, img_in, length)

    def show_view(self):
        self.view.show_view(self.model.get_data(), self.get_all_image_names_method(), self.get_all_moves_names_method())

    def hide_view(self):
        self.view.hide_view()

    # ============================== CRUD ============================== #
    def add_phue(self, img_out, img_in):
        """
        This method add new phue to the model
        """
        if img_out == "-" or img_in == "-":
            return
        # add the new phue
        try:
            self.model.create_new_phue(img_out, img_in, 0, [])
            print(f"new phue: {img_out} -> {img_in}")
            # refresh the view
            if not Var.IS_DEBUGGING:
                self.show_view()

        except DuplicatePhueError as e:
            self.view.show_error(str(e))


    def add_transition(self, img_out, img_in):
        """
        This method add new transition to the phue
        """
        self.model.add_transition(img_out, img_in)
        print(f"new transition: {img_out} -> {img_in}")
        if not Var.IS_DEBUGGING:
            self.show_view()

    def remove_phue(self, img_out, img_in):
        """
        This method remove phue from the model
        """
        self.model.remove_phue(img_out, img_in)
        self.show_view()

    def remove_transition(self, img_out, img_in, move_name):
        """
        This method removes transition from a phue
        """
        self.model.remove_transition(img_out, img_in, move_name)
        self.show_view()

    def remove_move(self, move_name):
        # Used By Main Controller
        """
        This method remove all transitions that has the same 'move_name'
        """
        self.model.remove_move(move_name)

    def update_transition_move(self, image_out, image_in, old_name, new_name):
        """
        This method update the transition move
        """
        try:
            self.model.set_transition_move(image_out, image_in, old_name, new_name)
            self.show_view()
        except DuplicateMoveError as e:
            self.view.show_error(str(e))
            # QMessageBox.critical(self.view, "שגיאה", f"{e}")
            self.show_view()

    def update_duration(self, img_out, img_in, move_name, duration):
        """
        This method set a new value for the duration
        """
        if '-' in duration:
            first, second = duration.split("-")
            first = int(first)
            second = int(second)
            value = first - second
        else:
            value = int(duration)

        self.model.set_duration(img_out, img_in, move_name, value)
        self.show_view()

    def update_color(self, img_out, img_in, move_name):
        """
        This method swap the value for the color
        """
        self.model.swap_move_color(img_out, img_in, move_name)
        self.show_view()

    def update_phue_len(self, img_out, img_in, new_len):
        """
        This method set a new value for the phue length
        """
        self.model.set_phue_len(img_out, img_in, int(new_len))

    # ============================== Logic ============================== #
    def reset(self):
        # Used By Main Controller
        """
        This method clear all the data in the model
        """
        self.model.reset_phue_model()

    def rename_move(self, old_name, new_name):
        # Used By Main Controller
        """
        This method rename a move in all the cells
        """
        self.model.rename_move(old_name, new_name)

    def is_names_valid(self):
        """
        This method check if the names contain "-"
        """
        if not self.model.is_names_valid():
            self.view.show_error("המעברים כוללים שם מופע לא תקין")
            # QMessageBox.critical(self.view, "הודעה", "המעברים כוללים שם מופע לא תקין")
            return False
        return True

    # ============================== Write To File ============================== #
    # def write_to_file(self, tk1_dst, init_tk1_dst, phue_folder_dst):
    #     # create files
    #     WriteDataManager.create_phue_file_code(self.model.all_phue, phue_folder_dst)
    #
    #     code = WriteDataManager.create_phue_init_tk1_code(init_tk1_dst, self.model.all_phue)
    #     WriteDataManager.write_code(init_tk1_dst, code)
    #
    #     code = WriteDataManager.create_phue_tk1_code(tk1_dst, self.model.all_phue)
    #     WriteDataManager.write_code(tk1_dst, code)

