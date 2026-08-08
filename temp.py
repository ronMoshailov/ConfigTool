from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QListWidget, QListWidgetItem, QWidget, QVBoxLayout

app = QApplication([])

window = QWidget()
layout = QVBoxLayout(window)

list_widget = QListWidget()
layout.addWidget(list_widget)

# -------------------------------------------------
# Mouse tracking
# נחוץ עבור itemEntered
# -------------------------------------------------

list_widget.setMouseTracking(True)


# -------------------------------------------------
# יצירת items
# -------------------------------------------------

for text in ["Apple", "Banana", "Banana", "Orange"]:
    item = QListWidgetItem(text)

    # אם רוצים לבדוק itemChanged באמצעות עריכה:
    item.setFlags(item.flags() | Qt.ItemFlag.ItemIsEditable)

    list_widget.addItem(item)


# =================================================
# Signals
# =================================================


# 1. currentItemChanged
# כאשר ה-current item משתנה
# מקבלים את ה-item החדש ואת ה-item הקודם

def on_current_item_changed(current, previous):
    print(
        "currentItemChanged:",
        "current =", current.text() if current else None,
        "previous =", previous.text() if previous else None
    )


list_widget.currentItemChanged.connect(on_current_item_changed)


# -------------------------------------------------
# 2. currentRowChanged
# כאשר ה-current row משתנה
# -------------------------------------------------

def on_current_row_changed(row):
    print("currentRowChanged:", row)


list_widget.currentRowChanged.connect(on_current_row_changed)


# -------------------------------------------------
# 3. currentTextChanged
# כאשר ה-current משתנה
# מקבלים את הטקסט של ה-current החדש
# -------------------------------------------------

def on_current_text_changed(text):
    print("currentTextChanged:", text)


list_widget.currentTextChanged.connect(on_current_text_changed)


# -------------------------------------------------
# 4. itemActivated
# הפעלה של item
# בדרך כלל Double-click או Enter
# -------------------------------------------------

def on_item_activated(item):
    print("itemActivated:", item.text())


list_widget.itemActivated.connect(on_item_activated)


# -------------------------------------------------
# 5. itemChanged
# הנתונים של item השתנו
# למשל עריכה של הטקסט
# -------------------------------------------------

def on_item_changed(item):
    print("itemChanged:", item.text())


list_widget.itemChanged.connect(on_item_changed)


# -------------------------------------------------
# 6. itemClicked
# המשתמש לחץ על item
# -------------------------------------------------

def on_item_clicked(item):
    print("itemClicked:", item.text())


list_widget.itemClicked.connect(on_item_clicked)


# -------------------------------------------------
# 7. itemDoubleClicked
# המשתמש עשה Double-click
# -------------------------------------------------

def on_item_double_clicked(item):
    print("itemDoubleClicked:", item.text())


list_widget.itemDoubleClicked.connect(on_item_double_clicked)


# -------------------------------------------------
# 8. itemEntered
# העכבר נכנס לאזור של item
# דורש setMouseTracking(True)
# -------------------------------------------------

def on_item_entered(item):
    print("itemEntered:", item.text())


list_widget.itemEntered.connect(on_item_entered)


# -------------------------------------------------
# 9. itemPressed
# המשתמש לחץ על העכבר
# מופעל בזמן ה-Press, לפני Release
# -------------------------------------------------

def on_item_pressed(item):
    print("itemPressed:", item.text())


list_widget.itemPressed.connect(on_item_pressed)


# -------------------------------------------------
# 10. itemSelectionChanged
# הבחירה השתנתה
# אין פרמטרים
# -------------------------------------------------

def on_item_selection_changed():
    items = list_widget.selectedItems()

    print(
        "itemSelectionChanged:",
        [item.text() for item in items]
    )


list_widget.itemSelectionChanged.connect(on_item_selection_changed)


# -------------------------------------------------

window.resize(400, 250)
window.show()

app.exec()

