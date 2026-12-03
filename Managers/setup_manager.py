from Controllers.parameters_jerusalem_controller import ParametersJerusalemController
from Controllers.parameters_nta_controller import ParametersNTAController
from Models.parameters_jerusalem_model import ParametersJerusalemModel
from Models.parameters_nta_model import ParametersNtaModel
from Modules.Constants.enums import Entity, Authority
from Modules.Constants.variables import Var
from View.image_view import ImageView
from View.io24_view import Io24View
from View.io64_view import Io64View
from View.main_view import MainView
from View.matrix_view import MatrixView
from View.navigator_view import NavigatorView
from View.detector_view import DetectorView
from View.move_view import MoveView
from View.parameters_jerusalem_view import ParametersJerusalemView
from View.parameters_nta_view import ParametersNTAView
from View.phue_view import PhueView
from View.schedule_view import ScheduleView
from View.settings_view import SettingsView
from View.sk_view import SkView

from Models.detector_model import DetectorModel
from Models.image_model import ImageModel
from Models.matrix_model import MatrixModel
from Models.move_model import MoveModel
from Models.phue_model import PhueModel
from Models.schedule_model import ScheduleModel
from Models.settings_model import SettingsModel
from Models.sk_model import SkModel
from Models.io64_model import Io64Model
from Models.io24_model import Io24Model

from Controllers.detector_controller import DetectorController
from Controllers.image_controller import ImageController
from Controllers.matrix_controller import MatrixController
from Controllers.move_controller import MoveController
from Controllers.phue_controller import PhueController
from Controllers.schedule_controller import ScheduleController
from Controllers.settings_controller import SettingsController
from Controllers.sk_controller import SkController
from Controllers.io64_controller import Io64Controller
from Controllers.io24_controller import Io24Controller


