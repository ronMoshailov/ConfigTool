import sys

from PyQt6.QtCore import QTime
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QTimeEdit, QPushButton,
)


app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("QTimeEdit Signals")
button = QPushButton()

layout = QVBoxLayout(window)

time_edit = QTimeEdit()
time_edit.setTime(QTime(12, 30))

def on_text_changed(text):
    print("textChanged:")
    print("  text =", text)
time_edit.lineEdit().textChanged.connect(on_text_changed)


# ============================================================

layout.addWidget(time_edit)
layout.addWidget(button)

window.resize(300, 150)
window.show()

sys.exit(app.exec())