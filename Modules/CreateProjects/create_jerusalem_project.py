import re
import shutil
from pathlib import Path

from PyQt6.QtWidgets import QFileDialog, QApplication

from Modules.Constants.paths import JERUSALEM_TEMPLATE_PATH
from Modules.Constants.enums import TrafficColor, Entity
from Modules.Services.create_code import get_settings_code_v2, get_moves_tk1_code, get_moves_init_tk1_code, \
    get_detectors_tk1_code, get_matrix_code, get_detectors_init_tk1_code, get_stage_tk1_code, \
    get_phue_tk1_code, get_phue_init_tk1_code, get_fdpp_schedule_code, get_jerusalem_parameters_code, \
    get_sk_channels_code_v1, get_io24_channels_code_v1, get_stage_init_tk1_code, get_detectors_gap_code, \
    get_stage_parameters_code, get_stage_parameters_declaration_code
from Modules.TemplateCode.phue_template_jerusalem import get_jerusalem_phue
from Modules.TemplateCode.stages_template_jerusalem import get_jerusalem_stage


# ============================== Public API ============================== #
def create_jerusalem_project(all_data: dict) -> None:
    """
    Public API for create jerusalem project

    __________________________________________________________________________________________
    General:
        The function create the project with the data from the models.
        First, create/copy a template project to a location the user will ask.
        Second, create in project the stage java files.
        Third, create in project the phue java files.
        Forth, rename the package folder file.
        Fifth, rename the package in all the files.

    __________________________________________________________________________________________
    The order of the writing:
        * settings - init.java
        * signal groups - Tk1.java
        * signal groups - InitTk1.java
        * matrix - InitTk1.java
        * detectors - Tk1.java
        * detectors - InitTk1.java
        * stage - Tk1.java
        * stage - InitTk1.java
        * phue - Tk1.java
        * phue - InitTk1.java
        * schedule - InitTk1.java
        * SK - init.java
        * IO24 - init.java
        * IO64 - init.java
        * parameters - ParametersJerusalem.java

    """
    folder_path = QFileDialog.getExistingDirectory(QApplication.activeWindow(), "Select folder")
    if not folder_path:
        return

    # Set paths
    destination_path        = Path(folder_path) / "GeneratedProject"

    project_package_path    = destination_path / "Code" / "src" / "j0000"
    tk1_path                = destination_path / "Code" / "src" / "j0000" / "Tk1.java"
    init_path               = destination_path / "Code" / "src" / "j0000" / "Init.java"
    init_tk1_path           = destination_path / "Code" / "src" / "j0000" / "InitTk1.java"
    parameters_path         = destination_path / "Code" / "src" / "j0000" / "ParametersJerusalem.java"
    project_file            = destination_path / "Code" / ".project"

    # ===== Pre-Writing ===== #
    _copy_template(destination_path)

    _create_stages_files(project_package_path, all_data[Entity.IMAGE], all_data[Entity.SETTINGS]['junction_num'])
    _create_phue_files(project_package_path, all_data[Entity.PHUE], all_data[Entity.SETTINGS]['junction_num'])

    # ===== Writing ===== #
    _write_settings(init_path, all_data[Entity.SETTINGS])
    _write_moves_tk1(tk1_path, all_data[Entity.SIGNAL_GROUP])
    _write_moves_init_tk1(init_tk1_path, all_data[Entity.SIGNAL_GROUP])
    _write_matrix(init_tk1_path, all_data[Entity.MATRIX])
    _write_detectors_tk1(tk1_path, all_data[Entity.DETECTOR])
    _write_detectors_init_tk1(init_tk1_path, all_data[Entity.DETECTOR])
    _write_stages_here_tk1(tk1_path, all_data[Entity.IMAGE])
    _write_stages_here_init_tk1(init_tk1_path, all_data[Entity.IMAGE])
    _write_phue_tk1(tk1_path, all_data[Entity.PHUE])
    _write_phue_init_tk1(init_tk1_path, all_data[Entity.PHUE])
    _write_schedule_here(init_tk1_path, all_data[Entity.SCHEDULE], all_data["cody_sunday"])
    _write_sk_here(init_path, all_data[Entity.SK])
    _write_io24_here(init_path, all_data[Entity.IO24])
    # _write_io64_here(init_path, all_data[Entity.IO64])
    _write_jerusalem_parameters_here(parameters_path, all_data[Entity.PARAM_JERUSALEM], all_data[Entity.DETECTOR], True)

    # Rename files
    old_package_path = destination_path / "Code" / "src" / "j0000"
    package_path = destination_path / "Code" / "src" / f"j{all_data[Entity.SETTINGS]['junction_num']}"
    old_package_path.rename(package_path)

    # rename j0000 from the files
    src_path = destination_path / "Code" / "src"
    for java_file in src_path.rglob("*.java"):
        content = java_file.read_text(encoding="utf-8")
        if "j0000" in content:
            java_file.write_text(content.replace("j0000", f"j{all_data[Entity.SETTINGS]['junction_num']}"), encoding="utf-8")

    _write_project_name(all_data[Entity.SETTINGS], project_file)