class SetupManager:
    """
    This class build all the models, views and controllers.
    This class set methods from each one to others.
    """

    @staticmethod
    def build_models():
        """
        This method build all the models and return them as a dictionary.
        """
        return {Entity.SETTINGS: SettingsModel(),
                Entity.SIGNAL_GROUP: MoveModel(),
                Entity.MATRIX: MatrixModel(),
                Entity.SK: SkModel(),
                Entity.IO24: Io24Model(),
                Entity.IO64: Io64Model(),
                Entity.DETECTOR: DetectorModel(),
                Entity.SCHEDULE: ScheduleModel(),
                Entity.IMAGE: ImageModel(),
                Entity.PHUE: PhueModel(),
                Entity.PARAM_NTA: ParametersNtaModel(),
                Entity.PARAM_JERUSALEM: ParametersJerusalemModel(),
                # "parameters_ta": ParametersTaModel(),
                }

    @staticmethod
    def build_views():
        """
        This method build all the views and return them as a dictionary.
        """
        views = {Entity.SETTINGS: SettingsView(),
                 Entity.SIGNAL_GROUP: MoveView(),
                 Entity.MATRIX: MatrixView(),
                 Entity.SK: SkView(),
                 Entity.IO24: Io24View(),
                 Entity.IO64: Io64View(),
                 Entity.DETECTOR: DetectorView(),
                 Entity.SCHEDULE: ScheduleView(),
                 Entity.IMAGE: ImageView(),
                 Entity.PHUE: PhueView(),
                 Entity.PARAM_NTA: ParametersNTAView(),
                 Entity.PARAM_JERUSALEM: ParametersJerusalemView(),
                 # "parameters_ta": ParametersTaView(),
                 "navigator": NavigatorView()
                 }

        views["main"] = MainView(views)
        return views

    @staticmethod
    def build_controllers(models, views):
        """
        This method build all the controllers and return them as a dictionary.
        """
        return {Entity.SETTINGS: SettingsController(views[Entity.SETTINGS], models[Entity.SETTINGS]),
                Entity.SIGNAL_GROUP: MoveController(views[Entity.SIGNAL_GROUP], models[Entity.SIGNAL_GROUP]),
                Entity.MATRIX: MatrixController(views[Entity.MATRIX], models[Entity.MATRIX]),
                Entity.SK: SkController(views[Entity.SK], models[Entity.SK]),
                Entity.IO24: Io24Controller(views[Entity.IO24], models[Entity.IO24]),
                Entity.IO64: Io64Controller(views[Entity.IO64], models[Entity.IO64]),
                Entity.DETECTOR: DetectorController(views[Entity.DETECTOR], models[Entity.DETECTOR]),
                Entity.SCHEDULE: ScheduleController(views[Entity.SCHEDULE], models[Entity.SCHEDULE]),
                Entity.IMAGE: ImageController(views[Entity.IMAGE], models[Entity.IMAGE]),
                Entity.PHUE: PhueController(views[Entity.PHUE], models[Entity.PHUE]),
                Entity.PARAM_NTA: ParametersNTAController(views[Entity.PARAM_NTA], models[Entity.PARAM_NTA]),
                Entity.PARAM_JERUSALEM: ParametersJerusalemController(views[Entity.PARAM_JERUSALEM], models[Entity.PARAM_JERUSALEM]),
                # "parameters_ta": ParametersTaController(views["parameters_ta"], models["parameters_ta"]),
                }

    @staticmethod
    def connect_controllers_methods(controllers, views, main_methods):
        """
        This method set methods from each one to others.
        """
        controllers[Entity.SIGNAL_GROUP].view.rename_move_method    = main_methods["rename_move"]
        controllers[Entity.SIGNAL_GROUP].global_remove_move         = main_methods["remove_move"]

        controllers[Entity.MATRIX].get_all_moves_without_blinkers = controllers[Entity.SIGNAL_GROUP].get_all_moves_names_without_blinkers

        controllers[Entity.SK].get_all_moves_name_method         = controllers[Entity.SIGNAL_GROUP].get_all_moves_names

        controllers[Entity.DETECTOR].get_all_moves_names_method  = controllers[Entity.SIGNAL_GROUP].get_all_moves_names

        controllers[Entity.IMAGE].get_all_moves_names_method      = controllers[Entity.SIGNAL_GROUP].get_all_moves_names
        controllers[Entity.IMAGE].update_move_main_method      = controllers[Entity.SIGNAL_GROUP].update_main

        controllers[Entity.PHUE].get_all_moves_names_method       = controllers[Entity.SIGNAL_GROUP].get_all_moves_names

        controllers[Entity.MATRIX].get_all_traffic_flashing_moves_method   = controllers[Entity.SIGNAL_GROUP].get_all_traffic_flashing_moves_names









        controllers[Entity.SIGNAL_GROUP].remove_move_from_matrix_method   = controllers[Entity.MATRIX].remove_move



        controllers[Entity.IO24].get_moves_data_method           = controllers[Entity.SIGNAL_GROUP].get_model_data
        controllers[Entity.IO24].get_detectors_data_method       = controllers[Entity.DETECTOR].get_model_data

        controllers[Entity.IO64].get_moves_data_method           = controllers[Entity.SIGNAL_GROUP].get_model_data
        controllers[Entity.IO64].get_detectors_data_method       = controllers[Entity.DETECTOR].get_model_data

        controllers[Entity.PHUE].get_all_image_names_method       = controllers[Entity.IMAGE].get_all_images_names
        controllers[Entity.PARAM_JERUSALEM].get_all_image_names_method       = controllers[Entity.IMAGE].get_all_images_names
        controllers[Entity.PARAM_JERUSALEM].get_all_detectors_names_method       = controllers[Entity.DETECTOR].get_detectors_names
        controllers[Entity.PARAM_JERUSALEM].get_detector_method       = controllers[Entity.DETECTOR].get_detector_by_name

        views["navigator"].write_to_code_method        = main_methods["write"]
        views["navigator"].show_view_method            = main_methods["show_view"]
        views["navigator"].start_new_project_method    = main_methods["start_new_project"]
        views["navigator"].read_json_method            = main_methods["read_json"]
        views["navigator"].close_project_method        = main_methods["close_project"]
        views["navigator"].print_all_method            = main_methods["print_all"]
        views["navigator"].parser_xml_method            = main_methods["parser_xml"]

        # controllers["parameters_ta"].get_sp_by_image_method = controllers[Entity.IMAGE].get_sp_by_image

    @staticmethod
    def get_all_data(controllers):
        """
        Build all copy of data from the models and return them as dictionary.
        """
        data = {Entity.SETTINGS: controllers[Entity.SETTINGS].get_model_data(),
                Entity.SIGNAL_GROUP: controllers[Entity.SIGNAL_GROUP].get_model_data(),
                Entity.MATRIX: controllers[Entity.MATRIX].get_model_data(),
                Entity.SK: controllers[Entity.SK].get_model_data(),
                Entity.IO24: controllers[Entity.IO24].get_model_data(),
                Entity.IO64: controllers[Entity.IO64].get_model_data(),
                Entity.DETECTOR: controllers[Entity.DETECTOR].get_model_data(),
                Entity.SCHEDULE: controllers[Entity.SCHEDULE].get_model_data(),
                "cody_sunday": controllers[Entity.SCHEDULE].is_sunday_copied(),
                Entity.IMAGE: controllers[Entity.IMAGE].get_model_data(),
                Entity.PHUE: controllers[Entity.PHUE].get_model_data(),
                }

        # parameters - only the ones of the current authority
        if Var.AUTHORITY == Authority.NTA:
            data[Entity.PARAM_NTA] = controllers[Entity.PARAM_NTA].get_model_data()
            data["zero_params"] = controllers[Entity.PARAM_NTA].is_add_zeros()

        elif Var.AUTHORITY == Authority.JERUSALEM:
            data[Entity.PARAM_JERUSALEM] = controllers[Entity.PARAM_JERUSALEM].get_model_data()

        return data
