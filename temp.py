from PyQt6.QtWidgets import QApplication, QWidget, QComboBox, QLabel, QVBoxLayout

app = QApplication([])

window = QWidget()
layout = QVBoxLayout()

combo = QComboBox()
combo.addItems(["בננה", "בננה", "תפוז"])

label = QLabel("בחר פרי")

combo.setEditable(True)

combo.editTextChanged.connect(
    lambda text: print(f"הוקלד: {text}")
)

layout.addWidget(combo)
layout.addWidget(label)

window.setLayout(layout)
window.show()

app.exec()