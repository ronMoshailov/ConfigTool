from Controllers.base_controller import BaseController
from Modules.Constants.enums import DetectorType
from Modules.Services import create_code
from Modules.Services.exceptions import DuplicateMoveError



class DetectorController(BaseController):
    """
    Controller for the detectors screen.

    Connects the detectors view to the detectors model: handles adding, removing
    and editing detectors, refreshes the view after changes, and generates the
    detectors code for display.
    """

    def __init__(self, view, model):
        """
        Initialize the controller and bind the view callbacks to the controller methods.

        :param view: The detectors view
        :param model: The detectors model
        """
        super().__init__(view, model)

        # Set View Methods
        self.view.add_detector_method = self.add_detector #
        self.view.remove_detector_method = self.remove_detector
        self.view.update_variable_name_method = self.update_variable_name
        self.view.update_detector_type_method = self.update_detector_type
        self.view.update_move_name_method = self.update_move_name
        self.view.update_detector_name_method = self.update_detector_name
        self.view.update_ext_unit_method = self.update_ext_unit
        self.view.get_code_method = self.display_code

        # Controller Methods
        self.get_all_moves_names_method = None

    def show_view(self) -> None:
        """
        Refresh the view with the current model data and the list of all move names.

        Note: get_all_moves_names_method must be set before calling this method.
        """
        self.view.show_view(self.get_model_data(), self.get_all_moves_names_method())


    # ============================== CRUD ============================== #
    def add_detector(self, var_name: str = "Variable Name", class_name: DetectorType = DetectorType.D, detector_name: str = "Detector Name", move_name: str = "-", ext_unit: int = 0):
        """
        Add a new detector to the model and refresh the view.

        If a detector with the same variable name already exists, an error is shown
        in the view instead.

        :param var_name: The variable name of the detector
        :param class_name: The detector type
        :param detector_name: The display name of the detector
        :param move_name: The name of the move the detector belongs to ("-" for none)
        :param ext_unit: The extension unit value
        """
        try:
            self.model.add_new_detector(var_name=var_name, class_name=class_name, detector_name=detector_name, move_name=move_name, ext_unit=ext_unit)
            print("Added new detector to the model")
        except DuplicateMoveError as e:
            self.view.show_error(str(e))

        self.show_view()

    def add_json_data(self, json_data: list[dict]) -> None:
        """
        Load detectors from JSON data into the model.

        Each item must contain the keys: "var_name", "type", "name" and "sg".
        The view is not refreshed.

        :param json_data: List of detector dictionaries
        """
        for detector in json_data:
            self.model.add_new_detector(var_name=detector["var_name"], class_name=detector["type"], detector_name=detector["name"], move_name=detector["sg"])

    def get_detectors_names(self):
        """
        Get the names of all detectors in the model.

        :return: List of detector names
        """
        return self.model.get_detectors_names()

    def get_detector_by_name(self, name: str):
        """
        Get a detector from the model by its name.

        :param name: The name of the detector
        :return: The matching detector
        """
        return self.model.get_detector_by_name(name)

    def update_variable_name(self, old_var_name: str, new_var_name: str) -> None:
        """
        Update the variable name of a detector and refresh the view.

        :param old_var_name: Old variable name to replace
        :param new_var_name: New variable name
        """
        self.model.set_variable_name(old_var_name, new_var_name)
        self.show_view()

    def update_detector_type(self, new_value: str, variable_name: str) -> None:
        """
        Update the type of a detector.

        :param new_value: The new type, as displayed in the view (converted to DetectorType)
        :param variable_name: The variable name of the detector
        """
        new_type = DetectorType.get_key_by_value(new_value)
        self.model.set_detector_type(new_type, variable_name)

    def update_detector_name(self, variable_name: str, new_value: str) -> None:
        """
        Update the display name of a detector.

        :param variable_name: The variable name of the detector
        :param new_value: The new detector name
        """
        self.model.set_detector_name(variable_name, new_value)

    def update_move_name(self, new_value: str, variable_name: str) -> None:
        """
        Update the move a detector belongs to.

        :param new_value: The new move name
        :param variable_name: The variable name of the detector
        """
        self.model.set_move_name(new_value, variable_name)

    def update_ext_unit(self, variable_name: str, value: str) -> None:
        """
        Update the extension unit of a detector.

        :param variable_name: The variable name of the detector
        :param value: The new extension unit value (converted to int)
        :raises ValueError: If value is not a valid integer
        """
        self.model.set_ext_unit(variable_name, int(value))

    def remove_detector(self, variable_name: str) -> None:
        """
        Remove the detector with the given variable name from the model and refresh the view.

        :param variable_name: The variable name of the detector
        """
        self.model.remove_detector(variable_name)
        self.show_view()

    # ============================== Logic ============================== #
    def display_code(self):
        """
        Generate the detectors code (declarations, initialization and gap)
        and show it in a dialog.
        """
        declaration_code    = create_code.get_detectors_tk1_code(self.get_model_data())
        initialization_code = create_code.get_detectors_init_tk1_code(self.get_model_data())
        gap_code            = create_code.get_detectors_init_tk1_code(self.get_model_data())

        code = []

        code.append(f"Declarations:\n")
        code.extend(declaration_code)
        code.append(f"\n\n")
        code.append(f"Initialization:\n")
        code.extend(initialization_code)
        code.append(f"\n\n")
        code.append(f"Gap:\n")
        code.extend(gap_code)

        if isinstance(code, list):
            code = "".join(code)

        self.view.display_dialog(code)

    # ============================== Debug ============================== #
    def add_detector_debug(self, var_name:str, class_name:DetectorType, detector_name:str, move_name:str, ext_unit:int):
        """
        Add a new detector to the model without refreshing the view.
        Used for debugging.

        :param var_name: The variable name of the detector
        :param class_name: The detector type
        :param detector_name: The display name of the detector
        :param move_name: The name of the move the detector belongs to
        :param ext_unit: The extension unit value
        """
        self.model.add_new_detector(var_name=var_name, class_name=class_name, detector_name=detector_name, move_name=move_name, ext_unit=ext_unit)
        print(f"Detector added: var_name={var_name}, class_name={class_name}, detector_name={detector_name}, move_name={move_name}, ext_unit={ext_unit}")






































    # def init_model(self, path):
    #     all_detectors = LoadDataManager.load_detectors_data(path)
    #
    #     for var_name, class_name, detector_name, move_name in all_detectors:
    #         try:
    #             self.model.add_new_detector(var_name=var_name, class_name=class_name, detector_name=detector_name,
    #                                     move_name=move_name, ext_unit=0)
    #         except DuplicateMoveError as e:
    #             self.view.show_error(str(e))



    # ============================== CRUD ============================== #



    # ============================== Logic ============================== #
    # def _convert_model_data(self) -> list[dict]:
    #     """
    #     This method convert the data from the model to dictionary.
    #     """
    #     formatted_data = []
    #
    #     for detector in self.model.all_detectors:
    #         detector_dict = {
    #             "var_name": detector.var_name,
    #             "class_name": detector.class_name,
    #             "datector_name": detector.datector_name,
    #             "move_name": detector.move_name,
    #             "ext_unit": detector.ext_unit
    #         }
    #
    #         formatted_data.append(detector_dict)
    #
    #     return formatted_data

    # ============================== Write To File ============================== #
    # def write_to_file(self, path_init_tk1, path_tk1):
    #     """
    #     This method write the data from the model to the project
    #     """
    #     all_ddetectors  = self.model.get_all_d_detectors()
    #     all_edetectors  = self.model.get_all_d_detectors()
    #     all_dedetectors = self.model.get_all_d_detectors()
    #     all_tpdetectors = self.model.get_all_d_detectors()
    #     all_qdetectors  = self.model.get_all_d_detectors()
    #
    #     if Var.AUTHORITY == Authority.TEL_AVIV:
    #         code = WriteDataManager.get_detectors_code_init_tk1_ta(path_init_tk1, self.model.all_detectors)
    #         WriteDataManager.write_code(path_init_tk1, code)
    #         code = WriteDataManager.get_detectors_code_tk1_ta(path_tk1, all_ddetectors, all_edetectors, all_dedetectors, all_tpdetectors, all_qdetectors)
    #         WriteDataManager.write_code(path_tk1, code)
    #
    #     elif Var.AUTHORITY == Authority.JERUSALEM:
    #         code = WriteDataManager.get_detectors_code_init_tk1_jerusalem(path_init_tk1, self.model.all_detectors)
    #         WriteDataManager.write_code(path_init_tk1, code)
    #         code = WriteDataManager.get_detectors_code_tk1_jerusalem(path_tk1, all_ddetectors, all_edetectors, all_dedetectors, all_tpdetectors, all_qdetectors)
    #         WriteDataManager.write_code(path_tk1, code)
    #     #
    #     elif Var.AUTHORITY == Authority.NETIVEI_ISRAEL_FALCON:
    #         code = WriteDataManager.get_detectors_code_init_tk1_maatz_falcon(path_init_tk1, self.model.all_detectors)
    #         WriteDataManager.write_code(path_init_tk1, code)
    #         # code = WriteDataManager.get_detectors_code_tk1_ta(path_tk1, all_ddetectors, all_edetectors, all_dedetectors, all_tpdetectors, all_qdetectors)
    #         # WriteDataManager.write_code(path_tk1, code)


