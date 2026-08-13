import sys

from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem

# ========== methods ========== #
def on_cell_clicked(row, column):
    print(f"Clicked: row={row}, column={column}")


def on_cell_double_clicked(row, column):
    print(f"Double clicked: row={row}, column={column}")


def on_cell_changed(row, column):
    item = table.item(row, column)

    if item:
        print(f"Cell changed: row={row}, column={column}")
        print("New value:", item.text())


def on_item_clicked(item):
    print(f"Item clicked: {item.text()}")
    print(f"Row: {item.row()}")
    print(f"Column: {item.column()}")


def on_item_changed(item):
    print(f"Item changed: {item.text()}")
    print(f"Row: {item.row()}")
    print(f"Column: {item.column()}")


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
table.cellClicked.connect(on_cell_clicked)
table.cellDoubleClicked.connect(on_cell_double_clicked)

table.cellChanged.connect(on_cell_changed)

table.itemClicked.connect(on_item_clicked)
table.itemChanged.connect(on_item_changed)

table.itemSelectionChanged.connect(on_selection_changed)

sys.exit(app.exec())
