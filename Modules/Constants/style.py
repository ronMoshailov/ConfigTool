# Main Window
main_window_style = """
        QMainWindow {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #cce0ff, stop:1 #e6f2fe);
        }
        """
# Navigator View
navigator_panel_style = """
    /* ********************************* QWidget ********************************* */
    QWidget#btn_container {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #7ea1ff, stop:1 #b069f1);
        border-radius: 20px;
    }
    
    /* ********************************* QPushButton ********************************* */
    QPushButton[class="nav_button"]{
        background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #5dade2, stop:1 #2e86c1);
        color: white;
        border: 2px solid #2471a3;
        border-radius: 10px;
        padding: 0px;
        font-weight: bold;
        font-size: 18px;
        min-width: 150px;
        min-height: 36px;
    }
    
    QPushButton[button_type="init_button"] {
        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #5DE280, stop:1 #2EC15A);
        border: 2px solid #3BA324;
    }
    
    QPushButton[button_type="init_button"]:hover {
        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #46B363, stop:1 #1E7538);
        border: 2px solid #2A721B;
    }
    
    QPushButton[button_type="init_button"]:disabled {
        background-color: #d5d8dc;
        border: 2px solid #A7AFA6;
        color: #7f8c8d;
    }
    
    QPushButton[button_type="view_button"] {
        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #E2925D, stop:1 #C1692E);
        border: 2px solid #B55C2F;
    }
    
    QPushButton[button_type="view_button"]:hover {
        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #B3744B, stop:1 #82461E);
        border: 2px solid #7D3E1E;
    }
    
    QPushButton[button_type="view_button"]:disabled {
        background-color: #d5d8dc;
        border: 2px solid #a6acaf;
        color: #7f8c8d;
    }
    
    QPushButton[button_type="end_button"] {
        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #FF6B6B, stop:1 #C21717);
        border: 2px solid #D93D57;
    }
    
    QPushButton[button_type="end_button"]:hover {
        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #E65F5F, stop:1 #8C1111);
        border: 2px solid #8F2738;
    }
    
    QPushButton[button_type="end_button"]:disabled {
        background-color: #d5d8dc;
        border: 2px solid #a6acaf;
        color: #7f8c8d;
    }
    
    /* ********************************* COMBO ********************************* */
    QComboBox {
        background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #1a237e, stop:1 #4a148c);
        color: white;
        border: 2px solid #311b92;
        border-radius: 10px;
        padding: 4px 10px;
        font-weight: bold;
        font-size: 16px;
        min-width: 150px;
        min-height: 32px;
    }

    QComboBox:hover {
        background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #283593, stop:1 #6a1b9a);
        border: 2px solid #7c4dff;
    }

    QComboBox:focus {
        border: 2px solid #9575cd;
    }

    QComboBox:disabled {
        background-color: #d5d8dc;
        border: 2px solid #a6acaf;
        color: #7f8c8d;
    }

    QComboBox::drop-down {
        subcontrol-origin: padding;
        subcontrol-position: center right;
        width: 28px;
        border-left: 1px solid rgba(255, 255, 255, 80);
    }

    QComboBox::down-arrow {
        width: 0px;
        height: 0px;
        border-left: 6px solid transparent;
        border-right: 6px solid transparent;
        border-top: 7px solid white;
    }

    QComboBox::down-arrow:on {
        border-top: none;
        border-bottom: 7px solid white;
    }

    QComboBox::down-arrow:disabled {
        border-top-color: #7f8c8d;
    }

    /* הרשימה שנפתחת */
    QComboBox QAbstractItemView {
        background-color: #1c1b3a;
        color: white;
        border: 2px solid #4a148c;
        padding: 4px;
        outline: none;
        selection-background-color: #5e35b1;
        selection-color: white;
    }

    QComboBox QAbstractItemView::item {
        min-height: 28px;
        padding: 4px 8px;
    }

    QComboBox QAbstractItemView::item:hover {
        background-color: #3949ab;
    }
"""
# Settings View
settings_panel_style = """
/* ********************************* Root ********************************* */
QWidget#root_settings {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #e4d3fb, stop:1 #f5eeff);
}

/* ********************************* Cards (history side / settings side) ********************************* */
QWidget#settings_card {
    background: #fbf8ff;
    border: 1px solid #d6bff3;
    border-radius: 16px;
}

/* ********************************* Main Title ********************************* */
QLabel#Title {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #8e44ad, stop:1 #6c3483);
    color: #ffffff;
    border: none;
    border-radius: 16px;
    padding: 14px 30px;
    font-size: 28px;
    font-weight: bold;
    font-family: "Arial Black", sans-serif;
}

/* ********************************* Section Title ("היסטוריה") ********************************* */
QWidget#settings_card QLabel#section_title {
    background: transparent;
    color: #4a235a;
    border: none;
    border-bottom: 2px solid #c9a8ef;
    border-radius: 0;
    padding: 4px 8px 8px 8px;
    font-size: 24px;
}

/* ********************************* QLabel (field names) ********************************* */
QWidget#settings_card QLabel {
    background: #f1e6fd;
    color: #4a235a;
    border: 1px solid #d6bff3;
    border-radius: 10px;
    padding: 8px 12px;
    font-size: 20px;
    font-weight: bold;
    min-width: 220px;
}

/* ********************************* QLineEdit ********************************* */
QLineEdit {
    background-color: #ffffff;
    color: #2c1a3a;
    border: 1px solid #cbb2ee;
    border-radius: 10px;
    padding: 0 12px;
    min-height: 46px;
    font-size: 18px;
    font-weight: bold;
}

QLineEdit:hover {
    border: 1px solid #a76bd6;
}

QLineEdit:focus {
    border: 2px solid #8e44ad;
    background-color: #fdfaff;
}

/* ********************************* Buttons ********************************* */
QPushButton[class="settings_button"] {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #a569bd, stop:1 #7d3c98);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0 16px;
    font-weight: bold;
    font-size: 18px;
    min-width: 150px;
    min-height: 44px;
}

QPushButton[class="settings_button"]:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #9b59b6, stop:1 #6c3483);
}

QPushButton[class="settings_button"]:pressed {
    background: #5b2c6f;
}

/* ********************************* QListWidget (history) ********************************* */
QListWidget {
    background: #ffffff;
    border: 1px solid #d6bff3;
    border-radius: 12px;
    font-size: 18px;
    font-weight: bold;
    color: #4a235a;
    padding: 6px;
    outline: 0;
}

QListWidget::item {
    background: #f6effe;
    border: 1px solid #e3d2f8;
    border-radius: 8px;
    margin: 3px 2px;
    padding: 8px 12px;
}

QListWidget::item:hover {
    background: #ecdffc;
    border: 1px solid #c9a8ef;
}

QListWidget::item:selected {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #9b59b6, stop:1 #7d3c98);
    color: white;
    border: 1px solid #6c3483;
}

/* ********************************* QListWidget (comments - read only) ********************************* */
QListWidget#comments_list {
    background: #fffdf7;
    border: 1px solid #ead9b8;
    border-radius: 12px;
    padding: 6px;
    font-size: 15px;
    font-weight: normal;
    color: #3d2a4f;
    outline: 0;
}

QListWidget#comments_list::item {
    background: #fff6e5;
    border: 1px solid #f1e0bd;
    border-left: 4px solid #e0a43a;
    border-radius: 8px;
    margin: 4px 2px;
    padding: 8px 10px;
}

QListWidget#comments_list::item:hover {
    background: #ffefd1;
    border: 1px solid #e8cf9e;
    border-left: 4px solid #d68910;
}

/* no selection highlight - display only */
QListWidget#comments_list::item:selected {
    background: #fff6e5;
    color: #3d2a4f;
}

/* ********************************* QComboBox ********************************* */
QComboBox {
    background-color: #ffffff;
    color: #4a235a;
    border: 1px solid #cbb2ee;
    border-radius: 10px;
    padding: 4px 12px;
    font-size: 16px;
    font-weight: bold;
    min-width: 150px;
    min-height: 36px;
}

QComboBox:hover {
    border: 1px solid #a76bd6;
    background-color: #fbf8ff;
}

QComboBox:focus {
    border: 2px solid #8e44ad;
}

QComboBox::drop-down {
    border: none;
    width: 28px;
}

QComboBox QAbstractItemView {
    background-color: #ffffff;
    color: #4a235a;
    border: 1px solid #c9a8ef;
    selection-background-color: #8e44ad;
    selection-color: white;
    padding: 4px;
    outline: 0;
}

QComboBox QAbstractItemView::item {
    min-height: 30px;
    padding: 4px 8px;
}

/* ********************************* Scroll Bars ********************************* */
QScrollBar:vertical {
    width: 10px;
    background: transparent;
    margin: 6px 2px 6px 0;
}
QScrollBar::handle:vertical {
    background: #c9a8ef;
    border-radius: 5px;
    min-height: 40px;
}
QScrollBar::handle:vertical:hover { background: #a76bd6; }

QScrollBar::add-line, QScrollBar::sub-line { width: 0; height: 0; }
QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }

/* ********************************* Get Code Button (primary action) ********************************* */
QPushButton#get_code_button {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #8e44ad, stop:1 #5b2c6f);
    color: #ffffff;
    border: none;
    border-bottom: 4px solid #3e1a4d;
    border-radius: 14px;
    padding: 0 24px;
    min-height: 54px;
    font-size: 21px;
    font-weight: bold;
    font-family: "Consolas", "Arial", sans-serif;
}

QPushButton#get_code_button:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #9b59b6, stop:1 #6c3483);
}

QPushButton#get_code_button:pressed {
    background: #5b2c6f;
    border-bottom: 1px solid #3e1a4d;
    margin-top: 3px;
}

QPushButton#get_code_button:disabled {
    background: #d9c8ee;
    color: #ffffff;
    border-bottom: 4px solid #c3aee0;
}

/* ********************************* QMessageBox ********************************* */
QMessageBox {
    background: #fbf8ff;
}

QMessageBox QLabel {
    background: transparent;
    border: none;
    padding: 0;
    min-width: 0;
    color: #4a235a;
    font-size: 18px;
    font-weight: bold;
}

QMessageBox QLabel#qt_msgbox_label {
    min-width: 280px;
    padding: 6px 4px;
}

QMessageBox QPushButton {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #a569bd, stop:1 #7d3c98);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0 20px;
    font-size: 16px;
    font-weight: bold;
    min-width: 100px;
    min-height: 36px;
}

QMessageBox QPushButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #9b59b6, stop:1 #6c3483);
}

QMessageBox QPushButton:pressed {
    background: #5b2c6f;
}
"""
# Signal Group View
move_panel_style = """
/* ********************************* Global Style ********************************* */
QWidget {
    font-size: 22px;
}

/* ********************************* RootWidget ********************************* */
#RootWidget {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #d6e6f9, stop:1 #c3d8f2);
    border: 1px solid #8fb3e8;
    border-radius: 12px;
}

/* ********************************* QTableWidget ********************************* */
#RootTable {
    background-color: #f0f6fd;
    alternate-background-color: #e3edfa;
    border: 1px solid #a9c4e8;
    border-radius: 12px;
    gridline-color: #d3e1f3;
    selection-background-color: #cfe0f5;
    selection-color: #1f3a5f;
    outline: 0;
}

#RootTable::item {
    padding: 6px;
}

#RootTable::item:selected {
    background: #cfe0f5;
}

/* ********************************* QHeaderView ********************************* */
#RootTable QHeaderView::section {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #5b8def, stop:1 #4677d6);
    color: #ffffff;
    font-weight: bold;
    font-size: 18px;
    padding: 8px 6px;
    border: none;
    border-bottom: 2px solid #2f5fae;
    border-right: 1px solid #6f9cf0;
}

#RootTable QHeaderView::section:hover {
    background: #3d6fc4;
}

/* ********************************* QLineEdit ********************************* */
QLineEdit {
    border: 1px solid #a9c4e8;
    border-radius: 8px;
    padding: 4px 8px;
    margin: 6px;
    background-color: #ffffff;
    color: #1f3a5f;
}

QLineEdit:hover {
    border: 1px solid #5b8def;
}

QLineEdit:focus {
    border: 2px solid #3d6fc4;
    background-color: #f5f9fe;
}

/* ********************************* QComboBox ********************************* */
QComboBox {
    border: 1px solid #a9c4e8;
    border-radius: 8px;
    padding: 4px 8px;
    margin: 6px;
    background-color: #ffffff;
    color: #1f3a5f;
}

QComboBox:hover {
    border: 1px solid #5b8def;
}

QComboBox::drop-down {
    border: none;
    width: 24px;
}

QComboBox QAbstractItemView {
    background: #f5f9fe;
    border: 1px solid #8fb3e8;
    selection-background-color: #4677d6;
    selection-color: #ffffff;
    outline: 0;
}

/* ********************************* QCheckBox ********************************* */
QCheckBox::indicator {
    width: 30px;
    height: 30px;
    border-radius: 8px;
    border: 2px solid #8fb3e8;
    background-color: #ffffff;
}

QCheckBox::indicator:hover {
    border: 2px solid #4677d6;
}

/* checked = filled blue box with a white ring inside */
QCheckBox::indicator:checked {
    border: 2px solid #4677d6;
    background: qradialgradient(cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5,
                                stop:0 #4677d6, stop:0.6 #4677d6, stop:0.66 #ffffff, stop:1 #ffffff);
}

QCheckBox::indicator:checked:hover {
    border: 2px solid #2f5fae;
    background: qradialgradient(cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5,
                                stop:0 #2f5fae, stop:0.6 #2f5fae, stop:0.66 #ffffff, stop:1 #ffffff);
}

/* ********************************* Side Panel ********************************* */
QWidget#side_panel {
    background: #ffffff;
    border: 1px solid #d0d7de;
    border-radius: 12px;
    min-width: 150px;
}

QLabel#side_title {
    font-size: 18px;
    font-weight: bold;
    color: #1f3a5f;
    padding-bottom: 6px;
    border-bottom: 2px solid #e3e9f1;
}

/* ********************************* QPushButton -> side_button ********************************* */
QPushButton#side_button {
    background-color: #4677d6;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#side_button:hover   { background-color: #3762b5; }
QPushButton#side_button:pressed { background-color: #2a4e94; }

/* ********************************* QPushButton -> remove_button ********************************* */
QPushButton#remove_button {
    background-color: #e74c3c;
    color: white;
    border: none;
    border-radius: 10px;
    margin: 8px 14px;
    font-size: 18px;
    font-weight: bold;
}
QPushButton#remove_button:hover   { background-color: #c0392b; }
QPushButton#remove_button:pressed { background-color: #a93226; }

/* ********************************* QPushButton -> add_button ********************************* */
QPushButton#add_button {
    background-color: #4caf50;
    color: white;
    border: none;
    border-radius: 12px;
    padding: 8px 24px;
    font-size: 22px;
    font-weight: bold;
}
QPushButton#add_button:hover   { background-color: #43a047; }
QPushButton#add_button:pressed { background-color: #388e3c; }

QPushButton#code_button {
    background-color: #1f3a5f;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#code_button:hover   { background-color: #2b4c7a; }
QPushButton#code_button:pressed { background-color: #152a47; }

/* ********************************* Scroll Bars ********************************* */
QScrollBar:vertical {
    width: 10px;
    background: transparent;
    margin: 8px 2px 8px 0;
}
QScrollBar::handle:vertical {
    background: #8fb3e8;
    border-radius: 5px;
    min-height: 40px;
}
QScrollBar::handle:vertical:hover { background: #5b8def; }

QScrollBar:horizontal {
    height: 10px;
    background: transparent;
    margin: 0 8px 2px 8px;
}
QScrollBar::handle:horizontal {
    background: #8fb3e8;
    border-radius: 5px;
    min-width: 40px;
}
QScrollBar::handle:horizontal:hover { background: #5b8def; }

QScrollBar::add-line, QScrollBar::sub-line { width: 0; height: 0; }
QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }
"""
# Matrix View
matrix_panel_style = """
/* ********************************* RootWidget ********************************* */
#RootWidget {
    background: #eef3f9;
    border: 1px solid #c9d6e6;
    border-radius: 12px;
}

/* ********************************* Table ********************************* */
QTableWidget#matrix_table {
    background: #ffffff;
    alternate-background-color: #f4f7fb;   /* every second row */
    border: 1px solid #d0d7de;
    border-radius: 12px;
    gridline-color: #e3e9f1;
    color: #1f3a5f;
    selection-background-color: transparent;
    selection-color: #1f3a5f;
    outline: 0;
}

QTableWidget#matrix_table::item:hover {
    background: #e8f1fd;
}

/* edit box that opens when typing a value */
QTableWidget#matrix_table QLineEdit {
    background: #ffffff;
    border: 2px solid #5b8def;
    border-radius: 4px;
    color: #1f3a5f;
    selection-background-color: #5b8def;
}

/* ********************************* Headers ********************************* */
QTableWidget#matrix_table QHeaderView::section {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #5b8def, stop:1 #4677d6);
    color: #ffffff;
    font-weight: bold;
    font-size: 18px;
    padding: 6px 10px;
    border: none;
}

/* column headers (top) */
QTableWidget#matrix_table QHeaderView::section:horizontal {
    border-bottom: 2px solid #2f5fae;
    border-right: 1px solid #6f9cf0;
}

/* row headers (side) - gradient goes sideways */
QTableWidget#matrix_table QHeaderView::section:vertical {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #5b8def, stop:1 #4677d6);
    border-right: 2px solid #2f5fae;
    border-bottom: 1px solid #6f9cf0;
}

QTableWidget#matrix_table QHeaderView::section:hover {
    background: #3d6fc4;
}

/* top-left empty corner */
QTableWidget#matrix_table QTableCornerButton::section {
    background: #4677d6;
    border: none;
    border-right: 2px solid #2f5fae;
    border-bottom: 2px solid #2f5fae;
}

/* ********************************* Side Panel ********************************* */
QWidget#side_panel {
    background: #ffffff;
    border: 1px solid #d0d7de;
    border-radius: 12px;
    min-width: 150px;
}

QLabel#side_title {
    font-size: 18px;
    font-weight: bold;
    color: #1f3a5f;
    padding-bottom: 6px;
    border-bottom: 2px solid #e3e9f1;
}

/* ********************************* QPushButton -> Flip ********************************* */
QPushButton#flip_button {
    background-color: #4677d6;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#flip_button:hover   { background-color: #3762b5; }
QPushButton#flip_button:pressed { background-color: #2a4e94; }

/* ********************************* QPushButton -> Add +3 ********************************* */
QPushButton#add_three_button {
    background-color: #4caf50;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#add_three_button:hover   { background-color: #43a047; }
QPushButton#add_three_button:pressed { background-color: #388e3c; }

/* ********************************* QPushButton -> Add +3 ********************************* */
QPushButton#add_three_button {
    background-color: #4caf50;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 15px;
    font-weight: bold;
}
QPushButton#add_three_button:hover   { background-color: #43a047; }
QPushButton#add_three_button:pressed { background-color: #388e3c; }

/* ********************************* Scroll Bars ********************************* */
QScrollBar:vertical {
    width: 10px;
    background: transparent;
    margin: 8px 2px 8px 0;
}
QScrollBar::handle:vertical {
    background: #b8c6d8;
    border-radius: 5px;
    min-height: 40px;
}
QScrollBar::handle:vertical:hover { background: #8fa5c0; }

QScrollBar:horizontal {
    height: 10px;
    background: transparent;
    margin: 0 8px 2px 8px;
}
QScrollBar::handle:horizontal {
    background: #b8c6d8;
    border-radius: 5px;
    min-width: 40px;
}
QScrollBar::handle:horizontal:hover { background: #8fa5c0; }

/* hide the arrow buttons at the ends */
QScrollBar::add-line, QScrollBar::sub-line { width: 0; height: 0; }
QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }
"""
# SK View
sk_panel_style = """
/* ********************************* RootWidget ********************************* */
#RootWidget {
    background: #eef3f9;
    border: 1px solid #c9d6e6;
    border-radius: 12px;
}

/* ********************************* Scroll (cards row) ********************************* */
QScrollArea {
    background: transparent;
    border: 1px solid #d0d7de;
    border-radius: 12px;
}

QWidget#ScrollContent {
    background-color: #ffffff;
    border-radius: 12px;
}

QScrollBar:horizontal {
    height: 10px;
    background: transparent;
    margin: 0 8px 2px 8px;
}
QScrollBar::handle:horizontal {
    background: #b8c6d8;
    border-radius: 5px;
    min-width: 40px;
}
QScrollBar::handle:horizontal:hover { background: #8fa5c0; }

QScrollBar:vertical {
    width: 10px;
    background: transparent;
    margin: 8px 2px 8px 0;
}
QScrollBar::handle:vertical {
    background: #b8c6d8;
    border-radius: 5px;
    min-height: 40px;
}
QScrollBar::handle:vertical:hover { background: #8fa5c0; }

QScrollBar::add-line, QScrollBar::sub-line { width: 0; height: 0; }
QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }

/* ********************************* Card (wrap) ********************************* */
QWidget#wrap {
    background-color: #f5f9fe;
    border: 1px solid #d6e2f0;
    border-radius: 12px;
}

QWidget#wrap:hover {
    border: 1px solid #8fb3e8;
}

/* ********************************* Card Title ********************************* */
QLabel#title {
    font-size: 22px;
    font-weight: bold;
    color: #1f3a5f;
    background: #e3edfa;
    border: 1px solid #cddcf0;
    border-radius: 8px;
    padding: 6px 8px;
    min-height: 36px;
}

/* ********************************* Table ********************************* */
QTableWidget#sk_table {
    background: #ffffff;
    alternate-background-color: #f4f7fb;
    border: 1px solid #d6e2f0;
    border-radius: 8px;
    font-size: 13px;
    color: #2c3e50;
    selection-background-color: transparent;
    selection-color: #2c3e50;
    outline: 0;
}

QTableWidget#sk_table::item {
    border-bottom: 1px solid #edf1f6;
    padding: 0 4px;
}

QTableWidget#sk_table::item:hover {
    background: #e8f1fd;
}

QTableWidget#sk_table QHeaderView::section {
    background: #dbe6f4;
    color: #1f3a5f;
    font-weight: bold;
    font-size: 12px;
    padding: 6px 4px;
    border: none;
    border-bottom: 2px solid #9db8dc;
}

/* ********************************* Combo inside table ********************************* */
QComboBox#move_combo {
    background: transparent;
    border: 1px solid transparent;
    border-radius: 4px;
    padding: 1px 4px;
    color: #2c3e50;
}

QComboBox#move_combo:hover {
    background: #ffffff;
    border: 1px solid #8fb3e8;
}

QComboBox#move_combo QAbstractItemView {
    background: #ffffff;
    border: 1px solid #b8c6d8;
    selection-background-color: #5b8def;
    selection-color: #ffffff;
    outline: 0;
}

/* ********************************* Side Panel ********************************* */
QWidget#side_panel {
    background: #ffffff;
    border: 1px solid #d0d7de;
    border-radius: 12px;
    min-width: 150px;
}

QLabel#side_title {
    font-size: 18px;
    font-weight: bold;
    color: #1f3a5f;
    padding-bottom: 6px;
    border-bottom: 2px solid #e3e9f1;
}

/* ********************************* QCheckBox -> auto_checkbox ********************************* */
/* the whole row is a "card" that turns blue when checked */
QCheckBox#auto_checkbox {
    font-size: 16px;
    font-weight: bold;
    color: #1f3a5f;
    background-color: #f5f9fe;
    border: 1px solid #d0d7de;
    border-radius: 10px;
    padding: 8px 10px;
    spacing: 10px;              /* space between the box and the text */
}

QCheckBox#auto_checkbox:hover {
    border: 1px solid #4677d6;
    background-color: #eef4fd;
}

QCheckBox#auto_checkbox:checked {
    background-color: #e3edfa;
    border: 1px solid #4677d6;
    color: #2a4e94;
}

/* the small box */
QCheckBox#auto_checkbox::indicator {
    width: 18px;
    height: 18px;
    border: 2px solid #9db8dc;
    border-radius: 5px;
    background: #ffffff;
}

QCheckBox#auto_checkbox::indicator:hover {
    border: 2px solid #4677d6;
}

/* checked = filled blue box with a white ring inside */
QCheckBox#auto_checkbox::indicator:checked {
    border: 2px solid #4677d6;
    background: qradialgradient(cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5,
                                stop:0 #4677d6, stop:0.55 #4677d6, stop:0.62 #ffffff, stop:1 #ffffff);
}

QCheckBox#auto_checkbox::indicator:checked:hover {
    border: 2px solid #2a4e94;
    background: qradialgradient(cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5,
                                stop:0 #2a4e94, stop:0.55 #2a4e94, stop:0.62 #ffffff, stop:1 #ffffff);
}
/* ********************************* QPushButton -> Sort Button ********************************* */
QPushButton#sort_button {
    background-color: #4677d6;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#sort_button:hover   { background-color: #3762b5; }
QPushButton#sort_button:pressed { background-color: #2a4e94; }

/* ********************************* QPushButton -> Remove Button ********************************* */
QPushButton#remove_button {
    background-color: #e5533d;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 6px 14px;
    font-size: 14px;
    font-weight: bold;
}
QPushButton#remove_button:hover   { background-color: #cf3f2d; }
QPushButton#remove_button:pressed { background-color: #b73324; }

/* ********************************* QPushButton -> Add Button ********************************* */
QPushButton#add_button {
    background-color: #4caf50;
    color: white;
    border: none;
    border-radius: 12px;
    padding: 8px 24px;
    font-size: 20px;
    font-weight: bold;
}
QPushButton#add_button:hover   { background-color: #43a047; }
QPushButton#add_button:pressed { background-color: #388e3c; }

/* ********************************* QPushButton -> Update Button ********************************* */
QPushButton#update_button {
    background-color: #ae57cb;
    color: white;
    border: none;
    border-radius: 12px;
    padding: 8px 24px;
    font-size: 20px;
    font-weight: bold;
}
QPushButton#update_button:hover   { background-color: #86469b; }
QPushButton#update_button:pressed { background-color: #5e316d; }

/* ********************************* Comment checkbox (column 3, currently disabled) ********************************* */
QCheckBox#checkbox_comment {
    padding-left: 30px;   /* QSS has no margin:auto - this roughly centers it in a 90px column */
}
"""
# IO24 View
io24_panel_style = """
/* ********************************* RootWidget ********************************* */
#RootWidget {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #d6e6f9, stop:1 #c3d8f2);
    border: 1px solid #8fb3e8;
    border-radius: 12px;
}

/* ********************************* Scroll Content ********************************* */
QScrollArea {
    background: transparent;
    border: 1px solid #a9c4e8;
    border-radius: 12px;
}

#ScrollContent {
    background-color: #f0f6fd;
    border-radius: 12px;
}

/* ********************************* Column Wrap (IO card) ********************************* */
#column_wrap {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #ffffff, stop:1 #e9f1fb);
    border: 1px solid #a9c4e8;
    border-radius: 14px;
}

#column_wrap:hover {
    border: 2px solid #4677d6;
}

/* ********************************* Title ********************************* */
QLabel#title {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #5b8def, stop:1 #4677d6);
    color: #ffffff;
    font-size: 20px;
    font-weight: bold;
    padding: 8px 10px;
    border: none;
    border-radius: 10px;
}

/* ********************************* Table ********************************* */
QTableWidget#tbl {
    background-color: #f0f6fd;
    alternate-background-color: #e3edfa;
    border: 1px solid #a9c4e8;
    border-radius: 8px;
    gridline-color: #d3e1f3;
    color: #1f3a5f;
    selection-background-color: transparent;
    outline: 0;
}

QTableWidget#tbl QLabel {
    background: transparent;
    color: #1f3a5f;
}

QTableWidget#tbl QHeaderView::section {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #5b8def, stop:1 #4677d6);
    color: #ffffff;
    font-weight: bold;
    padding: 6px 4px;
    border: none;
    border-bottom: 2px solid #2f5fae;
    border-right: 1px solid #6f9cf0;
}

QTableWidget#tbl QHeaderView::section:hover {
    background: #3d6fc4;
}

/* ********************************* Table -> QComboBox ********************************* */
QTableWidget#tbl QComboBox {
    background: #ffffff;
    color: #1f3a5f;
    border: 1px solid #a9c4e8;
    border-radius: 6px;
    padding: 2px 6px;
    margin: 3px;
    font-size: 16px;
}

QTableWidget#tbl QComboBox:hover {
    border: 1px solid #5b8def;
    background: #f5f9fe;
}

QTableWidget#tbl QComboBox::drop-down {
    border: none;
    width: 18px;
}

QTableWidget#tbl QComboBox QAbstractItemView {
    background: #f5f9fe;
    color: #1f3a5f;
    border: 1px solid #8fb3e8;
    selection-background-color: #4677d6;
    selection-color: #ffffff;
    outline: 0;
}

/* scrollbar inside the combo popup (24 channels -> long list) */
QTableWidget#tbl QComboBox QScrollBar:vertical {
    border: none;
    background: transparent;
    width: 8px;
    margin: 2px 0;
}
QTableWidget#tbl QComboBox QScrollBar::handle:vertical {
    background: #8fb3e8;
    border-radius: 4px;
    min-height: 20px;
}
QTableWidget#tbl QComboBox QScrollBar::handle:vertical:hover { background: #5b8def; }

/* ********************************* Side Panel ********************************* */
QWidget#side_panel {
    background: #ffffff;
    border: 1px solid #d0d7de;
    border-radius: 12px;
    min-width: 150px;
}

QLabel#side_title {
    font-size: 18px;
    font-weight: bold;
    color: #1f3a5f;
    background: transparent;
    padding-bottom: 6px;
    border-bottom: 2px solid #e3e9f1;
}

QPushButton#side_button {
    background-color: #4677d6;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#side_button:hover   { background-color: #3762b5; }
QPushButton#side_button:pressed { background-color: #2a4e94; }

/* ********************************* Buttons -> Add Button ********************************* */
QPushButton#add_button {
    background-color: #4caf50;
    color: white;
    border: none;
    border-radius: 12px;
    padding: 8px 24px;
    font-size: 22px;
    font-weight: bold;
}
QPushButton#add_button:hover   { background-color: #43a047; }
QPushButton#add_button:pressed { background-color: #388e3c; }

/* ********************************* Buttons -> Remove Button ********************************* */
QPushButton#remove_button {
    background-color: #e74c3c;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 6px 8px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#remove_button:hover   { background-color: #c0392b; }
QPushButton#remove_button:pressed { background-color: #a93226; }

/* ********************************* Scroll Bars ********************************* */
QScrollBar:horizontal {
    height: 10px;
    background: transparent;
    margin: 0 8px 2px 8px;
}
QScrollBar::handle:horizontal {
    background: #8fb3e8;
    border-radius: 5px;
    min-width: 40px;
}
QScrollBar::handle:horizontal:hover { background: #5b8def; }

QScrollBar:vertical {
    width: 10px;
    background: transparent;
    margin: 8px 2px 8px 0;
}
QScrollBar::handle:vertical {
    background: #8fb3e8;
    border-radius: 5px;
    min-height: 40px;
}
QScrollBar::handle:vertical:hover { background: #5b8def; }

QScrollBar::add-line, QScrollBar::sub-line { width: 0; height: 0; }
QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }
"""
# IO64 View
io64_style = """
/* ********************************* Root ********************************* */
#RootWidget {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #d6e6f9, stop:1 #c3d8f2);
    border: 1px solid #8fb3e8;
    border-radius: 12px;
}

/* ********************************* Card (inputs / outputs) ********************************* */
QWidget#card {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #ffffff, stop:1 #e9f1fb);
    border: 1px solid #a9c4e8;
    border-radius: 14px;
}

/* ********************************* Titles ********************************* */
QLabel#table_title {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #5b8def, stop:1 #4677d6);
    color: #ffffff;
    font-size: 20px;
    font-weight: bold;
    padding: 8px;
    border: none;
    border-radius: 10px;
}

/* ********************************* Table ********************************* */
QTableWidget#tbl {
    background: #f0f6fd;
    alternate-background-color: #e3edfa;
    border: 1px solid #a9c4e8;
    border-radius: 8px;
    gridline-color: #d3e1f3;
    color: #1f3a5f;
    font-size: 14px;
    selection-background-color: transparent;
    outline: 0;
}

QTableWidget#tbl QLabel {
    background: transparent;
    color: #1f3a5f;
}

QTableWidget#tbl::item:hover {
    background: #d6e4f7;
}

/* Header */
QTableWidget#tbl QHeaderView::section {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #dbe6f4, stop:1 #c9daf0);
    color: #1f3a5f;
    font-weight: bold;
    padding: 6px 4px;
    border: none;
    border-bottom: 2px solid #8fb3e8;
    border-right: 1px solid #d3e1f3;
}

QTableWidget#tbl QHeaderView::section:hover {
    background: #b8cdea;
}

/* ********************************* Table -> QComboBox ********************************* */
QTableWidget#tbl QComboBox {
    background: #ffffff;
    color: #1f3a5f;
    border: 1px solid #a9c4e8;
    border-radius: 6px;
    padding: 2px 6px;
    margin: 3px;
    font-size: 15px;
}

QTableWidget#tbl QComboBox:hover {
    border: 1px solid #5b8def;
    background: #f5f9fe;
}

QTableWidget#tbl QComboBox::drop-down {
    border: none;
    width: 18px;
}

QTableWidget#tbl QComboBox QAbstractItemView {
    background: #f5f9fe;
    color: #1f3a5f;
    border: 1px solid #8fb3e8;
    selection-background-color: #4677d6;
    selection-color: #ffffff;
    outline: 0;
}

/* ********************************* Side Panel ********************************* */
QWidget#side_panel {
    background: #ffffff;
    border: 1px solid #d0d7de;
    border-radius: 12px;
    min-width: 150px;
}

QLabel#side_title {
    font-size: 18px;
    font-weight: bold;
    color: #1f3a5f;
    background: transparent;
    padding-bottom: 6px;
    border-bottom: 2px solid #e3e9f1;
}

QPushButton#side_button {
    background-color: #4677d6;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#side_button:hover   { background-color: #3762b5; }
QPushButton#side_button:pressed { background-color: #2a4e94; }

/* ********************************* Scroll Bars ********************************* */
QScrollBar:vertical {
    width: 10px;
    background: transparent;
    margin: 8px 2px 8px 0;
}
QScrollBar::handle:vertical {
    background: #8fb3e8;
    border-radius: 5px;
    min-height: 40px;
}
QScrollBar::handle:vertical:hover { background: #5b8def; }

QScrollBar:horizontal {
    height: 10px;
    background: transparent;
    margin: 0 8px 2px 8px;
}
QScrollBar::handle:horizontal {
    background: #8fb3e8;
    border-radius: 5px;
    min-width: 40px;
}
QScrollBar::handle:horizontal:hover { background: #5b8def; }

QScrollBar::add-line, QScrollBar::sub-line { width: 0; height: 0; }
QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }
"""
# Detector View
detector_panel_style = """
/* ********************************* Global Style ********************************* */
QWidget {
    font-size: 22px;
}

/* ********************************* RootWidget ********************************* */
#RootWidget {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #d6e6f9, stop:1 #c3d8f2);
    border: 1px solid #8fb3e8;
    border-radius: 12px;
}

/* ********************************* QTableWidget ********************************* */
#RootTable {
    background-color: #f0f6fd;
    alternate-background-color: #e3edfa;
    border: 1px solid #a9c4e8;
    border-radius: 12px;
    gridline-color: #d3e1f3;
    selection-background-color: #cfe0f5;
    selection-color: #1f3a5f;
    outline: 0;
}

#RootTable::item {
    padding: 6px;
}

#RootTable::item:selected {
    background: #cfe0f5;
}

/* ********************************* QHeaderView ********************************* */
#RootTable QHeaderView::section {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #5b8def, stop:1 #4677d6);
    color: #ffffff;
    font-weight: bold;
    font-size: 18px;
    padding: 8px 6px;
    border: none;
    border-bottom: 2px solid #2f5fae;
    border-right: 1px solid #6f9cf0;
}

#RootTable QHeaderView::section:hover {
    background: #3d6fc4;
}

/* ********************************* QLineEdit ********************************* */
QLineEdit {
    border: 1px solid #a9c4e8;
    border-radius: 8px;
    padding: 4px 8px;
    margin: 6px;
    background-color: #ffffff;
    color: #1f3a5f;
}

QLineEdit:hover {
    border: 1px solid #5b8def;
}

QLineEdit:focus {
    border: 2px solid #3d6fc4;
    background-color: #f5f9fe;
}

/* ********************************* QComboBox ********************************* */
QComboBox {
    border: 1px solid #a9c4e8;
    border-radius: 8px;
    padding: 4px 8px;
    margin: 6px;
    background-color: #ffffff;
    color: #1f3a5f;
}

QComboBox:hover {
    border: 1px solid #5b8def;
}

QComboBox::drop-down {
    border: none;
    width: 24px;
}

QComboBox QAbstractItemView {
    background: #f5f9fe;
    border: 1px solid #8fb3e8;
    selection-background-color: #4677d6;
    selection-color: #ffffff;
    outline: 0;
}

/* ********************************* QCheckBox ********************************* */
QCheckBox::indicator {
    width: 30px;
    height: 30px;
    border-radius: 8px;
    border: 2px solid #8fb3e8;
    background-color: #ffffff;
}

QCheckBox::indicator:hover {
    border: 2px solid #4677d6;
}

/* checked = filled blue box with a white ring inside */
QCheckBox::indicator:checked {
    border: 2px solid #4677d6;
    background: qradialgradient(cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5,
                                stop:0 #4677d6, stop:0.6 #4677d6, stop:0.66 #ffffff, stop:1 #ffffff);
}

QCheckBox::indicator:checked:hover {
    border: 2px solid #2f5fae;
    background: qradialgradient(cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5,
                                stop:0 #2f5fae, stop:0.6 #2f5fae, stop:0.66 #ffffff, stop:1 #ffffff);
}

/* ********************************* Side Panel ********************************* */
QWidget#side_panel {
    background: #ffffff;
    border: 1px solid #d0d7de;
    border-radius: 12px;
    min-width: 150px;
}

QLabel#side_title {
    font-size: 18px;
    font-weight: bold;
    color: #1f3a5f;
    background: transparent;
    padding-bottom: 6px;
    border-bottom: 2px solid #e3e9f1;
}

/* ********************************* QPushButton -> side_button ********************************* */
QPushButton#side_button {
    background-color: #4677d6;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#side_button:hover   { background-color: #3762b5; }
QPushButton#side_button:pressed { background-color: #2a4e94; }

/* ********************************* QPushButton -> remove_button ********************************* */
QPushButton#remove_button {
    background-color: #e74c3c;
    color: white;
    border: none;
    border-radius: 10px;
    margin: 8px 14px;
    font-size: 18px;
    font-weight: bold;
}
QPushButton#remove_button:hover   { background-color: #c0392b; }
QPushButton#remove_button:pressed { background-color: #a93226; }

/* ********************************* QPushButton -> add_button ********************************* */
QPushButton#add_button {
    background-color: #4caf50;
    color: white;
    border: none;
    border-radius: 12px;
    padding: 8px 24px;
    font-size: 22px;
    font-weight: bold;
}
QPushButton#add_button:hover   { background-color: #43a047; }
QPushButton#add_button:pressed { background-color: #388e3c; }

/* ********************************* Scroll Bars ********************************* */
QScrollBar:vertical {
    width: 10px;
    background: transparent;
    margin: 8px 2px 8px 0;
}
QScrollBar::handle:vertical {
    background: #8fb3e8;
    border-radius: 5px;
    min-height: 40px;
}
QScrollBar::handle:vertical:hover { background: #5b8def; }

QScrollBar:horizontal {
    height: 10px;
    background: transparent;
    margin: 0 8px 2px 8px;
}
QScrollBar::handle:horizontal {
    background: #8fb3e8;
    border-radius: 5px;
    min-width: 40px;
}
QScrollBar::handle:horizontal:hover { background: #5b8def; }

QScrollBar::add-line, QScrollBar::sub-line { width: 0; height: 0; }
QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }
"""
# Schedule View
schedule_panel_style = """
/* ********************************* RootWidget ********************************* */
#RootWidget {
    border-radius: 10px;
    border: 1px solid #0062b3;
    background: #94cfff;
}

/* ********************************* Column Wrap ********************************* */
#column_wrap {
    border-radius: 15px;
    border: 1px solid #0077d7;
    background: qlineargradient( x1:0, y1:0, x2:0, y2:1, stop:0 #cce7ff, stop:1 #ffffff );
    padding: 6px;
}

/* ********************************* Title ********************************* */
QLabel#title {
    font-size: 20px;
    font-weight: bold;
    color: #2c3e50;
    padding: 6px 10px;
    border-radius: 10px;
    background: qlineargradient( x1:0, y1:0, x2:0, y2:1, stop:0 #d2e1ff, stop:1 #f0f8ff );
    border: 1px solid #1a98ff;
}
QLabel#title:hover {
    background: qlineargradient( x1:0, y1:0, x2:0, y2:1, stop:0 #eaf2ff, stop:1 #ffffff );
    border: 1px solid #3498db;
}

/* ********************************* Table -> section ********************************* */
QHeaderView::section {
    background: #d6eaff;
    border: 1px solid #a6c8ff;
    padding: 4px;
    font-weight: bold;
    color: #2c3e50;
}
QHeaderView::section:hover {
    background: #ecf5ff;
}

/* ********************************* Buttons -> Remove Button ********************************* */
QPushButton#remove_button {
    background-color: #e74c3c;   /* אדום */
    color: white;
    border: none;
    border-radius: 14px;
    padding: 2px 6px;
    font-size: 22px;
}
QPushButton#remove_button:hover {
    background-color: #c0392b;
}

/* ********************************* Column Wrap ********************************* */
#bottom_widget {
    border-radius: 15px;
    border: 1px solid #0077d7;
    background: qlineargradient( x1:0, y1:0, x2:0, y2:1, stop:0 #cce7ff, stop:1 #ffffff );
    padding: 6px;
}


/* ********************************* Buttons -> Add Button ********************************* */
QPushButton#add_row_button {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #6ee96e, stop:1 #4caf50);
    color: white;
    border: none;
    border-radius: 15px;
    padding: 6px 6px;
    font-size: 18px;
    font-weight: bold;
}

QPushButton#add_row_button:hover {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #5fba63, stop:1 #338237);
}

#add_row_button:disabled {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #c03f45, stop:1 #942a25);
}

/* ********************************* Buttons -> Update Button ********************************* */
QPushButton#update_button {
    background-color: #4caf50;   
    color: white;
    border: none;
    border-radius: 12px;
    padding: 6px 14px;
    font-size: 22px;
    font-weight: bold;
}

QPushButton#update_button:hover {
    background-color: #43a047; 
}

QPushButton#update_button:pressed {
    background-color: #388e3c;
}

/* ********************************* QTimeEdit ********************************* */
QTimeEdit#edit_time {
    border: 1px solid #a6c8ff;
    border-radius: 6px;
    padding: 2px 4px;
    background: #f9fcff;
    selection-background-color: #1a98ff;
    font-size: 16px;
}

/* ********************************* QComboBox -> combo_num_prog ********************************* */
QComboBox#combo_num_prog {
    border: 1px solid #a6c8ff;
    border-radius: 6px;
    padding: 2px 6px;
    background: #ffffff;
    font-size: 16px;
}
QComboBox#combo_num_prog::drop-down {
    border-left: none;
}
QComboBox#combo_num_prog QScrollBar:vertical {
    border: none;
    background: transparent;
    width: 8px;
    margin: 2px 0;
}

QComboBox#combo_num_prog QScrollBar::handle:vertical {
    background: #a6c8ff;      /* הצבע של הידית */
    border-radius: 4px;
    min-height: 20px;
}

QComboBox#combo_num_prog QScrollBar::handle:vertical:hover {
    background: #7ea1ff;      /* צבע בהיר יותר במעבר */
}

QComboBox#combo_num_prog QScrollBar::add-line:vertical,
QComboBox#combo_num_prog QScrollBar::sub-line:vertical {
    height: 0px;  /* בלי חצים למעלה/למטה */
}

/* ********************************* QCheckBox ********************************* */
QCheckBox#check_box {
    border: 1px solid #034fe8;
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:0.5, x3:0, y3:1, stop:0 #b4ccfe, stop:1 #eff4ff, stop:2 #b4ccfe);
    border-radius: 15px;
    padding: 6px 12px;
    spacing: 8px;
    font-size: 18px;
    color: #2c3e50;
}

QCheckBox#check_box::indicator {
    width: 18px;
    height: 18px;
    border-radius: 4px;
    border: 2px solid #7ea1ff;     /* כחול תואם ל־UI שלך */
    background: #ffffff;
}

QCheckBox#check_box::indicator:hover {
    border: 2px solid #1a98ff;     /* כחול כהה יותר במעבר */
}

QCheckBox#check_box::indicator:checked {
    background-color: #0077d8;     /* כחול מלא */
    border: 2px solid #0077d8;
}
"""
# Schedule View
image_panel_style = """
/* ********************************* RootWidget ********************************* */
#RootWidget {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #ffd9dc, stop:1 #ffeef0);
    border: 1px solid #ff9aa2;
    border-radius: 12px;
}

/* ********************************* Scroll Content ********************************* */
QScrollArea {
    background: transparent;
    border: 1px solid #ffb3b9;
    border-radius: 12px;
}

#ScrollContent {
    background-color: #fff6f7;
    border-radius: 12px;
}

/* ********************************* Column Wrap (image card) ********************************* */
#column_wrap {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #ffffff, stop:1 #fff0f2);
    border: 1px solid #ffb3b9;
    border-radius: 14px;
}

#column_wrap:hover {
    border: 2px solid #ff4d5e;
}

/* ********************************* Title ********************************* */
QLabel#title {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #ff6b7a, stop:1 #f03a4f);
    color: #ffffff;
    font-size: 18px;
    font-weight: bold;
    padding: 8px 10px;
    border: none;
    border-radius: 10px;
}

/* ********************************* Field Labels (SP / skeleton / image number) ********************************* */
QLabel#field_label {
    color: #c81d34;
    font-size: 14px;
    font-weight: bold;
    background: transparent;
    padding: 0 2px;
}

/* ********************************* Table ********************************* */
QTableWidget#tbl {
    background-color: #ffffff;
    alternate-background-color: #fff1f3;
    border: 1px solid #ffc2c8;
    border-radius: 8px;
    gridline-color: #ffe0e4;
    selection-background-color: transparent;
    outline: 0;
}

QTableWidget#tbl QHeaderView::section {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #ffe1e5, stop:1 #ffcdd3);
    color: #c81d34;
    font-weight: bold;
    padding: 5px 4px;
    border: none;
    border-bottom: 2px solid #ff8a96;
    border-right: 1px solid #ffe0e4;
}

QTableWidget#tbl QHeaderView::section:hover {
    background: #ffbcc4;
}

QLabel#move_name {
    color: #5c1a24;
    background: transparent;
}

/* ********************************* QCheckBox ********************************* */
QCheckBox#checkbox_comment::indicator {
    width: 20px;
    height: 20px;
    border-radius: 5px;
    border: 2px solid #ff9aa2;
    background: #ffffff;
}

QCheckBox#checkbox_comment::indicator:hover {
    border: 2px solid #ff4d5e;
}

/* checked = filled red box with a white ring inside */
QCheckBox#checkbox_comment::indicator:checked {
    border: 2px solid #ff4d5e;
    background: qradialgradient(cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5,
                                stop:0 #ff4d5e, stop:0.55 #ff4d5e, stop:0.62 #ffffff, stop:1 #ffffff);
}

/* ********************************* QLineEdit ********************************* */
QLineEdit {
    background: #ffffff;
    color: #5c1a24;
    border: 1px solid #ffc2c8;
    border-radius: 8px;
    padding: 4px 8px;
    font-size: 16px;
}

QLineEdit:hover {
    border: 1px solid #ff8a96;
}

QLineEdit:focus {
    border: 2px solid #ff4d5e;
    background: #fffafb;
}

/* ********************************* Side Panel ********************************* */
QWidget#side_panel {
    background: #ffffff;
    border: 1px solid #ffb3b9;
    border-radius: 12px;
    min-width: 150px;
    max-width: 170px;
}

QLabel#side_title {
    font-size: 18px;
    font-weight: bold;
    color: #c81d34;
    background: transparent;
    padding-bottom: 6px;
    border-bottom: 2px solid #ffe0e4;
}

QPushButton#side_button {
    background-color: #f03a4f;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#side_button:hover   { background-color: #d42a3e; }
QPushButton#side_button:pressed { background-color: #b8233a; }

/* ********************************* QPushButton -> add_button ********************************* */
QPushButton#add_button {
    background-color: #4caf50;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#add_button:hover   { background-color: #43a047; }
QPushButton#add_button:pressed { background-color: #388e3c; }

/* ********************************* buttons -> Remove Button ********************************* */
/* outlined, so it does not blend with the red theme - fills on hover */
QPushButton#remove_button {
    background-color: #ffffff;
    color: #f03a4f;
    border: 2px solid #f03a4f;
    border-radius: 10px;
    padding: 5px 8px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#remove_button:hover   { background-color: #f03a4f; color: white; }
QPushButton#remove_button:pressed { background-color: #d42a3e; border-color: #d42a3e; color: white; }

/* ********************************* buttons -> Update Button ********************************* */
QPushButton#update_button {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #ff7b88, stop:1 #f03a4f);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 6px 12px;
    font-size: 18px;
    font-weight: bold;
}
QPushButton#update_button:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #ff6170, stop:1 #d42a3e);
}

/* ********************************* Scroll Bars ********************************* */
QScrollBar:horizontal {
    height: 10px;
    background: transparent;
    margin: 0 8px 2px 8px;
}
QScrollBar::handle:horizontal {
    background: #ffaab3;
    border-radius: 5px;
    min-width: 40px;
}
QScrollBar::handle:horizontal:hover { background: #ff4d5e; }

QScrollBar:vertical {
    width: 10px;
    background: transparent;
    margin: 8px 2px 8px 0;
}
QScrollBar::handle:vertical {
    background: #ffaab3;
    border-radius: 5px;
    min-height: 40px;
}
QScrollBar::handle:vertical:hover { background: #ff4d5e; }

QScrollBar::add-line, QScrollBar::sub-line { width: 0; height: 0; }
QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }
"""
# Phue View
inter_stage_panel_style = """
/* ********************************* RootWidget ********************************* */
QWidget#root {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #c9f5ee, stop:1 #e8fbf8);
    border: 1px solid #5fd4c4;
    border-radius: 16px;
}

/* ********************************* Toolbar Cards (add / filter) ********************************* */
QWidget#top_card {
    background: #ffffff;
    border: 1px solid #9ee5da;
    border-radius: 14px;
}

QLabel#card_title {
    color: #0f766e;
    font-size: 15px;
    font-weight: bold;
    background: transparent;
    padding-bottom: 4px;
    border-bottom: 2px solid #ccf3ec;
}

QLabel#field_label {
    color: #115e59;
    font-size: 13px;
    font-weight: bold;
    background: transparent;
}

QWidget#top_card QComboBox {
    min-width: 120px;
}

/* ********************************* Scroll Area ********************************* */
QScrollArea {
    background: transparent;
    border: 1px solid #9ee5da;
    border-radius: 12px;
}

#ScrollContent {
    background-color: #f4fdfb;
    border-radius: 12px;
}

/* ********************************* Phue Card (Wrap) ********************************* */
QWidget#Wrap {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #ffffff, stop:1 #ecfbf8);
    border: 1px solid #9ee5da;
    border-radius: 14px;
}

QWidget#Wrap:hover {
    border: 2px solid #14b8a6;
}

/* ********************************* Title ********************************* */
QLabel#title {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #2dd4bf, stop:1 #0d9488);
    color: #ffffff;
    font-size: 22px;
    font-weight: bold;
    padding: 8px 12px;
    border: none;
    border-radius: 10px;
}

/* ********************************* Table ********************************* */
QTableWidget#phue_table {
    background: #ffffff;
    alternate-background-color: #f0fdfa;
    border: 1px solid #b5ebe2;
    border-radius: 8px;
    gridline-color: #def7f2;
    font-size: 14px;
    selection-background-color: transparent;
    outline: 0;
}

QTableWidget#phue_table QHeaderView::section {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #d5f7f1, stop:1 #bff0e7);
    color: #0f766e;
    font-weight: bold;
    padding: 6px;
    border: none;
    border-bottom: 2px solid #5fd4c4;
    border-right: 1px solid #def7f2;
}

QTableWidget#phue_table QHeaderView::section:hover {
    background: #aaeade;
}

/* buttons inside the table: color (🔴/🟢) and remove (✕) */
QPushButton#cell_button {
    background: transparent;
    border: none;
    border-radius: 6px;
    font-size: 16px;
}
QPushButton#cell_button:hover   { background: #ccf3ec; }
QPushButton#cell_button:pressed { background: #9ee5da; }

QPushButton#cell_remove_button {
    background: transparent;
    color: #ef4444;
    border: none;
    border-radius: 6px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#cell_remove_button:hover   { background: #ef4444; color: white; }
QPushButton#cell_remove_button:pressed { background: #dc2626; color: white; }

/* ********************************* QPushButton ********************************* */
QPushButton#add_inter_stage_button,
QPushButton#add_action_button,
QPushButton#remove_button,
QPushButton#update_button {
    color: white;
    font-weight: bold;
    border-radius: 10px;
    padding: 6px 16px;
    font-size: 15px;
    border: none;
    min-height: 34px;
}

/* Add Inter Stage Button */
QPushButton#add_inter_stage_button {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #2dd4bf, stop:1 #0d9488);
}
QPushButton#add_inter_stage_button:hover   { background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #14b8a6, stop:1 #0f766e); }
QPushButton#add_inter_stage_button:pressed { background: #115e59; }

/* Add Action Button */
QPushButton#add_action_button {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #34d399, stop:1 #10b981);
}
QPushButton#add_action_button:hover   { background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #10b981, stop:1 #059669); }
QPushButton#add_action_button:pressed { background: #047857; }

/* Remove Button */
QPushButton#remove_button {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #f87171, stop:1 #ef4444);
}
QPushButton#remove_button:hover   { background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #ef4444, stop:1 #dc2626); }
QPushButton#remove_button:pressed { background: #b91c1c; }

/* Update Button */
QPushButton#update_button {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #2dd4bf, stop:1 #0d9488);
}
QPushButton#update_button:hover { background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #14b8a6, stop:1 #0f766e); }

/* Flow Chart Button (outlined) */
QPushButton#flow_button {
    background: #ffffff;
    color: #0f766e;
    border: 2px solid #14b8a6;
    border-radius: 10px;
    padding: 8px 18px;
    font-size: 15px;
    font-weight: bold;
}
QPushButton#flow_button:hover   { background: #14b8a6; color: white; }
QPushButton#flow_button:pressed { background: #0f766e; border-color: #0f766e; color: white; }

/* ********************************* QComboBox ********************************* */
QComboBox {
    background-color: #ffffff;
    color: #134e4a;
    border: 1px solid #9ee5da;
    border-radius: 8px;
    padding: 4px 8px;
    font-size: 14px;
}
QComboBox:hover {
    border: 1px solid #14b8a6;
}
QComboBox::drop-down {
    border: none;
    width: 22px;
}
QComboBox QAbstractItemView {
    background-color: #ffffff;
    color: #134e4a;
    border: 1px solid #5fd4c4;
    selection-background-color: #14b8a6;
    selection-color: #ffffff;
    outline: 0;
}

/* ********************************* QLineEdit ********************************* */
QLineEdit {
    background: #ffffff;
    color: #134e4a;
    border: 1px solid #9ee5da;
    border-radius: 8px;
    padding: 4px 8px;
    font-size: 14px;
}
QLineEdit:hover {
    border: 1px solid #5fd4c4;
}
QLineEdit:focus {
    border: 2px solid #14b8a6;
    background: #f7fefd;
}

/* ********************************* QCheckBox ********************************* */
QCheckBox {
    spacing: 6px;
    font-size: 14px;
    color: #134e4a;
}
QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border-radius: 5px;
    border: 2px solid #5fd4c4;
    background: #ffffff;
}
QCheckBox::indicator:hover {
    border: 2px solid #14b8a6;
}
QCheckBox::indicator:checked {
    border: 2px solid #14b8a6;
    background: qradialgradient(cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5,
                                stop:0 #14b8a6, stop:0.55 #14b8a6, stop:0.62 #ffffff, stop:1 #ffffff);
}

/* ********************************* Scroll Bars ********************************* */
QScrollBar:horizontal {
    height: 10px;
    background: transparent;
    margin: 0 8px 2px 8px;
}
QScrollBar::handle:horizontal {
    background: #9ee5da;
    border-radius: 5px;
    min-width: 40px;
}
QScrollBar::handle:horizontal:hover { background: #14b8a6; }

QScrollBar:vertical {
    width: 10px;
    background: transparent;
    margin: 8px 2px 8px 0;
}
QScrollBar::handle:vertical {
    background: #9ee5da;
    border-radius: 5px;
    min-height: 40px;
}
QScrollBar::handle:vertical:hover { background: #14b8a6; }

QScrollBar::add-line, QScrollBar::sub-line { width: 0; height: 0; }
QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }
"""
# NTA Parameters View
parameters_jerusalem_style = """
/* ********************************* Global Style ********************************* */
QWidget {
    background-color: #f5f7fa;
    font-size: 18px;
}

/* ********************************* RootWidget ********************************* */
#RootWidget {
    border-radius: 10px;
    border: 1px solid #0062b3;
    background: #94cfff;
}

/* ********************************* QTableWidget ********************************* */
QTableWidget#tbl {
    background: #ffffff;
    border: 1px solid #e5e7eb;
    border-radius: 10px;
    gridline-color: #9aa5b1;
    padding: 6px;
}

/* ********************************* QHeaderView ********************************* */
QHeaderView::section {
    background: #3498db;
    color: white;
    font-weight: bold;
    font-size: 18px;
    padding: 6px 8px;
    border: 1px solid #e5e7eb;
}

QHeaderView::section:hover {
    background: #2563eb;
}

/* ********************************* Label cells ********************************* */
QLabel#number_cell {
    color: #2c3e50;
    padding: 2px 4px;
}

QLabel#name_cell {
    color: #1f2d3d;
    font-weight: bold;
    padding: 2px 6px;
}

/* editable name cell - looks like a label until you click it */
QTableWidget#tbl QLineEdit#name_cell {
    border: none;
    border-radius: 0px;
    padding: 2px 6px;
    color: #1f2d3d;
    font-weight: bold;
}


/* ********************************* QLineEdit (values) ********************************* */
QTableWidget#tbl QLineEdit#value_cell {
    border: none;
    border-radius: 0px;
    padding: 2px 4px;
    color: #1f2d3d;
}

/* ********************************* Row Groups ********************************* */
/* general = DesignVer ... Struct */
QLabel[row_group="general"], QTableWidget#tbl QLineEdit[row_group="general"] {
    background-color: #DCE3F5;
}

/* gt_min = GT_Min_X_Duration */
QLabel[row_group="gt_min"], QTableWidget#tbl QLineEdit[row_group="gt_min"] {
    background-color: #E3F0DA;
}

/* gt_max = GT_Max_X_Duration */
QLabel[row_group="gt_max"], QTableWidget#tbl QLineEdit[row_group="gt_max"] {
    background-color: #C6E0B4;
}

/* detector = Ex_1, Dm_1, Ped_c ... */
QLabel[row_group="detector"], QTableWidget#tbl QLineEdit[row_group="detector"] {
    background-color: #FBE0D3;
}

/* focus must come after the groups so it wins */
QTableWidget#tbl QLineEdit#name_cell:hover {
    border: 1px solid #b5d3f0;
}

QTableWidget#tbl QLineEdit#name_cell:focus,
QTableWidget#tbl QLineEdit#value_cell:focus {
    border: 1px solid #3498db;
    background-color: #f0f8ff;
}

/* ********************************* Side Panel ********************************* */
QWidget#side_panel {
    background: #ffffff;
    border: 1px solid #d0d7de;
    border-radius: 12px;
    min-width: 150px;
    max-width: 150px;
}

QLabel#side_title {
    background: transparent;
    font-size: 18px;
    font-weight: bold;
    color: #1f3a5f;
    padding-bottom: 6px;
    border-bottom: 2px solid #e3e9f1;
}

/* small section header ("תוכנית" / "פרמטר") - centered caption */
QLabel#side_section {
    background: transparent;
    font-size: 14px;
    font-weight: bold;
    color: #5d6d7e;
    padding: 0 2px 2px 2px;
}

/* thin line between the sections */
QWidget#side_separator {
    background: #e3e9f1;
}

/* plan number + parameter name - same height as the buttons */
QSpinBox#plan_number,
QLineEdit#param_name_input,
QComboBox#side_combo {
    background-color: #f5f9fe;
    color: #1f3a5f;
    border: 1px solid #d0d7de;
    border-radius: 10px;
    padding: 0 8px;
    min-height: 34px;
    font-size: 16px;
    font-weight: bold;
}

/* the text box inside the spin box - without this it gets the gray global background */
QSpinBox#plan_number QLineEdit {
    background: transparent;
    border: none;
}

QSpinBox#plan_number:hover,
QLineEdit#param_name_input:hover,
QComboBox#side_combo:hover {
    border: 1px solid #8fb3e8;
    background-color: #ffffff;
}

QSpinBox#plan_number:focus,
QLineEdit#param_name_input:focus,
QComboBox#side_combo:focus {
    border: 2px solid #4677d6;
    background-color: #ffffff;
}

/* combos in the side panel (stage / parameter type) */
QComboBox#side_combo::drop-down {
    border: none;
    width: 22px;
}

QComboBox#side_combo QAbstractItemView {
    background: #ffffff;
    color: #1f3a5f;
    border: 1px solid #8fb3e8;
    selection-background-color: #4677d6;
    selection-color: #ffffff;
    outline: 0;
}

/* the text inside the centered combo - without this it gets the gray global background */
QComboBox#side_combo QLineEdit {
    background: transparent;
    border: none;
    font-size: 16px;
    font-weight: bold;
    color: #1f3a5f;
}

/* ********************************* QPushButton -> add_button (side panel) ********************************* */
QPushButton#add_button {
    background-color: #4caf50;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0 8px;
    min-height: 36px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#add_button:hover   { background-color: #43a047; }
QPushButton#add_button:pressed { background-color: #388e3c; }   

/* ********************************* QPushButton -> remove_button (✕ in the table) ********************************* */
QPushButton#remove_button {
    background-color: #e74c3c;
    color: white;
    border: none;
    border-radius: 8px;
    margin: 4px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#remove_button:hover   { background-color: #c0392b; }
QPushButton#remove_button:pressed { background-color: #a93226; }

/* ********************************* QPushButton -> move_button (▲ / ▼ in the table) ********************************* */
QPushButton#move_button {
    background-color: #eaf3fc;
    color: #2a80c8;
    border: 1px solid #b5d3f0;
    border-radius: 8px;
    margin: 4px 2px;
    font-size: 14px;
    font-weight: bold;
}
QPushButton#move_button:hover   { background-color: #3498db; color: white; border-color: #3498db; }
QPushButton#move_button:pressed { background-color: #2563eb; color: white; border-color: #2563eb; }

/* first row ▲ / last row ▼ - can not move */
QPushButton#move_button:disabled {
    background-color: #f5f7fa;
    color: #c8d3de;
    border: 1px solid #e5e7eb;
}

/* ********************************* QLineEdit -> comment_cell (comment at the end of the row) ********************************* */
QTableWidget#tbl QLineEdit#comment_cell {
    background-color: #ffffff;
    color: #1f2d3d;
    border: 1px solid #dde3ea;
    border-radius: 6px;
    margin: 3px 4px;
    padding: 0 6px;
    font-size: 15px;
}

QTableWidget#tbl QLineEdit#comment_cell:hover {
    border: 1px solid #b5d3f0;
}

QTableWidget#tbl QLineEdit#comment_cell:focus {
    border: 1px solid #3498db;
    background-color: #f0f8ff;
}

/* ********************************* QScrollBar ********************************* */
QScrollBar:vertical {
    width: 10px;
    margin: 4px 4px 4px 2px;
    background: transparent;
}
QScrollBar::handle:vertical {
    background: qlineargradient(x1:0,y1:0,x2:0,y2:1,
                                stop:0 #5dade2, stop:1 #2e86c1);
    border: 1px solid #2471a3;
    border-radius: 5px;
    min-height: 24px;
}
QScrollBar::handle:vertical:hover {
    background: qlineargradient(x1:0,y1:0,x2:0,y2:1,
                                stop:0 #5499c7, stop:1 #21618c);
}

QScrollBar:horizontal {
    height: 10px;
    margin: 2px 4px 4px 4px;
    background: transparent;
}
QScrollBar::handle:horizontal {
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
                                stop:0 #5dade2, stop:1 #2e86c1);
    border: 1px solid #2471a3;
    border-radius: 5px;
    min-width: 24px;
}
QScrollBar::handle:horizontal:hover {
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 #5499c7, stop:1 #21618c);
}

/* remove the scrollbar buttons */
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0;
}
"""
# Jerusalem Parameters View
nta_parameters_panel_style = """
/* ********************************* Global Style ********************************* */
QWidget {
    font-size: 20px;
}

/* ********************************* RootWidget ********************************* */
#RootWidget {
    background: #eef3f9;
    border: 1px solid #c9d6e6;
    border-radius: 12px;
}

/* ********************************* QTableWidget ********************************* */
QTableWidget#tbl {
    background: #ffffff;
    border: 1px solid #d0d7de;
    border-radius: 12px;
    gridline-color: #e3e9f1;
}

/* ********************************* QHeaderView ********************************* */
QTableWidget#tbl QHeaderView::section {
    background: #dbe6f4;
    color: #1f3a5f;
    font-weight: bold;
    font-size: 18px;
    padding: 6px 10px;
    border: none;
    border-bottom: 2px solid #9db8dc;
    border-right: 1px solid #e3e9f1;
}

QTableWidget#tbl QHeaderView::section:hover {
    background: #c9daf0;
}

QTableWidget#tbl QTableCornerButton::section {
    background: #dbe6f4;
    border: none;
    border-bottom: 2px solid #9db8dc;
}

/* ********************************* Parameter Name (column 0) ********************************* */
QLabel#param_name {
    color: #2c3e50;
    font-weight: bold;
    padding: 4px 6px;
    border: 1px solid #d0d7de;
}

/* ********************************* QLineEdit (values) ********************************* */
QTableWidget#tbl QLineEdit {
    border: 1px solid #d0d7de;
    border-radius: 6px;
    padding: 4px 6px;
    background-color: #ffffff;
}

/* ********************************* QComboBox -> row_combo (end of every row) ********************************* */
QComboBox#row_combo {
    border: 1px solid #d0d7de;
    border-radius: 6px;
    padding: 2px 6px;
    background-color: #ffffff;
}

QComboBox#row_combo::drop-down {
    border-left: 1px solid #d0d7de;
    width: 16px;
}

QComboBox#row_combo QAbstractItemView {
    background: #ffffff;
    border: 1px solid #b8c6d8;
    selection-background-color: #5b8def;
    selection-color: #ffffff;
    outline: 0;
}

/* ********************************* Row Groups ********************************* */
/* group 0 = rows 1-3, group 1 = rows 4-7, then every 3 rows -> next group (in rotation) */

/* light blue */
QLabel#param_name[group="0"], QTableWidget#tbl QLineEdit[group="0"], QComboBox#row_combo[group="0"] {
    background-color: #DCEBFA;
}

/* light orange */
QLabel#param_name[group="1"], QTableWidget#tbl QLineEdit[group="1"], QComboBox#row_combo[group="1"] {
    background-color: #FBE3D3;
}

/* light green */
QLabel#param_name[group="2"], QTableWidget#tbl QLineEdit[group="2"], QComboBox#row_combo[group="2"] {
    background-color: #DFF2DC;
}

/* light purple */
QLabel#param_name[group="3"], QTableWidget#tbl QLineEdit[group="3"], QComboBox#row_combo[group="3"] {
    background-color: #EDE1F5;
}

/* light yellow */
QLabel#param_name[group="4"], QTableWidget#tbl QLineEdit[group="4"], QComboBox#row_combo[group="4"] {
    background-color: #FFF4C9;
}

/* focus / hover must come after the groups so they win */
QTableWidget#tbl QLineEdit:focus {
    border: 1px solid #3498db;
    background-color: #f0f8ff;
}

QComboBox#row_combo:hover {
    border: 1px solid #3498db;
}

/* ********************************* Side Panel ********************************* */
QWidget#side_panel {
    background: #ffffff;
    border: 1px solid #d0d7de;
    border-radius: 12px;
    min-width: 170px;
}

QLabel#side_title {
    font-size: 18px;
    font-weight: bold;
    color: #1f3a5f;
    padding-bottom: 6px;
    border-bottom: 1px solid #e3e9f1;
}

QLabel#side_section {
    font-size: 14px;
    font-weight: bold;
    color: #6b7c93;
}

QWidget#side_separator {
    background: #e3e9f1;
}

/* add buttons + plan number inside the side panel - smaller than the bottom-bar version */
QWidget#side_panel QPushButton#add_button {
    font-size: 15px;
    padding: 8px 14px;
}

QWidget#side_panel QSpinBox#plan_number {
    font-size: 16px;
    font-weight: bold;
    color: #1f3a5f;
    background-color: #f5f9fe;
    border-radius: 8px;
    min-width: 0;
}

/* ********************************* QCheckBox -> empty_checkbox (zeros row) ********************************* */
/* the whole row is a "card" that turns blue when checked */
QCheckBox#empty_checkbox {
    font-size: 15px;
    font-weight: bold;
    color: #1f3a5f;
    background-color: #f5f9fe;
    border: 1px solid #d0d7de;
    border-radius: 10px;
    padding: 8px 10px;
    spacing: 10px;              /* space between the box and the text */
}

QCheckBox#empty_checkbox:hover {
    border: 1px solid #5b8def;
}

QCheckBox#empty_checkbox:checked {
    background-color: #e3edfa;
    border: 1px solid #5b8def;
}

/* the small box */
QCheckBox#empty_checkbox::indicator {
    width: 16px;
    height: 16px;
    border: 2px solid #9db8dc;
    border-radius: 5px;
    background: #ffffff;
}

QCheckBox#empty_checkbox::indicator:hover {
    border: 2px solid #5b8def;
}

/* checked = filled blue box with a white ring inside */
QCheckBox#empty_checkbox::indicator:checked {
    border: 2px solid #5b8def;
    background: qradialgradient(cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5,
                                stop:0 #5b8def, stop:0.55 #5b8def, stop:0.6 #ffffff, stop:1 #ffffff);
}

/* ********************************* QPushButton -> side_button ********************************* */
QPushButton#side_button {
    background-color: #5b8def;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 15px;
    font-weight: bold;
}
QPushButton#side_button:hover   { background-color: #4677d6; }
QPushButton#side_button:pressed { background-color: #3762b5; }

/* ********************************* QSpinBox -> plan_number ********************************* */
QSpinBox#plan_number {
    border: 1px solid #d0d7de;
    border-radius: 6px;
    padding: 4px 6px;
    background-color: #ffffff;
    min-width: 90px;
}

QSpinBox#plan_number:focus {
    border: 1px solid #3498db;
}

/* ********************************* QPushButton -> add_button ********************************* */
QPushButton#add_button {
    background-color: #27ae60;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 6px 14px;
    font-size: 22px;
    font-weight: bold;
}
QPushButton#add_button:hover   { background-color: #1e8449; }
QPushButton#add_button:pressed { background-color: #196f3d; }

/* ********************************* QPushButton -> remove_button ********************************* */
QPushButton#remove_button {
    background-color: #e74c3c;
    color: white;
    border: none;
    border-radius: 8px;
    margin: 4px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#remove_button:hover   { background-color: #c0392b; }
QPushButton#remove_button:pressed { background-color: #a93226; }

/* fixed parameters - can not be removed */
QPushButton#remove_button_disabled {
    background-color: #7b241c;
    color: #e6b0aa;
    border: none;
    border-radius: 8px;
    margin: 4px;
    font-size: 16px;
    font-weight: bold;
}
QPushButton#remove_button_disabled:hover   { background-color: #641e16; }
QPushButton#remove_button_disabled:pressed { background-color: #4d1711; }

/* ********************************* Scroll Bars ********************************* */
QScrollBar:vertical {
    width: 10px;
    background: transparent;
    margin: 8px 2px 8px 0;
}
QScrollBar::handle:vertical {
    background: #b8c6d8;
    border-radius: 5px;
    min-height: 40px;
}
QScrollBar::handle:vertical:hover { background: #8fa5c0; }

QScrollBar:horizontal {
    height: 10px;
    background: transparent;
    margin: 0 8px 2px 8px;
}
QScrollBar::handle:horizontal {
    background: #b8c6d8;
    border-radius: 5px;
    min-width: 40px;
}
QScrollBar::handle:horizontal:hover { background: #8fa5c0; }

/* hide the arrow buttons at the ends */
QScrollBar::add-line, QScrollBar::sub-line { width: 0; height: 0; }
QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }


"""
parameters_ta_style = """
/* ********************************* RootWidget ********************************* */
#RootWidget {
    border-radius: 12px;
    border: 1px solid #d0d7de;
    background: #94cfff;
}

/* ********************************* Scroll Content ********************************* */
#ScrollContent {
    background-color: #ffffff;
    padding: 10px;
    border-radius: 12px;
}

QScrollArea {
    border-radius: 12px;
    border: 1px solid #d0d7de;
}

/* ********************************* Group Title (min / max / type) ********************************* */
QLabel#group_title {
    font-size: 20px;
    font-weight: bold;
    color: #ffffff;
    padding: 6px 16px;
    border-radius: 10px;
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #1a98ff,
                                stop:1 #0077d7);
    border: 1px solid #0063b4;
}

/* ********************************* Column Wrap (set) ********************************* */
#column_wrap {
    border-radius: 12px;
    border: 1px solid #0077d7;
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #eaf4ff,
                                stop:1 #ffffff);
    padding: 8px;
}

#column_wrap:hover {
    border: 1px solid #1a98ff;
}

/* ********************************* Row Label (index) ********************************* */
QLabel#row_label {
    font-size: 15px;
    font-weight: bold;
    color: #2c3e50;
    min-width: 24px;
    padding: 2px 6px;
    border-radius: 6px;
    background: #d6eaff;
    border: 1px solid #a6c8ff;
    qproperty-alignment: AlignCenter;
}

/* ********************************* QLineEdit (values) ********************************* */
QLineEdit {
    border: 1px solid #a6c8ff;
    border-radius: 6px;
    padding: 4px 8px;
    background: #ffffff;
    font-size: 16px;
    max-width: 70px;
}

QLineEdit:focus {
    border: 1px solid #1a98ff;
    background: #f9fcff;
}

/* ********************************* QLineEdit (set name) ********************************* */
QLineEdit#set_name {
    font-size: 17px;
    font-weight: bold;
    color: #2c3e50;
    border: 1px solid #1a98ff;
    border-radius: 8px;
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #d2e1ff,
                                stop:1 #f0f8ff);
}

QLineEdit#set_name:focus {
    background: #ffffff;
}

/* ********************************* QComboBox ********************************* */
QComboBox {
    border: 1px solid #a6c8ff;
    border-radius: 6px;
    padding: 4px 8px;
    background: #ffffff;
    font-size: 16px;
    color: #2c3e50;
}

QComboBox:hover {
    border: 1px solid #1a98ff;
}

QComboBox:focus {
    border: 1px solid #1a98ff;
    background: #f9fcff;
}

QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: center left;
    width: 22px;
    border: none;
    border-radius: 6px;
    background: #d6eaff;
}

QComboBox QAbstractItemView {
    border: 1px solid #a6c8ff;
    background: #ffffff;
    selection-background-color: #1a98ff;
    selection-color: #ffffff;
    outline: none;
}

/* ********************************* buttons -> Add Button ********************************* */
QPushButton#add_button {
    background-color: #27ae60;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 6px 14px;
    font-size: 22px;
    font-weight: bold;
}

QPushButton#add_button:hover {
    background-color: #1e8449;
}

QPushButton#add_button:pressed {
    background-color: #196f3d;
}

/* ********************************* buttons -> Remove Button ********************************* */
QPushButton#remove_button {
    background-color: #e74c3c;
    color: white;
    border: none;
    border-radius: 14px;
    padding: 4px 8px;
    font-size: 16px;
}

QPushButton#remove_button:hover {
    background-color: #c0392b;
}

QPushButton#remove_button:pressed {
    background-color: #a93226;
}

/* ********************************* Scroll Bars ********************************* */
QScrollBar:horizontal {
    height: 12px;
    background: #eaf4ff;
    border-radius: 6px;
    margin: 2px;
}

QScrollBar::handle:horizontal {
    background: #a6c8ff;
    border-radius: 4px;
    min-width: 30px;
}

QScrollBar::handle:horizontal:hover {
    background: #1a98ff;
}

QScrollBar:vertical {
    width: 12px;
    background: #eaf4ff;
    border-radius: 6px;
    margin: 2px;
}

QScrollBar::handle:vertical {
    background: #a6c8ff;
    border-radius: 4px;
    min-height: 30px;
}

QScrollBar::handle:vertical:hover {
    background: #1a98ff;
}

QScrollBar::add-line, QScrollBar::sub-line {
    width: 0px;
    height: 0px;
}

QScrollBar::add-page, QScrollBar::sub-page {
    background: none;
}
"""
parameters_ta_window_style = """
                QWidget{
                    font: 20px;
                }
                QCheckBox::indicator {
                    width: 24px;
                    height: 24px;
                    border-radius: 12px;           /* עיגול */
                    border: 2px solid #007F2A;     /* רגיל */
                    background-color: white;
                }
                QCheckBox::indicator:checked {
                    background-color: #000000;     /* כתום כהה כשמסומן */
                    border: 2px solid #007F2A;
                }
                QWidget#container {
                    background-color: #C7FFDA;      /* כתום בהיר */
                }
"""

























