from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit


app = QApplication([])

window = QWidget()
layout = QVBoxLayout(window)

line_edit = QLineEdit()
line_edit.setText("Hello")
line_edit.setAlignment(Qt.AlignmentFlag.AlignCenter)

layout.addWidget(line_edit)


window.resize(400, 100)
window.show()

app.exec()