import json
from tkinter import filedialog

from Utilities.enums import MoveType


class JsonMananger:
    json_data = None

    # ============================== Static method ============================== #
    @staticmethod
    def load_json():
        json_path = filedialog.askopenfilename(title="Select JSON file", filetypes=[("JSON files", "*.json")])

        if not json_path:
            return

        with open(json_path, "r", encoding="utf-8") as f:
            JsonMananger.json_data = json.load(f)

        JsonMananger._fix_moves()
        JsonMananger._fix_matrix()
        JsonMananger._fix_images()

    # ============================== Fixing method ============================== #
    @staticmethod
    def _fix_moves():
        data = JsonMananger.json_data["phases"]

        for move in data:
            move["name"] = JsonMananger._fix_move_name(move["name"])
            move["type"] = MoveType[move["type"]]


    @staticmethod
    def _fix_matrix():
        data = JsonMananger.json_data["intergreen_matrix"]

        for triple in data:
            triple[0] =JsonMananger._fix_move_name(triple[0])
            triple[1] =JsonMananger._fix_move_name(triple[1])

    @staticmethod
    def _fix_images():
        data = JsonMananger.json_data["stages"]

        for image in data:
            for i, _ in enumerate(image["phases"]):
                image["phases"][i] = JsonMananger._fix_move_name(image["phases"][i])

    # ============================== Get method ============================== #
    @staticmethod
    def get_moves_data():
        return JsonMananger.json_data["phases"]

    @staticmethod
    def get_matrix_data():
        return JsonMananger.json_data["intergreen_matrix"]

    @staticmethod
    def get_image_data():
        return JsonMananger.json_data["stages"]

    @staticmethod
    def get_schedule_data():
        return JsonMananger.json_data["schedule"]

    # ============================== Utilities method ============================== #
    @staticmethod
    def _fix_move_name(name):
        if name.isdigit():
            return "k" + name
        elif not name.startswith("B"):
            return "p" + name
        return None



