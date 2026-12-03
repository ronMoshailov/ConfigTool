import sys

from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication

from Controllers.main_controller import MainController
from Modules.Constants.paths import ICON_PATH


def main():
    app = QApplication([]) # create the app, if you want to get arguments so 'sys.argv'
    icon = QIcon(str(ICON_PATH))
    app.setWindowIcon(icon) # must be set BEFORE the window is created
    myApp = MainController() # create main window

    exit_code = app.exec() # Qt start infinite loop
    sys.exit(exit_code) # print the exit code


if __name__ == "__main__":
    main()

