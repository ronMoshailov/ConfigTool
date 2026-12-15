# ============================== Public API ============================== #
import os
import shutil
from pathlib import Path
from tkinter import filedialog

from Modules.Services.load_json_manager import JsonManager
from Modules.Constants.paths import NTA_TEMPLATE_PATH
from Modules.Constants.enums import TrafficColor, Entity, DetectorType
from Modules.TemplateCode.phue_template import get_nta_phue
from Modules.TemplateCode.stages_template import get_nta_stage


def create_nta_project(all_data) -> None:
    """
    Public API for create nta project

    :controllers all_data:
    :return: None
    """
    folder_path = filedialog.askdirectory(title="Select folder")
    if not folder_path:
        return

    # Set paths
    destination_path = Path(folder_path) / "test"
    project_package_path = destination_path / "Code" / "src" / "nta00"
    project_file = destination_path / "Code" / ".project"
    init_tk1_path = destination_path / "Code" / "src" / "nta00" / "InitTk1.java"
    init_path = destination_path / "Code" / "src" / "nta00" / "Init.java"
    parameters_path = destination_path / "Code" / "src" / "nta00" / "ParametersNTA.java"
    tk1_path = destination_path / "Code" / "src" / "nta00" / "Tk1.java"

    # write to files
    _copy_template(destination_path)

    # Prepare data
    plan_sy_cycle_data = programs_init_tk1(JsonManager.json_data)

    # write project name
    with open(project_file, "r", encoding="utf-8") as file:
        content = file.read()

    project_name = all_data[Entity.SETTINGS]['junction_name']
    project_num = all_data[Entity.SETTINGS]['junction_num']
    project_name = project_name.replace("/", " ")

    full_project_name = f"nta{project_num} - {project_name}"
    content = content.replace("WRITEPROJECTNAMEHERE", full_project_name)

    with open(project_file, "w", encoding="utf-8") as file:
        file.write(content)

    # Settings
    _write_settings(init_path, all_data[Entity.SETTINGS])
    # # Signal Group
    _write_moves_tk1(tk1_path, all_data[Entity.SIGNAL_GROUP])
    _write_moves_init_tk1(init_tk1_path, all_data[Entity.SIGNAL_GROUP])
    # # Matrix
    _write_matrix(init_tk1_path, all_data[Entity.MATRIX])
    # # Detectors
    _write_detectors_init_tk1(init_tk1_path, all_data[Entity.DETECTOR])
    _write_detectors_tk1(tk1_path, all_data[Entity.DETECTOR])
    #
    # # Stages
    _create_stages_files(project_package_path, all_data[Entity.IMAGE], all_data[Entity.SETTINGS]['junction_num'])
    _write_stages_here_init_tk1(init_tk1_path, all_data[Entity.IMAGE])
    _write_stages_here_tk1(tk1_path, all_data[Entity.IMAGE])
    # # Phue
    _create_phue_files(project_package_path, all_data[Entity.PHUE], all_data[Entity.SETTINGS]['junction_num'])
    _write_phue_init_tk1(init_tk1_path, all_data[Entity.PHUE])
    _write_phue_tk1(tk1_path, all_data[Entity.PHUE])
    # # Schedule
    _write_schedule_here(init_tk1_path, all_data[Entity.SCHEDULE], all_data["cody_sunday"])
    # # SK
    _write_sk_here(init_path, all_data[Entity.SK])
    # # IO24
    _write_io24_here(init_path, all_data[Entity.IO24])
    # # IO64
    _write_io64_here(init_path, all_data[Entity.IO64])
    # # Parameters
    _write_nta_parameters_here(parameters_path, all_data["param"], all_data["zero_params"])
    # # General
    _write_plans_init_tk1(init_tk1_path, plan_sy_cycle_data)
    #
    # Rename files
    old_package_path = destination_path / "Code" / "src" / "nta00"
    package_path = destination_path / "Code" / "src" / f"nta{all_data[Entity.SETTINGS]['junction_num']}"
    old_package_path.rename(package_path)
    #
    # rename nta00 from the files
    src_path = destination_path / "Code" / "src"
    for java_file in src_path.rglob("*.java"):
        content = java_file.read_text(encoding="utf-8")
        if "nta00" in content:
            java_file.write_text(content.replace("nta00", f"nta{all_data[Entity.SETTINGS]['junction_num']}"), encoding="utf-8")

