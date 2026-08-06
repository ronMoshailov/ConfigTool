import sys

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QListWidget, QListWidgetItem, QWidget, QVBoxLayout

app = QApplication([])

window = QWidget()
layout = QVBoxLayout(window)

list_widget = QListWidget()
# list_widget.setMouseTracking(True)
layout.addWidget(list_widget)

# מאפשר itemEntered
# list_widget.setMouseTracking(True)

# יצירת פריטים
for text in ["Apple", "Banana", "Cherry", "Orange"]:
    item = QListWidgetItem(text)
    # item.setFlags(item.flags() | Qt.ItemFlag.ItemIsEditable | Qt.ItemFlag.ItemIsUserCheckable)
    # item.setFlags(item.flags() | Qt.ItemFlag.ItemIsEditable)
    # item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
    # item.setCheckState(Qt.CheckState.Unchecked)
    list_widget.addItem(item)

# -----------------------
# Signals
# -----------------------

def on_current_text_changed(text):
    print("currentTextChanged:", text)


def on_current_row_changed(row):
    print("currentRowChanged:", row)


def on_selection_changed():
    items = list_widget.selectedItems()
    print(
        "itemSelectionChanged:",
        [item.text() for item in items]
    )


# -----------------------
# Connections
# -----------------------

list_widget.currentTextChanged.connect(on_current_text_changed)
# list_widget.currentRowChanged.connect(on_current_row_changed)

# list_widget.itemSelectionChanged.connect(on_selection_changed)

window.resize(300, 250)
window.show()

app.exec()