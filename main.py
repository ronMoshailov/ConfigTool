import gc
import sys

from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import QApplication

from Controllers.main_controller import MainController
from Utilities.style import *


def main():
    app = QApplication([])      # create the app, if you want to get arguments so 'sys.argv'
    # app.setStyleSheet(config_tool_style + push_button_style)  # ← לפני יצירת החלון
    # app.setStyle("Fusion")      # the QT manage alone the widgets (otherwise the OS manage, and it can make crashes)
    myApp = MainController()            # create main window
    # with open("style.qss", "r") as f:
    #     app.setStyleSheet(f.read())
    # window.showMaximized()    # show in full-screen
    # window.show()             # show the main window

    exit_code = app.exec()      # Qt start infinite loop
    sys.exit(exit_code)         # print the exit code


if __name__ == "__main__":
    main()