def _copy_template(destination_path):
    """
    Create copy of the template project to the destination

    :param destination_path:
    """
    if os.path.exists(destination_path):
        shutil.rmtree(destination_path)

    shutil.copytree(NTA_TEMPLATE_PATH, destination_path)

# ============================== Prepare Data ============================== #
def programs_init_tk1(data):
    # Get JSON data
    # plans = data["plans"]
    parameters = {k: v for d in data["parameters"] for k, v in d.items()}

    # Fields
    new_data = {}
    sy_values = None

    # Get SY values
    for plan, values in parameters.items():
        if 1 <= int(plan) <= 32:
            new_data[int(plan)] = (values[6], values[2])
        # if param_set['name'] == "SY":
        #     sy_values = param_set["values"]
        #     break

    # Create tuple
    # for plan in plans:
    #     if 1 <= int(plan['number']) <= 32:
    #         for sy in sy_values:
    #             if sy['plan'] == plan['number']:
    #                 new_data[plan['number']] = (plan['cycle'], sy['time'])
    #                 break

    return new_data

# ============================== Write ============================== #
def _write_settings(init_path, data):
    lines = []

    with open(init_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write settings here" in line:
                lines.append(f"\tpublic static String anlagenName = \" NTA Junc. {data['junction_num']}\";\n")
                lines.append(f"\tpublic static String tk1Name     = \" {data['junction_name']}\";\n")
                lines.append(f"\tpublic static String version     = \" {data['version']}\";\n")
                # lines.append(f"//\tpublic static String date        = \" 12/12/2022\";\n")
                # lines.append(f"//\tpublic static String editor      = \" Liroy M.\";\n")
                lines.append("\tpublic static String[] versions = {\n")
                for item in data["history"]:
                    lines.append(f"\t\t\"{item[0]} - {item[1]}\",\n")
                lines.append("\t};\n")
            elif "write first ext here" in line:
                lines.append(f"\t\tVar.controller = new Controller(Var.tk1 = new Tk1(tk1Name, Var.hwTk1, false,       {str(int(data['first_ext'])).rjust(2)}));\n")
            else:
                lines.append(line)

    _write_data(init_path, lines)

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
                        lines.append(f"{sg['name']}")
                        lines.append(f", ")
                    lines = lines[:-1]
                    lines.append(";	// traffic\n")
                else:
                    lines.append(f"//\tpublic Move k1, k2; // traffic\n")

                # write pedestrian
                if pedestrian_list:
                    lines.append(f"\tpublic Move ")
                    for sg in pedestrian_list:
                        lines.append(f"{sg['name']}")
                        lines.append(f", ")
                    lines = lines[:-1]
                    lines.append(";	// pedestrians\n")
                else:
                    lines.append(f"//\tpublic Move pa, pb; // pedestrians\n")

                # write traffic
                if blinkers_list:
                    lines.append(f"\tpublic Move ")
                    for sg in blinkers_list:
                        lines.append(f"{sg['name']}")
                        lines.append(f", ")
                    lines = lines[:-1]
                    lines.append(";	// blinkers\n")
                else:
                    lines.append(f"//\tpublic Move Ba, Bb; // blinkers\n")
            else:
                lines.append(line)

    _write_data(tk1_path, lines)

def _write_moves_init_tk1(init_tk1_path, data):
    lines = []
    last_prefix = None
    new_prefix = None

    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write moves here" in line:
                for idx, sg in enumerate (data):
                    new_prefix = sg['name'][0]
                    if idx == 0:
                        last_prefix = new_prefix
                    else:
                        if not last_prefix == new_prefix:
                            lines.append("\n")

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

                    lines.append(line)

                    last_prefix = new_prefix
            else:
                lines.append(line)

    _write_data(init_tk1_path, lines)

def _write_matrix(init_tk1_path, data):
    """
    Function get the path to 'init_tk1.java' and data of the matrix.
    The data comes as List[dict], for example: [{'in': 'k5', 'out': 'k1', 'time': 4}, {'in': 'k6', 'out': 'k1', 'time': 4}]

    :param init_tk1_path: path to 'init_tk1.java'.
    :param data: Data of the matrix.
    :return:
    """

    # convert the data from list[dict] to list[trio] for faster search
    time_dict = {(item["out"], item["in"]): item["time"] for item in data}

    # data
    new_data = []
    visited = set()

    #
    for item in data:
        # get moves names
        x = item["out"]
        y = item["in"]

        # if the opposite tuple already visited than continue
        if (y, x) in visited:
            continue

        # get the time and the opposite time
        t1 = item["time"]
        t2 = time_dict.get((y, x))

        # update the data
        new_data.append((x, y, t1, t2))
        visited.add((x, y))

    # write
    lines = []
    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write matrix here" in line:
                prefix = new_data[0][0]
                for d in new_data:
                    line = f"\t\ttk.zwz.setzeZwz( tk.{d[0]}"
                    line = line.ljust(28)
                    line += f", tk.{d[1]}"
                    line = line.ljust(40)
                    line += f",  {d[2]}"
                    line = line.ljust(46)
                    line += f",  {d[3]});\n"
                    line = line.ljust(51)

                    if d[0] != prefix:
                        line = '\n' + line
                        prefix = d[0]

                    lines.append(line)
            else:
                lines.append(line)

    _write_data(init_tk1_path, lines)

def _write_phue_init_tk1(init_tk1_path, data):
    lines = []

    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write phue here" in line:
                for phue in data:
                    line = f"\t\ttk.Phue{phue['image_out']}_{phue['image_in']}".ljust(18)
                    line += f"= new Phue{phue['image_out']}{phue['image_in']}".ljust(20)
                    line += f"(tk, \"Phue{phue['image_out']}{phue['image_in']}\"".ljust(20)
                    line += f",   {str(phue['length']).rjust(2)}".ljust(6)
                    line += f", tk.Ph{phue['image_out'].ljust(5)}"
                    line += f", tk.Ph{phue['image_in'].ljust(6)});\n"
                    lines.append(line)
            else:
                lines.append(line)

    _write_data(init_tk1_path, lines)

def _write_phue_tk1(tk1_path, data):
    lines = []

    with open(tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write phue here" in line:
                line = "\tpublic InterStage "
                for phue in data:
                    line += f"Phue{phue['image_out']}_{phue['image_in']}, "
                line = line[:-2]
                line += ";\n"
                lines.append(line)
            else:
                lines.append(line)
    _write_data(tk1_path, lines)

def _write_detectors_tk1(tk1_path, data):
    lines = []

    with open(tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write detectors here" in line:
                # sort all detectors
                d_list = []
                de_list = []
                e_list = []
                tp_list = []
                q_list = []

                for detector in data:
                    if detector["class_name"] == DetectorType.D:
                        d_list.append(detector)
                    elif detector["class_name"] == DetectorType.DE:
                        de_list.append(detector)
                    elif detector["class_name"] == DetectorType.E:
                        e_list.append(detector)
                    elif detector["class_name"] == DetectorType.TP:
                        tp_list.append(detector)
                    elif detector["class_name"] == DetectorType.Q:
                        q_list.append(detector)

                # Add DDetectors
                if d_list:
                    line = "\tpublic DDetector "
                    for d in d_list:
                        line += f"{d['var_name']}, "
                    line = line[:-2]
                    line += ";\n"
                    lines.append(line)
                else:
                    lines.append(f"//\tpublic DDetector d_1, d_2;\n")

                # Add DEDetectors
                if de_list:
                    line = "\tpublic DEDetector "
                    for de in de_list:
                        line += f"{de['var_name']}, "
                    line = line[:-2]
                    line += ";\n"
                    lines.append(line)
                else:
                    lines.append(f"//\tpublic DEDetector de_1, de_2;\n")

                # Add EDetectors
                if e_list:
                    line = "\tpublic EDetector "
                    for e in e_list:
                        line += f"{e['var_name']}, "
                    line = line[:-2]
                    line += ";\n"
                    lines.append(line)
                else:
                    lines.append(f"//\tpublic EDetector e_1, e_2;\n")

                # Add TPDetectors
                if tp_list:
                    line = "\tpublic TPDetector "
                    for tp in tp_list:
                        line += f"{tp['var_name']}, "
                    line = line[:-2]
                    line += ";\n"
                    lines.append(line)
                else:
                    lines.append(f"//\tpublic TPetector tp_a, tp_b;\n")

                # Add QDetectors
                if q_list:
                    line = "\tpublic QDetector "
                    for q in q_list:
                        line += f"{q['var_name']}, "
                    line = line[:-2]
                    line += ";\n"
                    lines.append(line)
                else:
                    lines.append(f"//\tpublic QDetector q_1, q_2;\n")

            else:
                lines.append(line)

    _write_data(tk1_path, lines)

def _write_detectors_init_tk1(init_tk1_path, data):
    lines = []

    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write detectors here" in line:
                for detector in data:
                    line = f"\t\ttk.{detector['var_name']}"
                    line = line.ljust(12)
                    line += f"= new {detector['class_name'].value}"
                    line = line.ljust(29)
                    line += f"(\"{detector['detector_name']}\""
                    line = line.ljust(38)
                    line += f", tk.{detector['move_name']}"
                    line = line.ljust(46)
                    if detector["class_name"] == DetectorType.TP:
                        line += f",   false ,        true ,                  true );\n"
                    else:
                        line += f",    true ,        true ,                  true );\n"
                    lines.append(line)
            else:
                lines.append(line)

    _write_data(init_tk1_path, lines)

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

        get_plan_data = data.get(number, None)
        if not get_plan_data:
            program_number = next(iter(data)) # get first key
            sy = data[program_number][0]
            cycle = data[program_number][1]
            comment = f"P{str(program_number).zfill(2)}"

            return str(number).zfill(2), sy, cycle, comment

        program_number = number # get first key
        sy = data[program_number][0]
        cycle = data[program_number][1]
        comment = f"ACTIVE"
        return str(program_number).zfill(2), sy, cycle, comment

    lines = []

    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write plans here" in line:
                for num in range(1, 33):
                    program_number, sy, cycle, comment = get_plan_data(data, num)

                    # print(f"program_number: {program_number}, sy: {sy}, cycle: {cycle}, comment: {comment}")
                    line = f"\t\ttk.p{program_number}         = new VAProg(    tk         , \"P{program_number}\"   ,  {str(int(program_number)).rjust(2)}  ,    {str(int(cycle)).rjust(3)},    {str(int(sy)).rjust(3)},    {str(int(sy)).rjust(3)},      999 ,   0 );// {str(int(program_number)).rjust(2)} - {comment}\n"
                    lines.append(line)
            else:
                lines.append(line)

    _write_data(init_tk1_path, lines)

def _create_stages_files(stages_path, data: list[dict], junction_number: int):
    for stage in data:
        if stage['name'] == "A":
            continue
        code = get_nta_stage(stage['name'], junction_number)
        file_name = f"Phase{stage['name']}.java"

        _write_data(stages_path / file_name, code)

def _create_phue_files(package_project_path, data: list[dict], junction_number: int):
    for phue in data:
        phue_name = f"{phue['image_out']}{phue['image_in']}"

        code = get_nta_phue(phue_name, phue['transitions'], junction_number)
        file_name = f"Phue{phue_name}.java"

        _write_data(package_project_path / file_name, code)

def _write_stages_here_tk1(tk1_path, data):
    lines = []
    A_line = ""
    stages_lines = "\tpublic Stage "

    with open(tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write stages here" in line:
                for item in data:
                    if item['name'] == "A":
                        A_line = f"\tpublic MainStage PhA;\n"
                        continue
                    stages_lines += f"Ph{item['name']}, "
                stages_lines = stages_lines[:-2]
                stages_lines += ";\n"
                lines.append(A_line)
                lines.append(stages_lines)
            else:
                lines.append(line)
    _write_data(tk1_path, lines)

def _write_stages_here_init_tk1(init_tk1_path, data):

    def _saperate_data(data):
        A_stage = None
        stage_list = []

        for item in data:
            if item['name'] == 'A':
                A_stage = item
            else:
                stage_list.append(item)

        return A_stage, stage_list

    lines = []
    A_stage, stage_list = _saperate_data(data)

    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write A stage here" in line:
                line = f"\t\ttk.MainPhase = tk.PhA = new PhaseA(tk, \"PhaseA\"            ,    {str(A_stage['number']).rjust(2)} , new int[] "
                line += "{"
                line += f"{str(A_stage['skeleton']).rjust(2)} "
                line += "} , new int[] { 0 } , "
                line += f"{str(A_stage['is_police']).lower().ljust(5)}"
                line += "      , new Move[] {"
                for move in A_stage['moves']:
                    line += f"tk.{move}, "
                line = line[:-2]
                line += "});\n"
                lines.append(line)
            elif "write stages here" in line:
                for stage in stage_list:
                    line = f"\t\ttk.Ph{stage['name'].ljust(9)}= new Phase{stage['name'].ljust(9)}(tk, \"Phase{stage['name']}\""
                    line = line.ljust(54)
                    line += f",     {str(stage['number']).rjust(2)} ,   {str(stage['skeleton']).rjust(2)} , {str(stage['sp']).rjust(2)} , {str(stage['is_police']).lower().ljust(5)}"
                    line += "      , new Move[] {"
                    for move in stage['moves']:
                        line += f"tk.{move}, "
                    line = line[:-2]
                    line += "});\n"
                    lines.append(line)
            else:
                lines.append(line)

    _write_data(init_tk1_path, lines)

def _write_schedule_here(init_tk1_path, data, copy_sunday):
    lines = []

    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write schedule here" in line:
                # if sunday-thursday
                if copy_sunday:
                    # write sunday-thursday
                    sunday_data = data[0]
                    lines.append("\t\t// SUNDAY-THURSDAY\n")
                    for channel in sunday_data['channels']:
                        line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)},  true,  true,  true,  true, false, false,  true );\n"
                        lines.append(line)

                    # write friday
                    lines.append("\t\t// FRIDAY\n")
                    for channel in data[5]['channels']:
                        line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false, false, false, false,  true, false, false );\n"
                        lines.append(line)

                    # write saturday
                    lines.append("\t\t// SATURDAY\n")
                    for channel in data[6]['channels']:
                        line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false, false, false, false, false,  true, false );\n"
                        lines.append(line)

                else:
                    for idx, day in enumerate(data):
                        for channel in day['channels']:
                            if idx == 0:
                                line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false, false, false, false, false, false,  true );\n"
                                lines.append(line)
                            if idx == 1:
                                line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)},  true, false, false, false, false, false, false );\n"
                                lines.append(line)
                            if idx == 2:
                                line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false,  true, false, false, false, false, false );\n"
                                lines.append(line)
                            if idx == 3:
                                line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false, false,  true, false, false, false, false );\n"
                                lines.append(line)
                            if idx == 4:
                                line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false, false, false,  true, false, false, false );\n"
                                lines.append(line)
                            if idx == 5:
                                line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false, false, false, false,  true, false, false );\n"
                                lines.append(line)
                            if idx == 6:
                                line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false, false, false, false, false,  true, false );\n"
                                lines.append(line)
            else:
                lines.append(line)

    _write_data(init_tk1_path, lines)

