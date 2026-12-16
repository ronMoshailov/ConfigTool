from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QMessageBox, QDialog, QPlainTextEdit, QVBoxLayout

from View.base_layout_view import BaseLayoutView


class BaseView(BaseLayoutView):
    """
    Base class for all views in the application.

    Provides common UI functionality shared by all views: showing/hiding the view,
    displaying error and information messages, clearing layouts, and showing
    read-only text (such as generated code) in a dialog.
    """

    def __init__(self):
        """
        Initialize the base view.
        """
        super().__init__()
        # self.setObjectName("RootWidget")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True) # ask from the engine style of Qt to color the background of the widget (QWidget not always active this)

    def hide_view(self):
        """
        Hide the view without destroying it.

        :return: None
        """
        self.hide()

    def show_error(self, msg, title="שגיאה"):
        """
        Show an error message box.

        :param msg: The error message to display.
        :param title: The window title of the message box.
        :return: None
        """
        QMessageBox.critical(self, title, msg)

    def show_message(self, msg, title="הודעה"):
        """
        Show an information message box.

        :param msg: The message to display.
        :param title: The window title of the message box.
        :return: None
        """
        QMessageBox.information(self, title, msg)

    def clear_widget_from_layout(self, layout_list):
        """
        Clear all widgets and nested layouts from each layout in the given list.

        The layouts themselves are kept (only their contents are removed), so they
        can be refilled. Widgets are deleted via deleteLater(), i.e. safely by Qt
        on the next event-loop iteration. None entries in the list are skipped.

        :param layout_list: Iterable of QLayout objects to clear (may contain None).
        :return: None
        """
        for row in layout_list:
            # Warning: 'row.takeAt(0)' remove from first item in the 'row' list, I added just widgets, so I just remove them, it someone will add in the future any layout they will be removed from 'row' but still exist in Qt and because it belongs to Qt the garbage collector will not remove them
            if row is None:
                continue
            self._clear_layout_recursive(row)

    def _clear_layout_recursive(self, layout):
        """
        Recursively remove and delete all items of a layout.

        For each item in the layout:
        - If it is a widget, schedule it for deletion (its children go with it).
        - If it is a nested layout, clear it recursively and then schedule the
          nested layout itself for deletion.
        - Other items (e.g. spacers) are simply removed from the layout.

        :param layout: The QLayout to clear.
        :return: None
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


    def display_dialog(self, text: str):
        """
        Show text (e.g. generated code) in a modal, read-only dialog.

        Blocks until the user closes the dialog.

        :param text: The text to display, as a single string or a list of strings
                     (list items are joined without a separator, so each item
                     should already end with a newline if needed).
        :return: None
        """
        dialog = QDialog()
        dialog.setWindowTitle("קוד")
        dialog.resize(900, 650)

        text = QPlainTextEdit(text)
        text.setReadOnly(True)

        layout = QVBoxLayout(dialog)
        layout.addWidget(text)

        dialog.exec()
