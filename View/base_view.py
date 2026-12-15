from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QMessageBox, QDialog, QPlainTextEdit, QVBoxLayout

from View.base_layout_view import BaseLayoutView


class BaseView(BaseLayoutView):
    def __init__(self):
        super().__init__()
        # self.setObjectName("RootWidget")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True) # ask from the engine style of Qt to color the background of the widget (QWidget not always active this)

    def hide_view(self):
        self.hide()

    def show_error(self, msg, title="שגיאה"):
        QMessageBox.critical(self, title, msg)

    def show_message(self, msg, title="הודעה"):
        QMessageBox.information(self, title, msg)

    # def clear_widget_from_layout(self, layout_list):
    #     """
    #     This method clears the layout from all his widgets.
    #
    #     :param layout_list: List of layouts to clear.
    #     :return: None
    #     """
    #     for row in layout_list:
    #         if row is None:
    #             continue
    #         while row.count():
    #             item = row.takeAt(0)
    #             widget = item.widget()
    #             if widget:
    #                 widget.deleteLater()

    def clear_widget_from_layout(self, layout_list):
        """
        This method clears the layout from all its widgets and nested layouts.

        :param layout_list: List of layouts to clear.
        :return: None
        """
        for row in layout_list:
            # Warning: 'row.takeAt(0)' remove from first item in the 'row' list, I added just widgets, so I just remove them, it someone will add in the future any layout they will be removed from 'row' but still exist in Qt and because it belongs to Qt the garbage collector will not remove them
            if row is None:
                continue
            self._clear_layout_recursive(row)

    def _clear_layout_recursive(self, layout):
        """
        Helper method to recursively clear widgets and layouts from a layout.
        """
        while layout.count():   # return how many 'QLayoutItem' exist in the list of 'QLayoutItem'
            item = layout.takeAt(0) # get the first QLayoutItem of the layout 'row' and remove him from the list of the 'QLayoutItem'
            if item is None:
                continue

            # 1. בדיקה האם מדובר ב-Widget
            widget = item.widget() # get the widget
            if widget:
                widget.deleteLater() # remove widget (when widget remove -> all his layouts and children removed also), safer not remove now so he will be removed safely later by Qt
                continue

            # 2. בדיקה האם מדובר ב-Layout פנימי
            nested_layout = item.layout()
            if nested_layout:
                # ניקוי כל מה שבתוך הלייאאוט הפנימי
                self._clear_layout_recursive(nested_layout)
                # מחיקת הלייאאוט עצמו בצורה בטוחה
                nested_layout.deleteLater()


    def display_window(self, text):
        dialog = QDialog()
        dialog.setWindowTitle("קוד")
        dialog.resize(900, 650)

        text = QPlainTextEdit(text)
        text.setReadOnly(True)

        layout = QVBoxLayout(dialog)
        layout.addWidget(text)

        dialog.exec()