def _write_io24_here(init_path, data):
    lines = []

    with open(init_path, "r", encoding="utf-8") as file:
        for line in file:
            if "set number of IO24 cards here" in line:
                for i in range (1, len(data) + 1):
                    lines.append(f"\t\tIO24 io{i}  = new IO24(cardsIndex++);\n")

            elif "write io24 channels here" in line:
                for card in data:
                    for channel in card['channels']:
                        if channel['name'] == "":
                            continue

                        line = "\t\tnew IoKanal ("
                        # if not channel['is_special']:
                        #     line = f"Var.tk1."
                        line += f"{channel['code'].ljust(19)}, io{card['card_number']}, {str(channel['channel']).rjust(2)});\n"
                        lines.append(line)
            else:
                lines.append(line)

    _write_data(init_path, lines)

def _write_io64_here(init_path, data):
    lines = []

    with open(init_path, "r", encoding="utf-8") as file:
        for line in file:
            if "init IO64 here" in line:
                continue
            elif "write io64 channels here" in line:
                for channel in data:
                    if channel['name'] == "":
                        continue
                    if channel['is_comment']:
                        line = "//"
                    else:
                        line = ""

                    line += "\t\tnew IoKanal ("
                    line += f"{channel['code'].ljust(27)}, io64, {str(channel['channel']).rjust(2)});\n"
                    lines.append(line)
            else:
                lines.append(line)

    _write_data(init_path, lines)

