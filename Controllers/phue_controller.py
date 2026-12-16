from Controllers.base_controller import BaseController
from Modules.Constants.enums import TransitionState, Authority
from Modules.Constants.variables import Var
from Modules.CreateProjects import create_jerusalem_project
from Modules.Services.exceptions import DuplicateMoveError, DuplicatePhueError
from Modules.Services.graph_view import GraphWindow


class PhueController(BaseController):

    def __init__(self, view, model):
        super().__init__(view, model)
        # Fields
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
        self.view.show_flow_method                  = self.show_flow
        self.view.export_method                     = self.export_files

        # Controller Methods
        self.get_all_moves_names_method = None
        self.get_all_image_names_method = None

    def show_view(self) -> None:
        self.view.show_view(self.get_model_data(), self.get_all_image_names_method(), self.get_all_moves_names_method())

    # ============================== CRUD ============================== #
    def add_json_data(self, data: list[dict]):
        for t in data:
            self.model.create_new_phue(t["from"], t["to"])
            self.model.update_phue_len(t["from"], t["to"], t["length"])\

            for t2 in t["sg_off"]:
                self.model.add_new_transition(t["from"], t["to"])
                self.model.update_transition_move(t["from"], t["to"], "-", t2["sg"])
                self.model.set_color(t["from"], t["to"], t2["sg"], TransitionState.OFF)
                self.model.update_duration(t["from"], t["to"], t2["sg"], t2["time"])

            for t2 in t["sg_on"]:
                self.model.add_new_transition(t["from"], t["to"])
                self.model.update_transition_move(t["from"], t["to"], "-", t2["sg"])
                self.model.set_color(t["from"], t["to"], t2["sg"], TransitionState.ON)
                self.model.update_duration(t["from"], t["to"], t2["sg"], t2["time"])

    def add_xml_data(self, data):
        for item in data:
            move_out = item[0]
            move_in = item[1]
            duration = item[2]
            moves = item[3]

            try:
                self.model.create_new_phue(move_out, move_in)
                phue = self.model.get_phue(move_out, move_in)
                self.model.update_phue_len(move_out, move_in, duration)

                for name, time, op in moves:
                    if op == 'out':
                        phue.add_new_transition(name, TransitionState.OFF, time)
                    elif op == 'in':
                        phue.add_new_transition(name, TransitionState.ON, time)

            except DuplicatePhueError as e:
                print(str(e))




    # ======== Phue ======== #
    def add_phue(self, img_out, img_in):
        """
        Add new phue to the model
        """
        if img_out == "-" or img_in == "-":
            return
        try:
            self.model.create_new_phue(img_out, img_in)
        except DuplicatePhueError as e:
            self.view.show_error(str(e))

    def update_phue_len(self, img_out, img_in, new_len):
        """
        Set a new value to the phue length
        """
        self.model.update_phue_len(img_out, img_in, int(new_len))

    def remove_phue(self, img_out, img_in):
        """
        Remove phue from the model
        """
        self.model.remove_phue(img_out, img_in)
        self.show_view()

    # ===== Transition ===== #
    def add_transition(self, img_out, img_in):
        """
        This method add new transition to the phue
        """
        self.model.add_new_transition(img_out, img_in)
        self.show_view()

    def update_transition_move(self, image_out, image_in, old_name, new_name):
        """
        This method update the transition move
        """
        try:
            self.model.update_transition_move(image_out, image_in, old_name, new_name)
        except DuplicateMoveError as e:
            self.view.show_error(str(e))
        self.show_view()

    def update_color(self, img_out, img_in, move_name):
        """
        Swap the color for the transition
        """
        self.model.swap_color(img_out, img_in, move_name)
        self.show_view()

    def update_duration(self, img_out, img_in, move_name, duration):
        """
        Update a new value for the duration
        """
        value = int(duration)
        self.model.update_duration(img_out, img_in, move_name, value)
        self.show_view()

    def remove_transition(self, img_out, img_in, move_name):
        """
        Removes transition from a phue
        """
        self.model.remove_transition(img_out, img_in, move_name)
        self.show_view()

    # ============================== Logic ============================== #
    def show_flow(self):
        data = self.get_model_data()
        self.flow_window = GraphWindow(data, title="Flow")
        self.flow_window.show()

    def export_files(self):
        if Var.AUTHORITY == Authority.JERUSALEM:
            create_jerusalem_project.create_phues(self.get_model_data())


    # ============================== Validation ============================== #

    # ============================== Debug ============================== #
    def add_phue_debug(self, img_out, img_in):
        """
        Add new phue to the model
        Used for debugging
        """
        self.model.create_new_phue(img_out, img_in)
        print(f"The phue: {img_out} -> {img_in} added successfully to the model")

    def add_transition_debug(self, img_out, img_in, move_name):
        """
        This method add new transition to the phue
        """
        self.model.add_transition_debug(img_out, img_in, move_name)
        print(f"New transition added to {img_out} -> {img_in} ({move_name}) successfully")

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #

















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


    # ============================== CRUD ============================== #






    # ============================== Logic ============================== #
    # def is_names_valid(self):
    #     """
    #     This method check if the names contain "-"
    #     """
    #     if not self.model.is_names_valid():
    #         self.view.show_error("המעברים כוללים שם מופע לא תקין")
    #         # QMessageBox.critical(self.view, "הודעה", "המעברים כוללים שם מופע לא תקין")
    #         return False
    #     return True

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