def create_stages(data):
    folder_path = QFileDialog.getExistingDirectory(QApplication.activeWindow(), "Select folder")
    if not folder_path:
        return

    # Set paths
    destination_path        = Path(folder_path) / "StagesFiles"

    _create_stages_files(destination_path, data, 0)

def create_phues(data):
    folder_path = QFileDialog.getExistingDirectory(QApplication.activeWindow(), "Select folder")
    if not folder_path:
        return

    # Set paths
    destination_path        = Path(folder_path) / "PhuesFiles"

    _create_phue_files(destination_path, data, 0)

# ============================== Pre-Writing ============================== #
def _write_project_name(data, path):
    #
    project_name = data['junction_name'].replace("/", "-").lower()
    project_name = re.split(r"version", project_name, maxsplit=1)[0]
    project_name = project_name.rstrip(" -")
    project_name = project_name.title()

    project_number = data['junction_num']

    #
    content = path.read_text(encoding="utf-8")
    content = content.replace("<name>ProjectNameTemplate</name>", f"<name>j{project_number} - {project_name}</name>")
    path.write_text(content, encoding="utf-8")

def _copy_template(destination_path: Path) -> None:
    """
    Create copy of the template project to the destination.
    If folder with the same name exists, delete it and then create a new one.

    :param destination_path: Target folder of place the folder of the project
    """
    if destination_path.exists():
        shutil.rmtree(destination_path)
    shutil.copytree(JERUSALEM_TEMPLATE_PATH, destination_path)

def _create_stages_files(stages_path: Path, data: list[dict], junction_number: int) -> None:
    """
    Create the files of all the stages (instead of A).

    :param stages_path: Path to the folder that the java files of the stages should be created.
    :param data: The data from the models.
    :param junction_number: Number of the junction.
    """
    for stage in data:
        if stage['name'] == "A":
            continue
        code = get_jerusalem_stage(stage, junction_number)
        file_name = f"Phase{stage['name']}.java"

        _write_data(stages_path / file_name, code)

def _create_phue_files(package_project_path: Path, data: list[dict], junction_number: int):
    """
    Create the files of all the phues.

    :param package_project_path: Path to the folder that the java files of the phues should be created.
    :param data: The data from the models.
    :param junction_number: Number of the junction.
    """
    for phue in data:
        phue_name = f"{phue['image_out']}{phue['image_in']}"

        code = get_jerusalem_phue(phue_name, phue['transitions'], junction_number)
        file_name = f"Phue{phue_name}.java"

        _write_data(package_project_path / file_name, code)

