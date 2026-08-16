import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLineEdit, QVBoxLayout


class Window(QWidget):
    def __init__(self):
        super().__init__()

        self.line_edit = QLineEdit()
        self.line_edit.textEdited.connect(self.on_text_edited)

        layout = QVBoxLayout()
        layout.addWidget(self.line_edit)
        self.setLayout(layout)

    def on_text_edited(self, text):
        print("המשתמש כתב:", text)


app = QApplication(sys.argv)

window = Window()
window.show()

sys.exit(app.exec())