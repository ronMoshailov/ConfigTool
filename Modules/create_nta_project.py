# ============================== Public API ============================== #
import shutil
from pathlib import Path
from tkinter import filedialog

from Modules.paths import NTA_TEMPLATE_PATH


def create_nta_project(all_data):
    """
    Public API

    :param all_data:
    :return:
    """
    folder_path = filedialog.askdirectory(title="Select folder")
    if not folder_path:
        return

    # Set paths
    destination_path = Path(folder_path) / "test"
    init_tk1_path = destination_path / "Code" / "src" / "nta00" / "InitTk1.java"
    init_path = destination_path / "Code" / "src" / "nta00" / "Init.java"
    parameters_path = destination_path / "Code" / "src" / "nta00" / "ParametersTelAviv.java"
    tk1_path = destination_path / "Code" / "src" / "nta00" / "Tk1.java"

    # Set paths
    _copy_template(destination_path)
    _write_moves(tk1_path, init_tk1_path, all_data["move"])

def _copy_template(destination_path):
    """
    Create copy of the template project to the destination

    :param destination_path:
    """
    shutil.copytree(NTA_TEMPLATE_PATH, destination_path)

def _write_moves(tk1_path, init_tk1_path, data):
    lines = []

    with open(tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write moves here" in line:
                traffic_list = []
                pedestrian_list = []
                blinkers_list = []

                for sg in data:
                    if sg["name"].lower().startswith("k"):
                        traffic_list.append(sg)
                    elif sg["name"].lower().startswith("p"):
                        pedestrian_list.append(sg)
                    elif sg["name"].lower().startswith("b"):
                        blinkers_list.append(sg)

                # write traffic
                lines.append(f"\tpublic Move ")
                for sg in traffic_list:
                    lines.append(f"{sg['name']} ")
                lines = lines[:-1]
                lines.append(";	// traffic\n")

                # write pedestrian
                lines.append(f"\tpublic Move ")
                for sg in pedestrian_list:
                    lines.append(f"{sg['name']} ")
                lines = lines[:-1]
                lines.append(";	// pedestrians\n")

                # write traffic
                lines.append(f"\tpublic Move ")
                for sg in blinkers_list:
                    lines.append(f"{sg['name']} ")
                lines = lines[:-1]
                lines.append(";	// blinkers\n")

            else:
                lines.append(line)

    with open(tk1_path, "w", encoding="utf-8") as file:
        file.writelines(lines)


"""
===== read all the content =====
with open("example.txt", "r") as file:
    content = file.read()
print(content)

===== read line by line =====
with open("example.txt", "r") as file:
    line1 = file.readline()
    line2 = file.readline()
    line3 = file.readline()

print(line1)
print(line2)
print(line3)

===== read all the lines =====
with open("example.txt", "r") as file:
    lines = file.readlines()
print(lines)

===== for loop =====
with open("example.txt", "r") as file:
    for line in file:
        print(line.strip())


"""