import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QLabel, QSpinBox
from PyQt6.QtGui import QIntValidator


class NumberExampleWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QLineEdit Number Validation Example")
        self.resize(300, 200)

        layout = QVBoxLayout()

        # --- אפשרות 1: QLineEdit עם QIntValidator ---
        layout.addWidget(QLabel("1. QLineEdit עם QIntValidator (מספרים בלבד):"))
        self.line_edit_numbers = QLineEdit()

        # מגדירים Validator למספרים בלבד (אפשר להוסיף טווח, למשל בין 0 ל-999)
        validator = QIntValidator(0, 999)
        self.line_edit_numbers.setValidator(validator)
        self.line_edit_numbers.setPlaceholderText("הקלד רק מספרים (0-999)...")

        # חיבור הסיגנל למתודה
        self.line_edit_numbers.textChanged.connect(self.on_text_changed)

        layout.addWidget(self.line_edit_numbers)

        # --- אפשרות 2: QSpinBox (רכיב מספרים מובנה ומומלץ) ---
        layout.addWidget(QLabel("2. QSpinBox (חלופה מומלצת למספרים):"))
        self.spin_box = QSpinBox()
        self.spin_box.setRange(0, 999)  # טווח מספרים

        layout.addWidget(self.spin_box)

        self.setLayout(layout)

    def on_text_changed(self, text):
        """המתודה הזו רצה אוטומטית בכל פעם שהטקסט משתנה"""
        print(f"הערך החדש ב-QLineEdit הוא: {text}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NumberExampleWindow()
    window.show()
    sys.exit(app.exec())