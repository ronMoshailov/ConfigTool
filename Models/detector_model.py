from Models.base_model import BaseModel
from Modules.Constants.enums import DetectorType
from Modules.Services.exceptions import DuplicateMoveError


class _Detector:
    def __init__(self, var_name: str, class_name: DetectorType, detector_name :str, move_name: str, ext_unit:int = 0):
        self.var_name       = var_name
        self.class_name     = class_name
        self.detector_name  = detector_name
        self.move_name      = move_name
        self.ext_unit       = ext_unit


class DetectorModel(BaseModel):
    def __init__(self):
        super().__init__()
        self.all_detectors = []

    # ============================== CRUD ============================== #
    def add_new_detector(self, var_name: str, class_name: DetectorType, detector_name :str, move_name: str = "", ext_unit:int = 0) -> None:
        """
        Add new detector to the model with the given parameters

        :param var_name: Variable name of the detector
        :param class_name: Type of the detector
        :param detector_name: Name of the detector
        :param move_name: Move name that the detector belong to
        :param ext_unit: unit time extension of the detector
        """
        if self.is_detector_exist(var_name):
            raise DuplicateMoveError(f"Detector \"{var_name}\" already exists")
        detector = _Detector(var_name, class_name, detector_name, move_name, ext_unit)
        self.all_detectors.append(detector)

    # def get_all_detectors(self):
    #     """
    #     This method return all the detectors in the model
    #     """
    #     return self.all_detectors

    # def get_all_d_detectors(self):
    #     """
    #     This method return all the detectors that are demand detector
    #     """
    #     return [detector for detector in self.all_detectors if detector.class_name == DetectorType.D]

    # def get_all_e_detectors(self):
    #     """
    #     This method return all the detectors that are extension detector
    #     """
    #     return [detector for detector in self.all_detectors if detector.class_name == DetectorType.E]

    # def get_all_de_detectors(self):
    #     """
    #     This method return all the detectors that are demand & extension detector
    #     """
    #     return [detector for detector in self.all_detectors if detector.class_name == DetectorType.DE]

    # def get_all_tp_detectors(self):
    #     """
    #     This method return all the detectors that are pedestrian detector
    #     """
    #     return [detector for detector in self.all_detectors if detector.class_name == DetectorType.TP]

    # def get_all_q_detectors(self):
    #     """
    #     This method return all the detectors that are queue detector
    #     """
    #     return [detector for detector in self.all_detectors if detector.class_name == DetectorType.Q]
    def get_detectors_names(self):
        return [d.detector_name for d in self.all_detectors]

    def set_variable_name(self, old_var_name: str, new_var_name: str) -> None:
        """
        Update the new variable name

        :param old_var_name: The previous variable name
        :param new_var_name: The new value of the variable name
        """
        detector = self._get_detector_by_var_name(old_var_name)
        if detector is None:
            return
        detector.var_name = new_var_name

    def set_detector_type(self, new_value: DetectorType, variable_name: str) -> None:
        """
        Update the new variable name

        :param variable_name: The variable name of the detector
        :param new_value: The new value of the type of the detector
        """
        detector = self._get_detector_by_var_name(variable_name)
        if detector is None:
            return
        detector.class_name = new_value

    def set_detector_name(self, variable_name: str, new_value: str) -> None:
        """
        Update new name for the detector

        :param variable_name: The variable name of the detector
        :param new_value: The new name of the detector
        """
        detector = self._get_detector_by_var_name(variable_name)
        if detector is None:
            return
        detector.detector_name = new_value

    def set_move_name(self, new_value: str, variable_name: str) -> None:
        """
        Update new move name that belong to the detector

        :param new_value: The new value of the move name
        :param variable_name: The variable name of the detector
        """
        detector = self._get_detector_by_var_name(variable_name)
        if detector is None:
            return
        detector.move_name = new_value

    def get_detector_by_name(self, name: str):
        for detector in self.all_detectors:
            if detector.detector_name == name:
                return detector
        return None

    def set_ext_unit(self, variable_name: str, new_value: int) -> None:
        """
        Update new value for the extension unit

        :param variable_name: The variable name of the detector
        :param new_value: The new value of the extension unit time
        """
        detector = self._get_detector_by_var_name(variable_name)
        if detector is None:
            return
        detector.ext_unit = new_value

    def remove_detector(self, var_name: str) -> None:
        """
        Remove a detector from the model

        :param var_name: The variable name of the detector
        """
        detector = self._get_detector_by_var_name(var_name)
        if detector is None:
            return
        self.all_detectors.remove(detector)

    # ============================== Logic ============================== #
    def is_detector_exist(self, var_name: str) -> bool:
        """
        Check if a detector already exists in the model

        :param var_name: The variable name of the detector
        """
        for detector in self.all_detectors:
            if detector.var_name == var_name:
                return True
        return False

    def _get_detector_by_var_name(self, var_name: str) -> DetectorType | None:
        """
        Search and return a detector that match with the given variable name

        :param var_name: The variable name of the detector
        """
        for detector in self.all_detectors:
            if detector.var_name == var_name:
                return detector
        return None

    def rename_move(self, old_name: str, new_name: str) -> None:
        """
        Rename the moves in the model

        :param old_name: The old name of the move
        :param new_name: The new name of the move
        """
        for detector in self.all_detectors:
            if detector.move_name == old_name:
                detector.move_name = new_name

    def reset_model(self) -> None:
        """
        Reset the data of the model
        """
        self.all_detectors.clear()

    def remove_move(self, move_name: str) -> None:
        """
        Remove a move name from all the detectors in the model

        :param move_name: The move name to remove
        """
        for detector in self.all_detectors:
            if detector.move_name == move_name:
                detector.move_name = ""

    def is_data_valid(self) -> None:
        """
        Check if all data are valid
        """
        for detector in self.all_detectors:
            if detector.move_name == "":
                raise Exception("גלאי ללא מופע")

    def is_empty(self) -> bool:
        """
        Check if the model has value
        """
        if not self.all_detectors:
            return True
        return False

    def get_data(self) -> list[dict]:
        """
        Convert the data from the model to dictionary.
        """
        formatted_data = []

        for detector in self.all_detectors:
            detector_dict = {
                "var_name": detector.var_name,
                "class_name": detector.class_name,
                "detector_name": detector.detector_name,
                "move_name": detector.move_name,
                "ext_unit": detector.ext_unit
            }
            formatted_data.append(detector_dict)

        return formatted_data