def _write_sk_here(init_path, data):
    lines = []
    blinkers_lines = []

    with open(init_path, "r", encoding="utf-8") as file:
        for line in file:
            if "set number of SK cards here" in line:
                for i in range (1, len(data) + 1):
                    lines.append(f"\t\tSK24 sk{i} = new SK24(cardsIndex++, (HwTeilknoten)Var.hwTk1);\n")

            elif "write sk channels here" in line:
                for card in data:
                    for channel in card['channels']:
                        is_blinker = False
                        if channel['name'] == "":
                            continue

                        line = f"\t\tnew SchaltKanal(Var.tk1.{channel['name'].ljust(4)}   , "

                        if channel['name'].startswith("B"):
                            is_blinker = True
                            line += "Move.lamber_nuge, hwAmber200,"
                        else:
                            if channel['color'] == TrafficColor.RED:
                                line += "Move.lred,   hwRed200  ,"
                            elif channel['color'] == TrafficColor.YELLOW:
                                line += "Move.lamber, hwAmber200,"
                            elif channel['color'] == TrafficColor.GREEN:
                                line += "Move.lgreen, hwGreen200,"
                            else:
                                raise Exception("Color not supported")

                        line += f" Hw.HF, sk{str(card['card_number']).ljust(2)},{str(channel['channel']).rjust(2)}"
                        if channel['name'].startswith("B"):
                            line += ", Hw.KK);\n"
                        else:
                            line += ", Hw.SK);\n"

                        if is_blinker:
                            blinkers_lines.append(line)
                        else:
                            lines.append(line)
                # add blinkers
                lines.append("\n")
                lines.append("\t\t//all blinkers, including conditioned (mutne),\n")
                lines.append("\t\t//have to be excluded  from current monitoring\n")
                lines.append("\t\t//therefore the last parameter must be Hw.KK\n")
                lines.append("\n")
                lines = lines + blinkers_lines

            else:
                lines.append(line)

    _write_data(init_path, lines)

