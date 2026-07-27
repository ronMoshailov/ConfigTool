from pathlib import Path
import os
import shutil

from PyQt6.QtWidgets import QFileDialog, QMessageBox

from Utilities.enums import Authority
from Utilities.variables import Var

class PathManager:
    """
    This class manages all the information about the paths of the files.
    """
    def __init__(self):
        # Data
        # self.path_project           = None

        # Source
        # self.path_init_src          = None
        # self.path_tk1_src           = None
        # self.path_init_tk1_src      = None
        # self.path_parameters_ta_src = None
        # self.dot_project_src        = None

        # Destination
        self.path_init_dst          = None
        self.path_tk1_dst           = None
        self.path_init_tk1_dst      = None
        self.path_parameters_ta_dst = None
        self.path_phue_folder_dst   = None
        self.path_phase_folder_dst  = None

        # self.path_cards_dst                 = None
        # self.path_parameters_ta_doc_dst     = None

        # self.path_json_dst          = None
        # self.dot_project            = None

    def create_project(self, view):
        """
        This method create new project and set the destinations paths
        """
        # user choose folder
        target_dir = QFileDialog.getExistingDirectory(view, "בחר תיקייה לשמירת הפרויקט")
        if not target_dir:
            return False

        # set source project path
        if Var.AUTHORITY == Authority.TEL_AVIV:
            source_folder = Path(os.path.join(Var.PROJECT_DIR, "Templates", "Tel Aviv"))
            default_package_name = "ta00"

        elif Var.AUTHORITY == Authority.JERUSALEM:
            source_folder = Path(os.path.join(Var.PROJECT_DIR, "Templates", "Jerusalem"))
            default_package_name = "j0000"

        elif Var.AUTHORITY == Authority.NETIVEI_ISRAEL_FALCON:
            source_folder = Path(os.path.join(Var.PROJECT_DIR, "Templates", "Maatz - Falcon"))
            default_package_name = "m0000"

        # set target project path
        target_dir = Path(target_dir)

        # set destinations paths
        dst                         = target_dir / f"{Var.PROJECT_NUMBER}"

        self.path_init_dst          = dst / "Code" / "src" / f"{Var.PROJECT_NUMBER}" / "init.java"
        self.path_tk1_dst           = dst / "Code" / "src" / f"{Var.PROJECT_NUMBER}" / "Tk1.java"
        self.path_init_tk1_dst      = dst / "Code" / "src" / f"{Var.PROJECT_NUMBER}" / "initTk1.java"
        self.path_parameters_ta_dst = dst / "Code" / "src" / f"{Var.PROJECT_NUMBER}" / "ParametersTelAviv.java"
        self.path_phue_folder_dst   = dst / "Code" / "src" / "phue"
        self.path_phase_folder_dst  = dst / "Code" / "src" / "phase"

        # self.dot_project            = dst / "Code" / ".project"
        #
        # self.path_cards_dst         = dst / "Docs" / "Cards.docx"
        # self.path_parameters_ta_doc_dst         = dst / "Docs" / "Parameters.docx"
        #
        # self.path_json_dst         = dst / "Lists" / f"{Var.PROJECT_NUMBER}.json"

        # If the folder exist remove it
        if dst.exists():
            shutil.rmtree(dst)

        # Copy the template project
        shutil.copytree(source_folder, dst)

        # update .project
        # with open(self.dot_project, "r", encoding="utf-8") as f:
        #     content = f.read()

        # content = content.replace(
        #     "<name>WriteProjectNameHere</name>",
        #     f"<name>{Var.PROJECT_NUMBER}</name>"
        # )

        # with open(self.dot_project, "w", encoding="utf-8") as f:
        #     f.write(content)

        #
        # def load_project_number_and_name(self):

        #
        self.path_phue_folder_dst.mkdir(parents=True, exist_ok=True)
        self.path_phase_folder_dst.mkdir(parents=True, exist_ok=True)

        # rename
        old_path = dst / "Code" / "src" / default_package_name
        new_path = dst / "Code" / "src" / f"{Var.PROJECT_NUMBER}"
        old_path.rename(new_path)

        QMessageBox.information(view, "הצלחה", "הפרויקט נשמר בהצלחה")
        return True

    def set_files_path(self, phue_paths):
        """
        This method set all the paths of the files that hold the data of the project
        """
        for root, dirs, files in os.walk(self.path_project):
            # ============================================================
            # os.walk returns:
            #   root - current path in the scan
            #   dirs - list of all the folders in root
            #   files - list of all the files in root
            # ============================================================
            for file in files:
                if file.lower() == "init.java":  # בודק בלי תלות ברישיות
                    self.path_init_src = os.path.join(root, file)
                elif file.lower() == "tk1.java":
                    self.path_tk1_src = os.path.join(root, file)
                elif file.lower() == "inittk1.java":
                    self.path_init_tk1_src = os.path.join(root, file)
                elif file.lower() == "parameterstelaviv.java":
                    self.path_parameters_ta_src = os.path.join(root, file)
                elif file.lower().startswith("phue") and file.lower().endswith(".java"):
                    path_to_add = os.path.join(root, file)
                    phue_paths.append(path_to_add)
                elif file.lower().startswith(".project"):
                    full_path = os.path.join(root, file)

                    with open(full_path, "r", encoding="utf-8") as f:
                        content = f.read()

                    start = content.find("<name>") + len("<name>")
                    end = content.find("</name>")
                    current_name = content[start:end]
                    Var.PROJECT_NAME = current_name

    def set_folder_path(self):
        """
        This method set the folder of the project
        """
        folder_path = QFileDialog.getExistingDirectory(None, "בחר תיקייה")  # choose folder window
        if not folder_path:
            return False
        self.path_project = folder_path
        return True

    def reset(self):
        # Data
        self.path_project           = None

        # Source
        self.path_init_src          = None
        self.path_tk1_src           = None
        self.path_init_tk1_src      = None
        self.path_parameters_ta_src = None
        self.dot_project_src        = None

        # Destination
        self.path_init_dst          = None
        self.path_tk1_dst           = None
        self.path_init_tk1_dst      = None
        self.path_parameters_ta_dst = None
        self.path_phue_folder_dst   = None
        self.path_phase_folder_dst  = None
