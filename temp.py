import sys

from PyQt6.QtCore import QTime
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QTimeEdit,
    QPushButton,
)


app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("QTimeEdit Signals")

layout = QVBoxLayout(window)

label = QLabel("בחר שעה:")
qtime = QTime(12, 30)


time_edit = QTimeEdit()
time_edit.setTime(qtime)

# button = QPushButton("Set 18:45")


# ============================================================
# QTimeEdit signals
# ============================================================

# מופעל כאשר השעה משתנה
def on_time_changed(time):
    print("timeChanged:")
    print("  time =", time.toString("HH:mm:ss"))


# # מופעל כאשר המשתמש מסיים לערוך את הערך
# def on_editing_finished():
#     print("editingFinished")


# ============================================================
# Signals נוספים ש-QTimeEdit יורש מ-QAbstractSpinBox
# ============================================================

# # כאשר ה-widget מקבל Focus
# def on_focus_in(event):
#     print("focusInEvent")
#
#
# # כאשר ה-widget מאבד Focus
# def on_focus_out(event):
#     print("focusOutEvent")
#
#
# # שינוי טקסט שהוצג/הוזן
# def on_text_changed(text):
#     print("textChanged:")
#     print("  text =", text)


# ============================================================
# חיבור signals
# ============================================================

time_edit.timeChanged.connect(on_time_changed)
time_edit.setTime(QTime(14, 30, 0))
time_edit.setTime(QTime(15, 30, 0))


# time_edit.editingFinished.connect(on_editing_finished)

# QTimeEdit לא מספק textChanged כ-signal רגיל משלו.
# אם רוצים לעקוב אחר הטקסט המוצג, אפשר להשתמש ב-lineEdit:
# time_edit.lineEdit().textChanged.connect(on_text_changed)


# ============================================================
# כפתור שמשנה את השעה
# ============================================================

# def set_time():
#     time_edit.setTime(QTime(18, 45, 0))


# button.clicked.connect(set_time)


layout.addWidget(label)
layout.addWidget(time_edit)
# layout.addWidget(button)

window.resize(300, 150)
window.show()

sys.exit(app.exec())