def _write_nta_parameters_here(parameters_path, parameters_data, zero_params):

    lines = []

    with open(parameters_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write nta parameters here" in line:
                # write the indexes
                line = "\tstatic final int[] parameters_indexes_stucture_1 = {  1,"
                parameters_len = len(next(iter(parameters_data.values())))
                number_of_idxes = parameters_len - 1
                for i in range(2, 2 + number_of_idxes):
                    line += f"  {str(i).rjust(2)},"
                line = line[:-1]
                line += "};\n"

                # write comments
                line += "	//													ver  str  cyc   sy   sy   sy  off  "
                number_of_sp = (len(next(iter(parameters_data.values())))-7) // 3
                for i in range(1, 1 + number_of_sp):
                    line += f"sp{i}  "
                    line += f"sp{i}  "
                    line += f"sp{i}  "
                line += "\n"

                # write comments 2
                line += "	//                                                                 min  max type  set  "
                for i in range(1, 1 + number_of_sp):
                    line += f"min type  max  "
                line += "\n"

                # write parameters
                first_plan = next(iter(parameters_data))
                first_parameters = next(iter(parameters_data.values()))
                is_coppied = False
                lines.append(line)

                for i in range(1, 32 + 1):
                    if i == 32 and zero_params:
                        line = f"//	static int[]       DVI35_P{str(i).zfill(2)}                     = "
                    else:
                        line = f"	static int[]       DVI35_P{str(i).zfill(2)}                     = "
                    data = parameters_data.get(str(i), [])
                    if not data:
                        data = first_parameters
                        is_coppied = True
                    line += "{"
                    for idx, value in enumerate(data):
                        line += f"{str(data[idx]).rjust(3)}, "
                    line = line[:-2]
                    line += "};"
                    if is_coppied:
                        line += f" // PR{first_plan.zfill(2)}\n"
                    else:
                        line += f" // ACTIVE\n"
                    lines.append(line)

                if zero_params:
                    line = f"	static int[]       DVI35_P32                     = "
                    data = parameters_data.get(str(32), [])
                    if not data:
                        data = first_parameters
                        is_coppied = True
                    line += "{"
                    for _ in range(len(data)):
                        line += f"{str(0).rjust(3)}, "
                    line = line[:-2]
                    line += "}; // SK\n"
                    lines.append(line)

            else:
                lines.append(line)

    with open(parameters_path, "w", encoding="utf-8") as file:
        file.writelines(lines)

def _write_data(path, data):
    with open(path, "w", encoding="utf-8") as file:
        file.writelines(data)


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

