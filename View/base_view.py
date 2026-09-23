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

    def show_error(self, msg, title="שגיאה"):
        QMessageBox.critical(self, title, msg)

    def show_message(self, msg, title="הודעה"):
        QMessageBox.information(self, title, msg)

    def clear_widget_from_layout(self, layout_list):
        """
        This method clears the layout from all his widgets.

        :param layout_list: List of layouts to clear.
        :return: None
        """
        for row in layout_list:
            # Warning: 'row.takeAt(0)' remove from first item in the 'row' list, I added just widgets, so I just remove them, it someone will add in the future any layout they will be removed from 'row' but still exist in Qt and because it belongs to Qt the garbage collector will not remove them
            while row.count():  # return how many 'QLayoutItem' exist in the list of 'QLayoutItem'
                item = row.takeAt(
                    0)  # get the first QLayoutItem of the layout 'row' and remove him from the list of the 'QLayoutItem'
                widget = item.widget()  # get the widget
                if widget:
                    widget.deleteLater()  # remove widget (when widget remove -> all his layouts and children removed also), safer not remove now so he will be removed safely later by Qt