# ============================== Write ============================== #
def _write_settings(init_path: Path, data: dict) -> None:
    """
    Write the settings of the junction.
    Change located at 'init.java' in the row "write settings here"

    :param init_path: The path to the file 'init.java'.
    :param data: Dictionary with all the data.
    """
    lines = []

    with open(init_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write settings here" in line:
                code = get_settings_code_v2(data)
                lines.extend(code)
            elif "write first ext here" in line:
                lines.append(f"\t\tVar.controller = new Controller(Var.tk1 = new Tk1(tk1Name, Var.hwTk1, false,       {str(int(data['first_ext'])).rjust(2)}));\n")
            else:
                lines.append(line)

    _write_data(init_path, lines)

def _write_moves_tk1(tk1_path: Path, data:list[dict]) -> None:
    """
    Write the declaration of signal groups.
    Change located at 'Tk1.java' in the row "write moves here"

    :param tk1_path: The path to the file 'Tk1.java'.
    :param data: List of dictionaries with all the data.
    """

    lines = []

    with open(tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write moves here" in line:
                code = get_moves_tk1_code(data)
                lines.extend(code)
            else:
                lines.append(line)

    _write_data(tk1_path, lines)

def _write_moves_init_tk1(init_tk1_path, data):
    """
    Write the initialization of the signal groups.
    Change located at 'InitTk1.java' in the row "write moves here"

    :param init_tk1_path: The path to the file 'init_tk1.java'.
    :param data: List of dictionaries with all the data.
    """
    lines = []

    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write moves here" in line:
                code = get_moves_init_tk1_code(data)
                lines.extend(code)
            else:
                lines.append(line)

    _write_data(init_tk1_path, lines)
#
def _write_matrix(init_tk1_path: Path, data: list[dict]):
    """
    Write the inter-green matrix code.
    Change located at 'InitTk1.java' in the row "write matrix here"

    :param init_tk1_path: The path to the file 'InitTk1.java'.
    :param data: List of dictionaries with all the data. for example: [{'in': 'k5', 'out': 'k1', 'time': 4}, {'in': 'k6', 'out': 'k1', 'time': 4}]
    """
    # write
    lines = []
    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write matrix here" in line:
                lines.extend(get_matrix_code(data))
            else:
                lines.append(line)

    _write_data(init_tk1_path, lines)

def _write_detectors_tk1(tk1_path: Path, data: list[dict]) -> None:
    """
    Write the declaration of the detectors.
    Change located at 'Tk1.java' in the row "write detectors here"

    :param tk1_path: The path to the file 'Tk1.java'.
    :param data: List of dictionaries with all the data.
    """
    lines = []

    with open(tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write detectors here" in line:
                lines.extend(get_detectors_tk1_code(data))
            else:
                lines.append(line)

    _write_data(tk1_path, lines)

def _write_detectors_init_tk1(init_tk1_path: Path, data: list[dict]) -> None:
    """
    Write the initialization of the detectors.
    Change located at 'InitTk1.java' in the row "write detectors here"

    :param init_tk1_path: The path to the file 'InitTk1.java'.
    :param data: List of dictionaries with all the data.
    """

    lines = []

    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write detectors here" in line:
                lines.extend(get_detectors_init_tk1_code(data))
            else:
                lines.append(line)

    _write_data(init_tk1_path, lines)

def _write_stages_here_tk1(tk1_path: Path, data: list[dict]):
    """
    Write the declaration of the stages.
    Change located at 'Tk1.java' in the row "write stages here"

    :param tk1_path: The path to the file 'Tk1.java'.
    :param data: List of dictionaries with all the data.
    """
    lines = []

    with open(tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write stages here" in line:
                lines.extend(get_stage_tk1_code(data))
            else:
                lines.append(line)
    _write_data(tk1_path, lines)

def _write_stages_here_init_tk1(init_tk1_path: Path, data: list[dict]):
    """
    Write the initialization of the stages.
    Change located at 'InitTk1.java' in the row "write stages here"

    Example:
 		tk.PhEQA       = new PhaseEQA     (tk, "PhaseEQA"   , 11     ,    0 , true            , new Move[] {tk.k1, tk.k3, tk.pc, tk.pe, tk.pg, tk.Bc});
 		tk.PhB         = new PhaseB       (tk, "PhaseB"     , 20     ,    1 , true            , new Move[] {tk.k1, tk.k7, tk.pb, tk.pd, tk.pe, tk.pg, tk.Bb});
 		tk.PhB1        = new PhaseB1      (tk, "PhaseB1"    , 21     ,    1 , true            , new Move[] {tk.k7, tk.pa, tk.pb, tk.pd, tk.pe, tk.pf, tk.pg, tk.Bb});
 		tk.PhC         = new PhaseC       (tk, "PhaseC"     , 30     ,    1 , true            , new Move[] {tk.k5, tk.pa, tk.pd, tk.pf});

    :param init_tk1_path: The path to the file 'InitTk1.java'.
    :param data: List of dictionaries with all the data.
    """

    lines = []

    main_stage_code, regular_stage_code = get_stage_init_tk1_code(data, sp_flag=False)
    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write A stage here" in line:
                lines.append(main_stage_code)
            elif "write stages here" in line:
                # for stage in stage_list:
                #     line = f"\t\ttk.Ph{stage['name'].ljust(9)}= new Phase{stage['name'].ljust(9)}(tk, \"Phase{stage['name']}\""
                #     line = line.ljust(54)
                #     line += f",     {str(stage['number']).rjust(2)} ,   {str(stage['skeleton']).rjust(2)} , {str(stage['sp']).rjust(2)} , {str(stage['is_police']).lower().ljust(5)}"
                #     line += "      , new Move[] {"
                #     for move in stage['moves']:
                #         line += f"tk.{move}, "
                #     line = line[:-2]
                #     line += "});\n"
                #     lines.append(line)
                lines.extend(regular_stage_code)
            else:
                lines.append(line)

    _write_data(init_tk1_path, lines)

def _write_phue_tk1(tk1_path, data):
    """
    Write the declaration of the phues.
    Change located at 'Tk1.java' in the row "write phue here"

    :param tk1_path: The path to the file 'Tk1.java'.
    :param data: List of dictionaries with all the data.
    """
    lines = []

    with open(tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write phue here" in line:
                lines.extend(get_phue_tk1_code(data))
            else:
                lines.append(line)
    _write_data(tk1_path, lines)

def _write_phue_init_tk1(init_tk1_path: Path, data: list[dict]) -> None:
    """
    Write the initialization of the phues.
    Change located at 'InitTk1.java' in the row "write phue here"

    :param init_tk1_path: The path to the file 'InitTk1.java'.
    :param data: List of dictionaries with all the data.
    """
    lines = []

    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write phue here" in line:
                lines.extend(get_phue_init_tk1_code(data))
            else:
                lines.append(line)

    _write_data(init_tk1_path, lines)

def _write_schedule_here(init_tk1_path: Path, data: list[dict], copy_sunday: bool):
    """
    Write the schedule.
    Change located at 'InitTk1.java' in the row "write schedule here"

    :param init_tk1_path: The path to the file 'InitTk1.java'.
    :param data: List of dictionaries with all the data.
    :param copy_sunday: Boolean value that present if sunday copy to monday-thursday.
    """
    lines = []

    with open(init_tk1_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write schedule here" in line:
                lines.extend(get_fdpp_schedule_code(data, copy_sunday))
            else:
                lines.append(line)

    _write_data(init_tk1_path, lines)

def _write_sk_here(init_path: Path, data: list[dict]):
    """
    Write the initialization SK and all the channels.
    Change located at 'Init.java' in the row "set number of SK cards here" and "write sk channels here"


    :param init_path: The path to the file 'Init.java'.
    :param data: List of dictionaries with all the data.
    """

    lines = []

    with open(init_path, "r", encoding="utf-8") as file:
        for line in file:
            if "set number of SK cards here" in line:
                for i in range (1, len(data) + 1):
                    lines.append(f"\t\tSK24 sk{i} = new SK24(cardsIndex++, (HwTeilknoten)Var.hwTk1);\n")

            elif "write sk channels here" in line:
                lines.extend(get_sk_channels_code_v1(data))
            else:
                lines.append(line)

    _write_data(init_path, lines)

def _write_io24_here(init_path: Path, data: list[dict]):
    """
    Write the initialization IO24 card and all the IO24 channels.
    Change located at 'Init.java' in the row "set number of IO24 cards here" and "write io24 channels here"


    :param init_path: The path to the file 'Init.java'.
    :param data: List of dictionaries with all the data.
    """
    lines = []

    with open(init_path, "r", encoding="utf-8") as file:
        for line in file:
            if "set number of IO24 cards here" in line:
                for i in range (1, len(data) + 1):
                    lines.append(f"\t\tIO24 io{i}  = new IO24(cardsIndex++);\n")

            elif "write io24 channels here" in line:
                lines.extend(get_io24_channels_code_v1(data))
            else:
                lines.append(line)

    _write_data(init_path, lines)

def _write_jerusalem_parameters_here(parameters_path, parameters_data, detectors_data, zero_params):
    """
    Write the parameters.
    Change located at 'ParametersJerusalem.java' in the row "write jerusalem parameters here"

    :param parameters_path: The path to the file 'ParametersJerusalem.java'.
    :param parameters_data:
    :param zero_params: Boolean value - flag the present if create empty program (program 32).
    """


    lines = []

    with open(parameters_path, "r", encoding="utf-8") as file:
        for line in file:
            if "write jerusalem parameters here" in line:
                lines.extend(get_jerusalem_parameters_code(parameters_data, zero_params))
            elif "write gap here" in line:
                lines.extend(get_detectors_gap_code(detectors_data))
            elif "write stage indexes here" in line:
                lines.extend(get_stage_parameters_code(parameters_data))
            elif "write parameters stage here" in line:
                lines.extend(get_stage_parameters_declaration_code(parameters_data))
            else:
                lines.append(line)

    _write_data(parameters_path, lines)

    # with open(parameters_path, "w", encoding="utf-8") as file:
    #     file.writelines(lines)

def _write_data(path, data: list | str):
    """
    Write the data to the file in the path.

    :param path: The path to the java file.
    :param data: String or list if the data of the file.
    :return:
    """
    path.parent.mkdir(parents=True, exist_ok=True)  # create the folder only if missing
    with open(path, "w", encoding="utf-8") as file:
        file.writelines(data)



# def _write_plans_init_tk1(init_tk1_path, data):
#
#     def get_plan_data(data:dict, number:int):
#         """
#
#         :param data:
#         :param number:
#         :return:
#         """
#         # data
#         program_number = ""
#         sy = ""
#         cycle = ""
#         comment = ""
#
#         get_plan_data = data.get(number, [])
#         if not get_plan_data:
#             program_number = next(iter(data)) # get first key
#             cycle = data[program_number][0]
#             sy = data[program_number][1]
#             if int(program_number) < 10:
#                 comment = f"P0{program_number}"
#             else:
#                 comment = f"P{program_number}"
#             return str(number).zfill(2), sy, cycle, comment
#
#         program_number = number # get first key
#         cycle = data[program_number][0]
#         sy = data[program_number][1]
#         comment = f"ACTIVE"
#         return str(program_number).zfill(2), sy, cycle, comment
#
#     lines = []
#
#     with open(init_tk1_path, "r", encoding="utf-8") as file:
#         for line in file:
#             if "write plans here" in line:
#                 for num in range(1, 33):
#                     program_number, sy, cycle, comment = get_plan_data(data, num)
#
#                     print(f"program_number: {program_number}, sy: {sy}, cycle: {cycle}, comment: {comment}")
#                     line = f"\t\ttk.p{program_number}         = new VAProg(    tk         , \"P{program_number}\"   ,  {str(int(program_number)).rjust(2)}  ,    {str(int(cycle)).rjust(3)},    {str(int(sy)).rjust(3)},    {str(int(sy)).rjust(3)},      999 ,   0 );// {int(program_number)} - {comment}\n"
#                     lines.append(line)
#             else:
#                 lines.append(line)
#
#     _write_data(init_tk1_path, lines)
#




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

