from Controllers.parameters_jerusalem_controller import ParametersJerusalemController
from Controllers.parameters_nta_controller import ParametersNTAController
from Models.parameters_jerusalem_model import ParametersJerusalemModel
from Models.parameters_nta_model import ParametersNtaModel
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
from View.parameters_ta_view import ParametersTaView
from View.phue_view import PhueView
from View.schedule_view import ScheduleView
from View.settings_view import SettingsView
from View.sk_view import SkView

from Models.detector_model import DetectorModel
from Models.image_model import ImageModel
from Models.matrix_model import MatrixModel
from Models.move_model import MoveModel
from Models.parameters_ta_model import ParametersTaModel
from Models.phue_model import PhueModel
from Models.schedule_model import ScheduleModel
from Models.settings_model import SettingsModel
from Models.sk_model import SkModel
from Models.io64_model import Io64Model
from Models.io24_model import Io24Model

from Controllers.parameters_controller import ParametersTaController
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
        return {"settings": SettingsModel(),
                "move": MoveModel(),
                "matrix": MatrixModel(),
                "sk": SkModel(),
                "io24": Io24Model(),
                "io64": Io64Model(),
                "detector": DetectorModel(),
                "schedule": ScheduleModel(),
                "image": ImageModel(),
                "phue": PhueModel(),
                "param_nta": ParametersNtaModel(),
                "param_jerusalem": ParametersJerusalemModel(),
                # "parameters_ta": ParametersTaModel(),
                }

    @staticmethod
    def build_views():
        """
        This method build all the views and return them as a dictionary.
        """
        views = {"settings": SettingsView(),
                 "move": MoveView(),
                 "matrix": MatrixView(),
                 "sk": SkView(),
                 "io24": Io24View(),
                 "io64": Io64View(),
                 "detector": DetectorView(),
                 "schedule": ScheduleView(),
                 "image": ImageView(),
                 "phue": PhueView(),
                 "param_nta": ParametersNTAView(),
                 "param_jerusalem": ParametersJerusalemView(),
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
        return {"settings": SettingsController(views["settings"], models["settings"]),
                "move": MoveController(views["move"], models["move"]),
                "matrix": MatrixController(views["matrix"], models["matrix"]),
                "sk": SkController(views["sk"], models["sk"]),
                "io24": Io24Controller(views["io24"], models["io24"]),
                "io64": Io64Controller(views["io64"], models["io64"]),
                "detector": DetectorController(views["detector"], models["detector"]),
                "schedule": ScheduleController(views["schedule"], models["schedule"]),
                "image": ImageController(views["image"], models["image"]),
                "phue": PhueController(views["phue"], models["phue"]),
                "param_nta": ParametersNTAController(views["param_nta"], models["param_nta"]),
                "param_jerusalem": ParametersJerusalemController(views["param_jerusalem"], models["param_jerusalem"]),
                # "parameters_ta": ParametersTaController(views["parameters_ta"], models["parameters_ta"]),
                }

    @staticmethod
    def connect_controllers_methods(controllers, views, main_methods):
        """
        This method set methods from each one to others.
        """
        controllers["move"].view.rename_move_method    = main_methods["rename_move"]
        controllers["move"].global_remove_move         = main_methods["remove_move"]

        controllers["matrix"].get_all_moves_without_blinkers = controllers["move"].get_all_moves_names_without_blinkers

        controllers["sk"].get_all_moves_name_method         = controllers["move"].get_all_moves_names

        controllers["detector"].get_all_moves_names_method  = controllers["move"].get_all_moves_names

        controllers["image"].get_all_moves_names_method      = controllers["move"].get_all_moves_names
        controllers["image"].update_move_main_method      = controllers["move"].update_main

        controllers["phue"].get_all_moves_names_method       = controllers["move"].get_all_moves_names










        controllers["move"].remove_move_from_matrix_method   = controllers["matrix"].remove_move



        controllers["io24"].get_moves_data_method           = controllers["move"].get_model_data
        controllers["io24"].get_detectors_data_method       = controllers["detector"].get_model_data

        controllers["io64"].get_moves_data_method           = controllers["move"].get_model_data
        controllers["io64"].get_detectors_data_method       = controllers["detector"].get_model_data

        controllers["phue"].get_all_image_names_method       = controllers["image"].get_all_images_names

        views["navigator"].write_to_code_method        = main_methods["write"]
        views["navigator"].show_view_method            = main_methods["show_view"]
        views["navigator"].start_new_project_method    = main_methods["start_new_project"]
        views["navigator"].read_json_method            = main_methods["read_json"]
        views["navigator"].close_project_method        = main_methods["close_project"]
        views["navigator"].print_all_method            = main_methods["print_all"]

        # controllers["parameters_ta"].get_sp_by_image_method = controllers["image"].get_sp_by_image

    @staticmethod
    def get_all_data(controllers):
        """
        Build all copy of data from the models and return them as dictionary.
        """
        return {"settings": controllers["settings"].get_model_data(),
                "move": controllers["move"].get_model_data(),
                "matrix": controllers["matrix"].get_model_data(),
                "sk": controllers["sk"].get_model_data(),
                "io24": controllers["io24"].get_model_data(),
                "io64": controllers["io64"].get_model_data(),
                "detector": controllers["detector"].get_model_data(),
                "schedule": controllers["schedule"].get_model_data(),
                "cody_sunday": controllers["schedule"].is_sunday_copied(),
                "image": controllers["image"].get_model_data(),
                "phue": controllers["phue"].get_model_data(),
                "param": controllers["param_nta"].get_model_data(),
                }
