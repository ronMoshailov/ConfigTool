import json
import os

from PyQt6.QtWidgets import QFileDialog, QApplication

from Modules.Constants.enums import MoveType, Day, ExtensionType, DetectorType, Authority
from Modules.Constants.flags import CREATE_PDF
from Modules.Services import pdf_report
from Modules.Constants.variables import Var


class JsonManager:
    json_data = None

    # ============================== Static method ============================== #
    @staticmethod
    def load_json() -> None:
        """
        Load JSON file
        Create PDF file that present all the information Claude understood from the app
        prepare the data for work.
        """
        window_parent = QApplication.activeWindow()
        window_title = "Select JSON file"
        window_directory = "" # starting folder ("" = last used / current)
        window_filter = "JSON files (*.json)"

        json_path, _ = QFileDialog.getOpenFileName(window_parent, window_title,window_directory, window_filter)
        if not json_path:
            return

        # Read Json
        with open(json_path, "r", encoding="utf-8") as f:
            JsonManager.json_data = json.load(f)

        # Set data for the app
        if JsonManager.json_data["junction"]["authority"] == "NTA":
            Var.AUTHORITY = Authority.NTA

        # Create PDF file with the read data
        if CREATE_PDF:
            pdf_path = os.path.join(os.path.dirname(json_path), "ReadInformation.pdf")
            pdf_report.build_pdf_report(JsonManager.json_data, pdf_path, Var.AUTHORITY)

        JsonManager._fix_settings()
        JsonManager._fix_signal_groups()
        JsonManager._fix_matrix()
        JsonManager._fix_phases()
        JsonManager._fix_schedule()
        JsonManager._fix_phue()
        JsonManager._fix_detectors()
        JsonManager._fix_parameter_nta()

    # ============================== Fixing method ============================== #
    @staticmethod
    def _fix_settings() -> None:
        pass

    @staticmethod
    def _fix_signal_groups() -> None:
        """
        Change the moves data to be ready for work with the app.
        Add 'k' or 'p' to signal group name
        Change the type of the signal group to his enum

        :return: None
        """
        data = JsonManager.json_data["signal_groups"]
        for move in data:
            move["name"] = JsonManager._fix_move_name(move["name"])
            move["type"] = MoveType[move["type"]]


    @staticmethod
    def _fix_matrix() -> None:
        """
        Change the matrix data to be ready for work with the app.
        Add 'k' or 'p' to signal group name

        :return: None
        """
        data = JsonManager.json_data["intergreen_matrix"]
        for item in data:
            item[0] =JsonManager._fix_move_name(item[0])
            item[1] =JsonManager._fix_move_name(item[1])

    @staticmethod
    def _fix_phases() -> None:
        """
        Change the phase data to be ready for work with the app.
        Add 'k' or 'p' to signal group name

        :return: None
        """
        data = JsonManager.json_data["stages"]
        for image in data:
            #
            for img in data:
                if img['name'].lower() == "eqa":
                    img['name'] = "EQA"
                    break

            #
            for i, _ in enumerate(image["sg"]):
                image["sg"][i] = JsonManager._fix_move_name(image["sg"][i])

    @staticmethod
    def _fix_schedule():
        data = JsonManager.json_data["schedule"]
        days = data["days"]
        tables = data["tables"]

        controller_data = {}

        # Sunday
        controller_data[Day.get_key_by_value("sunday")] = []
        table = tables[days["sunday"]]

        for item in table:
            hours, minutes = item["from"].split(":")
            program = item["plan"]
            controller_data[Day.get_key_by_value("sunday")].append((hours, minutes, program))

        if days["sunday"] == days["monday"] == days["tuesday"] == days["wednesday"] == days["thursday"]:
            controller_data["copy_sunday"] = True
        else:
            controller_data["copy_sunday"] = False

            # monday
            controller_data[Day.get_key_by_value("monday")] = []
            table = tables[days["monday"]]

            for item in table:
                hours, minutes = item["from"].split(":")
                program = item["plan"]
                controller_data[Day.get_key_by_value("monday")].append((hours, minutes, program))

            # tuesday
            controller_data[Day.get_key_by_value("tuesday")] = []
            table = tables[days["tuesday"]]

            for item in table:
                hours, minutes = item["from"].split(":")
                program = item["plan"]
                controller_data[Day.get_key_by_value("tuesday")].append((hours, minutes, program))

            # wednesday
            controller_data[Day.get_key_by_value("wednesday")] = []
            table = tables[days["wednesday"]]

            for item in table:
                hours, minutes = item["from"].split(":")
                program = item["plan"]
                controller_data[Day.get_key_by_value("wednesday")].append((hours, minutes, program))

            # thursday
            controller_data[Day.get_key_by_value("thursday")] = []
            table = tables[days["thursday"]]

            for item in table:
                hours, minutes = item["from"].split(":")
                program = item["plan"]
                controller_data[Day.get_key_by_value("thursday")].append((hours, minutes, program))

        # friday
        controller_data[Day.get_key_by_value("friday")] = []
        table = tables[days["friday"]]

        for item in table:
            hours, minutes = item["from"].split(":")
            program = item["plan"]
            controller_data[Day.get_key_by_value("friday")].append((hours, minutes, program))

        # saturday
        controller_data[Day.get_key_by_value("saturday")] = []
        table = tables[days["saturday"]]

        for item in table:
            hours, minutes = item["from"].split(":")
            program = item["plan"]
            controller_data[Day.get_key_by_value("saturday")].append((hours, minutes, program))

        JsonManager.json_data["schedule"] = controller_data

    @staticmethod
    def _fix_phue():
        data = JsonManager.json_data["transitions"]

        my_data = []

        for p in data:

            if p['from'].lower() == "eqa":
                p['from'] = "EQA"
            if p['to'].lower() == "eqa":
                p['to'] = "EQA"


            for item in p["sg_off"]:
                item["sg"] = JsonManager._fix_move_name(item["sg"])

            for item in p["sg_on"]:
                item["sg"] = JsonManager._fix_move_name(item["sg"])

    @staticmethod
    def _fix_detectors():
        data = JsonManager.json_data["detectors"]

        for detector in data:
            # name = detector["name"]
            detector["type"] = DetectorType.get_key_by_value(detector["type"])
            detector["sg"] = JsonManager._fix_move_name(detector["sg"])
            # words = [c.lower() for c in name if c.isalpha()]
            # numbers = [c for c in name if c.isdigit()]
            # var_name = f"{''.join(words)}_{''.join(numbers)}"
            # detector["var_name"] = var_name

            # move_name
            # unit_ext = 0
            # print(f"variable name: {var_name}, type: {type}, name: {name}")

    @staticmethod
    def _fix_parameter_nta():
        return
        if "parameters" not in JsonManager.json_data:
            print("no decisions key")
            return

        data = JsonManager.json_data["parameters"]

        for param_set in data:
            param_set["type"] = ExtensionType.get_key_by_value(param_set["type"])

    # ============================== Get method ============================== #
    @staticmethod
    def get_settings_data():
        return JsonManager.json_data['junction']

    @staticmethod
    def get_moves_data():
        return JsonManager.json_data["signal_groups"]

    @staticmethod
    def get_matrix_data():
        return JsonManager.json_data["intergreen_matrix"]

    @staticmethod
    def get_image_data():
        return JsonManager.json_data["stages"]

    @staticmethod
    def get_schedule_data():
        return JsonManager.json_data["schedule"]

    @staticmethod
    def get_phue_data():
        return JsonManager.json_data["transitions"]

    @staticmethod
    def get_detectors_data():
        return JsonManager.json_data["detectors"]

    @staticmethod
    def get_parameters_jerusalem_data():
        return JsonManager.json_data["parameters"]

    @staticmethod
    def get_parameters_nta_data():
        return JsonManager.json_data["parameters"]

    @staticmethod
    def get_comments_data():
        return JsonManager.json_data["comments"]

    # ============================== Utilities method ============================== #
    @staticmethod
    def _fix_move_name(name) -> str:
        """
        Add 'k' or 'p' to the move name

        :param name: Name of the move that need to be checked
        :return: Fixed move name
        """
        if name.isdigit():
            return "k" + name
        elif not name.startswith("B"):
            return "p" + name
        return name

