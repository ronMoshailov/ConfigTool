from PyQt6.QtWidgets import QDialog, QPlainTextEdit, QVBoxLayout

from Controllers.base_controller import BaseController
from Modules.Constants.enums import DetectorType
from Modules.Services.create_code import get_detectors_tk1_code, get_detectors_init_tk1_code
from Modules.Services.exceptions import DuplicateMoveError



class DetectorController(BaseController):
    def __init__(self, view, model):
        super().__init__(view, model)

        # Set View Methods
        self.view.add_detector_method = self.add_detector #
        self.view.remove_detector_method = self.remove_detector
        self.view.update_variable_name_method = self.update_variable_name
        self.view.update_detector_type_method = self.update_detector_type
        self.view.update_move_name_method = self.update_move_name
        self.view.update_detector_name_method = self.update_detector_name
        self.view.update_ext_unit_method = self.update_ext_unit
        self.view.get_code_method               = self.get_code

        # Controller Methods
        self.get_all_moves_names_method = None

    def show_view(self) -> None:
        self.view.show_view(self.get_model_data(), self.get_all_moves_names_method())

    def is_locally_valid(self) -> bool:
        try:
            self.model.is_data_valid()
            return True
        except Exception as e:
            self.view.show_error(str(e))
            return False

    # ============================== CRUD ============================== #
    def add_detector(self, var_name: str = "Variable Name", class_name: DetectorType = DetectorType.D, detector_name: str = "Detector Name", move_name: str = "-", ext_unit: int = 0):
        """
        Add new move to the model with default values
        """
        try:
            self.model.add_new_detector(var_name=var_name, class_name=class_name, detector_name=detector_name, move_name=move_name, ext_unit=ext_unit)
            print("Added new detector to the model")
        except DuplicateMoveError as e:
            self.view.show_error(str(e))

        self.show_view()

    def add_json_data(self, json_data: list[dict]) -> None:
        for detector in json_data:
            self.model.add_new_detector(var_name=detector["var_name"], class_name=detector["type"], detector_name=detector["name"], move_name=detector["sg"])

    def get_detectors_names(self):
        return self.model.get_detectors_names()

    def get_detector_by_name(self, name: str):
        return self.model.get_detector_by_name(name)

    def update_variable_name(self, old_var_name: str, new_var_name: str) -> None:
        """
        Update the variable name

        :param old_var_name: Old variable name to replace
        :param new_var_name: New variable name
        """
        self.model.set_variable_name(old_var_name, new_var_name)
        self.show_view()

    def update_detector_type(self, new_value: str, variable_name: str) -> None:
        """
        Update the variable name

        :param new_value:
        :param variable_name:
        """
        new_type = DetectorType.get_key_by_value(new_value)
        self.model.set_detector_type(new_type, variable_name)

    def update_detector_name(self, variable_name: str, new_value: str) -> None:
        """
        Update the name of the detector
        """
        self.model.set_detector_name(variable_name, new_value)

    def update_move_name(self, new_value: str, variable_name: str) -> None:
        """
        Update the variable name
        """
        self.model.set_move_name(new_value, variable_name)

    def update_ext_unit(self, variable_name: str, value: str) -> None:
        """
        Update the name of the detector
        """
        self.model.set_ext_unit(variable_name, int(value))

    def remove_detector(self, variable_name: str) -> None:
        """
        Remove the move with the same variable name from the model

        :param variable_name: The variable name of the detector
        """
        self.model.remove_detector(variable_name)
        self.show_view()

    # ============================== Logic ============================== #
    def get_code(self):
        declaration_code = get_detectors_tk1_code(self.get_model_data())
        initialization_code = get_detectors_init_tk1_code(self.get_model_data())
        gap_code = get_detectors_init_tk1_code(self.get_model_data())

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

        dialog = QDialog()
        dialog.setWindowTitle("קוד")
        dialog.resize(900, 650)

        text = QPlainTextEdit(code)
        text.setReadOnly(True)

        layout = QVBoxLayout(dialog)
        layout.addWidget(text)

        dialog.exec()

    # ============================== Debug ============================== #
    def add_detector_debug(self, var_name:str, class_name:DetectorType, detector_name:str, move_name:str, ext_unit:int):
        """
        Add new move to the model
        Used for debugging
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


