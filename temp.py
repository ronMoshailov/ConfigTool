import sys

from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem

# ========== methods ========== #
def on_selection_changed():
    print("Selection changed")

    row = table.currentRow()
    column = table.currentColumn()

    print(f"Current cell: row={row}, column={column}")


# ========== app ========== #
app = QApplication(sys.argv)

window = QWidget()
window.resize(500, 300)
window.show()

layout = QVBoxLayout(window)

table = QTableWidget()
table.setRowCount(3)
table.setColumnCount(2)
table.setHorizontalHeaderLabels(["Name", "Age"])

table.setItem(0, 0, QTableWidgetItem("Ron"))
table.setItem(0, 1, QTableWidgetItem("30"))

table.setItem(1, 0, QTableWidgetItem("John"))
table.setItem(1, 1, QTableWidgetItem("25"))

table.setItem(2, 0, QTableWidgetItem("David"))
table.setItem(2, 1, QTableWidgetItem("40"))

layout.addWidget(table)


# ========== Signals ========== #
table.itemSelectionChanged.connect(on_selection_changed)
table.setAlternatingRowColors(True)  # allows every even row to be colored in different color

sys.exit(app.exec())

