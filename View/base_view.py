from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QMessageBox

from View.base_layout_view import BaseLayoutView


class BaseView(BaseLayoutView):
    def __init__(self):
        super().__init__()
        # self.setObjectName("RootWidget")
        # self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True) # ask from the engine style of Qt to color the background of the widget (QWidget not always active this)

    def hide_view(self):
        self.hide()

    def show_error(self, msg):
        QMessageBox.critical(self, "שגיאה", msg)

    def show_message(self, msg):
        QMessageBox.information(self, "הודעה", msg)
