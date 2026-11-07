# ============================== Public API ============================== #
import shutil
from pathlib import Path
from tkinter import filedialog

from Managers.load_json_manager import JsonMananger
from Modules.paths import NTA_TEMPLATE_PATH


def create_nta_project(controllers):
    """
    Public API

    :controllers all_data:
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

    # Prepare data
    programs_init_tk1_data = programs_init_tk1(JsonMananger.json_data)

    # Set paths
    _copy_template(destination_path)
    _write_moves_tk1(tk1_path, controllers["move"])
    _write_moves_init_tk1(init_tk1_path, controllers["move"])
    _write_matrix(init_tk1_path, controllers["matrix"])
    _write_detectors(init_tk1_path, controllers["detector"])
    _write_plans_init_tk1(init_tk1_path, programs_init_tk1_data)

def _copy_template(destination_path):
    """
    Create copy of the template project to the destination

    :param destination_path:
    """
    shutil.copytree(NTA_TEMPLATE_PATH, destination_path)

# ============================== Prepare Data ============================== #
def programs_init_tk1(data):
    # Get JSON data
    plans = data["plans"]
    parameters = data["parameters"]

    # Fields
    new_data = {}
    sy_values = None

    # Get SY values
    for param_set in parameters:
        if param_set['name'] == "SY":
            sy_values = param_set["values"]
            break

    # Create tuple
    for plan in plans:
        if 1 <= int(plan['number']) <= 32:
            for sy in sy_values:
                if sy['plan'] == plan['number']:
                    new_data[plan['number']] = (plan['cycle'], sy['time'])
                    break

    return new_data

# ============================== Write ============================== #
def _write_moves_tk1(tk1_path, data):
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
                if traffic_list:
                    lines.append(f"\tpublic Move ")
                    for sg in traffic_list:
                        lines.append(f"{sg['name']} ")
                    lines = lines[:-1]
                    lines.append(";	// traffic\n")
                else:
                    lines.append(f"//\tpublic Move k1, k2; // traffic\n")

                # write pedestrian
                if pedestrian_list:
                    lines.append(f"\tpublic Move ")
                    for sg in pedestrian_list:
                        lines.append(f"{sg['name']} ")
                    lines = lines[:-1]
                    lines.append(";	// pedestrians\n")
                else:
                    lines.append(f"//\tpublic Move pa, pb; // pedestrians\n")

                # write traffic
                if blinkers_list:
                    lines.append(f"\tpublic Move ")
                    for sg in blinkers_list:
                        lines.append(f"{sg['name']} ")
                    lines = lines[:-1]
                    lines.append(";	// blinkers\n")
                else:
                    lines.append(f"//\tpublic Move Ba, Bb; // blinkers\n")
            else:
                lines.append(line)

    with open(tk1_path, "w", encoding="utf-8") as file:
        file.writelines(lines)

def _write_moves_init_tk1(init_tk1_path, data):
    lines = []
    last_type = None

    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write moves here" in line:
                for sg in data:
                    line = f"\t\ttk.{sg['name']}"
                    line = line.ljust(14)
                    if sg['name'].startswith("B"):
                        line += f"=  new Move(     tk  , \"_{sg['name']}\""
                    else:
                        line += f"=  new Move(     tk  , \"_{sg['name'][1:]}\""
                    line = line.ljust(42)
                    line += f", MoveType.{sg['type'].value}"
                    line = line.ljust(70)
                    line += f",      {sg['min_green']}"
                    line = line.ljust(80)
                    line += f",   0 , {str(sg['main']).lower()}"
                    line = line.ljust(93)
                    line += f");\n"

                    if not last_type == sg['type']:
                        line += "\n"
                        last_type = sg['type']
                    lines.append(line)

            else:
                lines.append(line)

    with open(init_tk1_path, "w", encoding="utf-8") as file:
        file.writelines(lines)

def _write_matrix(init_tk1_path, data):
    lines = []

    time_dict = {
        (item["in"], item["out"]): item["time"]
        for item in data
    }

    new_data = []
    visited = set()

    for item in data:
        x = item["in"]
        y = item["out"]

        if (y, x) in visited:
            continue

        t1 = item["time"]
        t2 = time_dict.get((y, x))

        new_data.append((x, y, t1, t2))
        visited.add((x, y))

    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write matrix here" in line:
                for d in new_data:
                    line = f"\t\ttk.zwz.setzeZwz( tk.{d[0]}"
                    line = line.ljust(28)
                    line += f", tk.{d[1]}"
                    line = line.ljust(40)
                    line += f",  {d[2]}"
                    line = line.ljust(46)
                    line += f",  {d[3]});\n"
                    line = line.ljust(51)
                    lines.append(line)
            else:
                lines.append(line)

    with open(init_tk1_path, "w", encoding="utf-8") as file:
        file.writelines(lines)

def _write_detectors(init_tk1_path, data):
    lines = []

    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write detectors here" in line:
                for detector in data:
                    line = f"\t\ttk.{detector['var_name']}"
                    line = line.ljust(12)
                    line += f"= new {detector['class_name'].value}"
                    line = line.ljust(29)
                    line += f"(\"{detector['datector_name']}\""
                    line = line.ljust(38)
                    line += f", tk.{detector['move_name']}"
                    line = line.ljust(46)
                    line += f",    true ,        true ,                  true );"
                    lines.append(line)
            else:
                lines.append(line)

    with open(init_tk1_path, "w", encoding="utf-8") as file:
        file.writelines(lines)

def _write_plans_init_tk1(init_tk1_path, data):

    def get_plan_data(data:dict, number:int):
        """

        :param data:
        :param number:
        :return:
        """
        # data
        program_number = ""
        sy = ""
        cycle = ""
        comment = ""

        get_plan_data = data.get(number, [])
        if not get_plan_data:
            program_number = next(iter(data)) # get first key
            cycle = data[program_number][0]
            sy = data[program_number][1]
            if int(program_number) < 10:
                comment = f"P0{program_number}"
            else:
                comment = f"P{program_number}"
            return str(number).zfill(2), sy, cycle, comment

        program_number = number # get first key
        cycle = data[program_number][0]
        sy = data[program_number][1]
        comment = f"ACTIVE"
        return str(program_number).zfill(2), sy, cycle, comment

    lines = []

    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write plans here" in line:
                for num in range(1, 33):
                    program_number, sy, cycle, comment = get_plan_data(data, num)

                    print(f"program_number: {program_number}, sy: {sy}, cycle: {cycle}, comment: {comment}")
                    line = f"\t\ttk.p{program_number}         = new VAProg(    tk         , \"P{program_number}\"   ,  {str(int(program_number)).rjust(2)}  ,    {str(int(cycle)).rjust(3)},    {str(int(sy)).rjust(3)},    {str(int(sy)).rjust(3)},      999 ,   0 );// {int(program_number)} - {comment}\n"
                    lines.append(line)
            else:
                lines.append(line)
    with open(init_tk1_path, "w", encoding="utf-8") as file:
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

