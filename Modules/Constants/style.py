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
    QWidget#root_settings{
        background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #d7bbff, stop:1 #f1e8ff);
    }
    /* ********************************* Title Label ********************************* */
    QLabel#Title {
        background: qlineargradient(x1:0, y1:1, x2:0, y2:0, stop:0 #e9d0fb, stop:1 #b3ecff);
        color: black;
        border: 3px solid #4b0082;
        border-radius: 20px;
        padding: 15px 30px;
        font-size: 28px;
        font-weight: bold;
        font-family: "Arial Black", sans-serif;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.4);
    }
    
    /* ********************************* Buttons ********************************* */
    QPushButton[class="settings_button"] {
        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #BB8FCE, stop:1 #7D3C98);
        color: white;
        border: 2px solid #6C3483;
        border-radius: 10px;
        padding: 0px;
        font-weight: bold;
        font-size: 18px;
        min-width: 150px;
        min-height: 36px;
    }
    
    QPushButton[class="settings_button"]:hover {
        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #A569BD, stop:1 #633974);
        border: 2px solid #512E5F;
    }
    
    /* ********************************* QLabel ********************************* */
    QLabel {
        background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #fdfefe, stop:1 #ebedef);
        color: #2c3e50;
        border: 1px solid #d5d8dc;
        border-radius: 8px;
        padding: 8px 12px;
        font-size: 24px;
        font-weight: bold;
        min-width: 220px;
        border: 1px solid #8b00a5;
    }
    
    /* ********************************* LineEdit ********************************* */
    QLineEdit{
        background-color: white; 
        border-radius: 10px; 
        min-height: 50px; 
        font-weight: bold; 
        font-size: 18px;
        border: 1px solid #8b00a5;
    }
    
    /* ********************************* QListWidget ********************************* */
    QListWidget {
        font-size: 18px;
        font-weight: bold;
        color: #2c3e50;
        padding: 5px;
    }
    
    QListWidget::item {
        background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #ffffff, stop:1 #e0d4ff);
        border: 1px solid #d5b3ff;
        border-radius: 8px;
        margin: 3px 0px;
        padding: 8px 12px;
    }
    
    QListWidget::item:selected {
        background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #bfa0ff, stop:1 #9b5de5);
        color: white;
        border: 1px solid #8b00a5;
    }
    
    /* ********************************* QComboBox ********************************* */
    QComboBox {
        background-color: #F5EEF8;
        color: #512E5F;
        border: 2px solid #8E44AD;
        border-radius: 8px;
        padding: 5px 12px;
        font-size: 16px;
        font-weight: bold;
        min-width: 150px;
        min-height: 32px;
    }
    
    QComboBox:hover {
        background-color: #E8DAEF;
        border: 2px solid #7D3C98;
    }
    
    QComboBox:focus {
        border: 2px solid #6C3483;
        background-color: #F4ECF7;
    }
    
    QComboBox::drop-down {
        subcontrol-origin: padding;
        subcontrol-position: top right;
        width: 30px;
        border-left: 1px solid #BB8FCE;
        border-top-right-radius: 6px;
        border-bottom-right-radius: 6px;
    }

    QComboBox::down-arrow {
        width: 10px;
        height: 10px;
    }
    
    QComboBox QAbstractItemView {
        background-color: #F5EEF8;
        color: #512E5F;
        border: 2px solid #8E44AD;
        border-radius: 6px;
        selection-background-color: #8E44AD;
        selection-color: white;
        padding: 4px;
        outline: none;
    }
    
    QComboBox QAbstractItemView::item {
        min-height: 30px;
        padding: 5px;
    }
    
    QComboBox QAbstractItemView::item:hover {
        background-color: #D7BDE2;
        color: #4A235A;
    }

"""



config_tool_style = """
    QWidget{
    
    }
    
    QWidget[class="background"]{
        border-radius: 20px;
        border: 1px solid #793ff8;
    }
    
    /* ********************************* Root Background ********************************* */
    

    """

root_layout = """
"""
push_button_style = """
    /* ********************************* QPushButton ********************************* */
    
"""

io24_panel_style = """
/* ********************************* RootWidget ********************************* */
#RootWidget {
    border-radius: 12px;
    border: 1px solid #0062b3;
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

/* ********************************* Column Wrap ********************************* */
#column_wrap {
    border-radius: 12px;
    border: 1px solid #0077d7;
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #eaf4ff,
                                stop:1 #ffffff);
    padding: 8px;
}

/* ********************************* Title ********************************* */
QLabel#title {
    font-size: 18px;
    font-weight: bold;
    color: #2c3e50;
    padding: 6px 10px;
    border-radius: 10px;
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #d2e1ff,
                                stop:1 #f0f8ff);
    border: 1px solid #1a98ff;
}

QLabel#title:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #eaf2ff,
                                stop:1 #ffffff);
    border: 1px solid #3498db;
}

/* ********************************* Table ********************************* */
QTableWidget#tbl {
    border: 1px solid #a6c8ff;
    border-radius: 8px;
    gridline-color: #cdddf5;
    background-color: #ffffff;
    alternate-background-color: #f4f9ff;   /* color the even row */
}

QTableWidget#tbl QLabel {
    background: transparent;
    color: #2c3e50;
}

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

/* ********************************* Table -> QComboBox ********************************* */
QTableWidget#tbl QComboBox {
    border: 1px solid #a6c8ff;
    border-radius: 6px;
    padding: 2px 6px;
    margin: 3px;
    background: #ffffff;
    font-size: 16px;
    color: #2c3e50;
}

QTableWidget#tbl QComboBox:hover {
    border: 1px solid #1a98ff;
    background: #f9fcff;
}

QTableWidget#tbl QComboBox::drop-down {
    border-left: none;
    width: 18px;
}

QTableWidget#tbl QComboBox QAbstractItemView {
    border: 1px solid #a6c8ff;
    background: #ffffff;
    selection-background-color: #1a98ff;
    selection-color: white;
}

QTableWidget#tbl QComboBox QScrollBar:vertical {
    border: none;
    background: transparent;
    width: 8px;
    margin: 2px 0;
}

QTableWidget#tbl QComboBox QScrollBar::handle:vertical {
    background: #a6c8ff;
    border-radius: 4px;
    min-height: 20px;
}

QTableWidget#tbl QComboBox QScrollBar::handle:vertical:hover {
    background: #7ea1ff;
}

QTableWidget#tbl QComboBox QScrollBar::add-line:vertical,
QTableWidget#tbl QComboBox QScrollBar::sub-line:vertical {
    height: 0px;
}

/* ********************************* Scroll Area -> horizontal scrollbar ********************************* */
QScrollArea QScrollBar:horizontal {
    height: 10px;
    margin: 2px 4px 4px 4px;
    background: transparent;
}

QScrollArea QScrollBar::handle:horizontal {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                stop:0 #5dade2, stop:1 #2e86c1);
    border: 1px solid #2471a3;
    border-radius: 5px;
    min-width: 24px;
}

QScrollArea QScrollBar::handle:horizontal:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                stop:0 #5499c7, stop:1 #21618c);
}

QScrollArea QScrollBar::add-line:horizontal,
QScrollArea QScrollBar::sub-line:horizontal {
    width: 0px;
}

/* ********************************* Buttons -> Add Button ********************************* */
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

/* ********************************* Buttons -> Remove Button ********************************* */
QPushButton#remove_button {
    background-color: #e74c3c;
    color: white;
    border: none;
    border-radius: 14px;
    padding: 4px 8px;
    font-size: 16px;
    font-weight: bold;
}

QPushButton#remove_button:hover {
    background-color: #c0392b;
}

QPushButton#remove_button:pressed {
    background-color: #a93226;
}
"""

nta_parameters_panel_style = """
/* ********************************* Global Style ********************************* */
QWidget {
    background-color: #f5f7fa;
    font-size: 20px;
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
    gridline-color: #e5e7eb;
    padding: 10px;
}

/* ********************************* QHeaderView ********************************* */
QHeaderView::section {
    background: #3498db;
    color: white;
    font-weight: bold;
    font-size: 22px;
    padding: 6px 10px;
    border: 1px solid #e5e7eb;
}

QHeaderView::section:hover {
    background: #2563eb;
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

QPushButton#add_button:hover {
    background-color: #1e8449;
}

QPushButton#add_button:pressed {
    background-color: #196f3d;
}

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

QPushButton#remove_button:hover {
    background-color: #c0392b;
}

QPushButton#remove_button:pressed {
    background-color: #a93226;
}

QPushButton#remove_button_disabled {
    background-color: #7b241c;
    color: #e6b0aa;
    border: none;
    border-radius: 8px;
    margin: 4px;
    font-size: 16px;
    font-weight: bold;
}

QPushButton#remove_button_disabled:hover {
    background-color: #641e16;
}

QPushButton#remove_button_disabled:pressed {
    background-color: #4d1711;
}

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



















move_panel_style = """
/* ********************************* Global Style ********************************* */
QWidget {
    background-color: #f5f7fa;
    font-size: 22px;
}

/* ********************************* RootWidget ********************************* */
#RootWidget {
    border-radius: 10px;
    border: 1px solid #0062b3;
    background: #94cfff;
}

/* ********************************* QTableWidget ********************************* */
#RootTable {
    background-color: white;
    border: 1px solid #d0d7de;
    gridline-color: #e1e4e8;
}

#RootTable::item {
    padding: 6px;
}

#RootTable::item:selected {
    background: #d6eaf8;
}

/* ********************************* QHeaderView ********************************* */
QHeaderView::section {
    background-color: #d2e1ff;
    color: #2c3e50;
    font-weight: bold;
    border: 1px solid #d0d7de;
    padding: 6px;
}

/* ********************************* QLineEdit ********************************* */
QLineEdit {
    border: 1px solid #d0d7de;
    border-radius: 6px;
    padding: 4px 6px;
    background-color: #ffffff;
}

QLineEdit:focus {
    border: 1px solid #3498db;
    background-color: #f0f8ff;
}

/* ********************************* QComboBox ********************************* */
QComboBox {
    border: 1px solid #d0d7de;
    border-radius: 6px;
    padding: 4px 6px;
    background-color: #ffffff;
    spacing: 0px;
}

QComboBox:hover {
    border: 1px solid #3498db;
}

QComboBox::drop-down {
    border-left: 1px solid #d0d7de;
    width: 20px;
}

/* ********************************* QCheckBox ********************************* */
QCheckBox::indicator {
    width: 40px;
    height: 40px;
    border-radius: 6px;
    border: 2px solid #b0b8c1;
    background-color: #ffffff;
}

QCheckBox::indicator:hover {
    border: 2px solid #3498db;
}

QCheckBox::indicator:checked {
    background-color: #3498db;
    border: 2px solid #3498db;
}

QCheckBox::indicator:checked:hover {
    background-color: #218cad;
    border: 2px solid #218cad;
}

/* ********************************* QPushButton -> remove_button ********************************* */
QPushButton#remove_button {
    background-color: #e74c3c;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 4px 10px;
    font-weight: bold;
}

QPushButton#remove_button:hover {
    background-color: #c0392b;
}

QPushButton#remove_button:pressed {
    background-color: #a93226;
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

QPushButton#add_button:hover {
    background-color: #1e8449;
}

QPushButton#add_button:pressed {
    background-color: #196f3d;
}
"""
matrix_panel_style = """
/* ********************************* RootWidget ********************************* */
#RootWidget {
    border-radius: 10px;
    border: 1px solid #0062b3;
    background: #94cfff;
}

/* ********************************* QTableWidget ********************************* */
QTableWidget {
    background: #ffffff;
    border: 1px solid #e5e7eb;
    border-radius: 10px;
    gridline-color: #e5e7eb;
    alternate-background-color: #f9fafb;   /* color the even row */
    padding: 10px;
}

QTableWidget::item:hover {
    background: #c2eaff;
}

/* ********************************* QHeaderView ********************************* */
QHeaderView::section {
    background: #3498db;
    color: white;
    font-weight: bold;
    font-size: 24px;
    padding: 6px 10px;
    border: 1px solid #e5e7eb;
}
QHeaderView::section:horizontal {
    border-top-left-radius: 10px;
    border-top-right-radius: 10px;
}
QHeaderView::section:hover {
    background: #2563eb;   /* כחול כהה יותר */
}

/* ********************************* QScrollBar ********************************* */
QScrollBar:vertical {
    width: 10px;
    margin: 4px 4px 4px 2px;           /* top right bottom left */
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

/ ******************** remove the scrollbar buttons -> horizontal ******************** /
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

QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0;
}

/ ******************** remove the scrollbar buttons -> vertical ******************** /
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0;
}
"""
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
    min-width: 130px;
}

QLabel#side_title {
    font-size: 16px;
    font-weight: bold;
    color: #1f3a5f;
    padding-bottom: 6px;
    border-bottom: 1px solid #e3e9f1;
}

QCheckBox#auto_checkbox {
    font-size: 15px;
    color: #2c3e50;
    spacing: 8px;
    padding: 6px 2px;
}

/* ********************************* QPushButton -> Sort Button ********************************* */
QPushButton#sort_button {
    background-color: #5b8def;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 15px;
    font-weight: bold;
}
QPushButton#sort_button:hover   { background-color: #4677d6; }
QPushButton#sort_button:pressed { background-color: #3762b5; }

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
detector_panel_style = """
/* ********************************* Global Style ********************************* */
QWidget {
    background-color: #f5f7fa;
    font-size: 22px;
}

/* ********************************* RootWidget ********************************* */
#RootWidget {
    border-radius: 10px;
    border: 1px solid #0062b3;
    background: #94cfff;
}

/* ********************************* QTableWidget ********************************* */
#RootTable {
    background-color: white;
    border: 1px solid #d0d7de;
    gridline-color: #e1e4e8;
}

#RootTable::item {
    padding: 6px;
}

#RootTable::item:selected {
    background: #d6eaf8;
}

/* ********************************* QHeaderView ********************************* */
QHeaderView::section {
    background-color: #d2e1ff;
    color: #2c3e50;
    font-weight: bold;
    border: 1px solid #d0d7de;
    padding: 6px;
}

/* ********************************* QLineEdit ********************************* */
QLineEdit {
    border: 1px solid #d0d7de;
    border-radius: 6px;
    padding: 4px 6px;
    background-color: #ffffff;
}

QLineEdit:focus {
    border: 1px solid #3498db;
    background-color: #f0f8ff;
}

/* ********************************* QComboBox ********************************* */
QComboBox {
    border: 1px solid #d0d7de;
    border-radius: 6px;
    padding: 4px 6px;
    background-color: #ffffff;
    spacing: 0px;
}

QComboBox:hover {
    border: 1px solid #3498db;
}

QComboBox::drop-down {
    border-left: 1px solid #d0d7de;
    width: 20px;
}

/* ********************************* QCheckBox ********************************* */
QCheckBox::indicator {
    width: 40px;
    height: 40px;
    border-radius: 6px;
    border: 2px solid #b0b8c1;
    background-color: #ffffff;
}

QCheckBox::indicator:hover {
    border: 2px solid #3498db;
}

QCheckBox::indicator:checked {
    background-color: #3498db;
    border: 2px solid #3498db;
}

QCheckBox::indicator:checked:hover {
    background-color: #218cad;
    border: 2px solid #218cad;
}

/* ********************************* QPushButton -> Remove Button ********************************* */
QPushButton#remove_button {
    background-color: #e74c3c;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 4px 10px;
    font-weight: bold;
}

QPushButton#remove_button:hover {
    background-color: #c0392b;
}

QPushButton#remove_button:pressed {
    background-color: #a93226;
}

/* ********************************* QPushButton -> Add Button ********************************* */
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

"""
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
image_panel_style = """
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

QScrollArea{
    border-radius: 12px;
    border: 1px solid #d0d7de;
}

/* ********************************* Column Wrap ********************************* */
#column_wrap {
    border-radius: 12px;
    border: 1px solid #0077d7;
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #eaf4ff,
                                stop:1 #ffffff);
    padding: 8px;
}

/* ********************************* title ********************************* */
QLabel#title {
    font-size: 18px;
    font-weight: bold;
    color: #2c3e50;
    padding: 6px 10px;
    border-radius: 10px;
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #d2e1ff,
                                stop:1 #f0f8ff);
    border: 1px solid #1a98ff;
}
QLabel#title:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #eaf2ff,
                                stop:1 #ffffff);
    border: 1px solid #3498db;
}

/* ********************************* table ********************************* */
QTableWidget#tbl {
    border: 1px solid #a6c8ff;
    border-radius: 8px;
    gridline-color: #cdddf5;
    background-color: #ffffff;
}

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


/* ********************************* buttons -> Update Button ********************************* */
QPushButton#update_button {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 #27d6f7,
                                      stop:1 #068faa);
    border: 1px solid #3a8f22;
    border-radius: 18px;
    padding: 6px 12px;
    font-size: 18px;
    font-weight: bold;
    color: #2c3e50;
}
QPushButton#update_button:hover {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 #40b9da,
                                      stop:1 #1f73ba);
    color: white;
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

/* ********************************* QLineEdit ********************************* */
QLineEdit {
    border: 1px solid #a6c8ff;
    border-radius: 6px;
    padding: 4px 8px;
    background: #ffffff;
    font-size: 16px;
    text-align: right;
}
QLineEdit:focus {
    border: 1px solid #1a98ff;
    background: #f9fcff;
}

/* ********************************* QCheckBox ********************************* */
QCheckBox#checkbox_comment::indicator {
    width: 18px;
    height: 18px;
    border-radius: 4px;
    border: 2px solid #7ea1ff;
    background: #ffffff;
}
QCheckBox#checkbox_comment::indicator:hover {
    border: 2px solid #1a98ff;
}
QCheckBox#checkbox_comment::indicator:checked {
    background-color: #0077d8;
    border: 2px solid #0077d8;
}
"""


io64_style = """
/* ********************************* Root ********************************* */
#RootWidget {
    background: #94cfff;
    border-radius: 12px;
    border: 1px solid #0062b3;
}

/* ********************************* Titles ********************************* */
QLabel#table_title {
    font-size: 22px;
    font-weight: bold;
    color: #2c3e50;
    background: #eef3fb;
    border: 1px solid #cfd8e3;
    border-radius: 8px;
    padding: 6px;
    min-height: 40px;
}

/* ********************************* Card ********************************* */
QWidget#card {
    background: #e4f0fb;
    border-radius: 12px;
    border: 1px solid #d0d7de;
    padding: 8px;
}

/* ********************************* Table ********************************* */
QTableWidget {
    background: #ffffff;
    border-radius: 10px;
    border: 1px solid #cfd8e3;
    gridline-color: #dfe6ee;
    font-size: 14px;
}

/* Header */
QHeaderView::section {
    background: #eef3fb;
    border: 1px solid #cfd8e3;
    padding: 4px;
    font-weight: bold;
}

/* Selected row */
QTableWidget::item:selected {
    background: #5b8def;
    color: white;
}

/* Hover */
QTableWidget::item:hover {
    background: #e4ecf8;
}

/* ********************************* Scroll ********************************* */
QScrollBar:vertical {
    background: #f1f1f1;
    width: 10px;
    border-radius: 5px;
}

QScrollBar::handle:vertical {
    background: #c1c9d6;
    border-radius: 5px;
}

QScrollBar::handle:vertical:hover {
    background: #aab4c3;
}
"""
inter_stage_panel_style = """
/* ********************************* RootWidget ********************************* */
QWidget#root {
    border-radius: 16px;
    border: 1px solid #1a98ff;
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #c6e9ff, stop:1 #e6f7ff);
    padding: 10px;
}

/* ********************************* Scroll Area ********************************* */
QScrollArea {
    border-radius: 12px;
    border: 1px solid #d0d7de;
}
#ScrollContent {
    background-color: #ffffff;    
    padding: 10px;
    border-radius: 12px;
}

/* ********************************* Title ********************************* */
QLabel#title {
    font-size: 26px;
    font-weight: bold;
    color: #2c3e50;
    padding: 6px 12px;
    border-radius: 12px;
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #d2e1ff,
                                stop:1 #f0f8ff);
    border: 1px solid #1a98ff;
    text-align: center;
}
QLabel#title:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #eaf2ff,
                                stop:1 #ffffff);
    border: 1px solid #3498db;
}

/* ********************************* QTableWidget ********************************* */
QTableWidget {
    border: 1px solid #a6c8ff;
    gridline-color: #dce6f1;
    font-size: 14px;
    selection-background-color: #cceeff;
    alternate-background-color: #f5faff;
}

QHeaderView::section {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #d6eaff, stop:1 #ffffff);
    border: 1px solid #a6c8ff;
    padding: 6px;
    font-weight: bold;
    color: #2c3e50;
}
QHeaderView::section:hover {
    background-color: #ecf5ff;
}

QWidget#Wrap {
    border-radius: 14px;
    border: 1px solid #1a98ff;         /* גבול כחול עדין */
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,stop:0 #ffffff, stop:1 #e6f7ff);
    padding: 10px;
    margin-bottom: 12px;
    /* צל קל כדי שיבלוט מעל הרקע */
    box-shadow: 2px 2px 8px rgba(0,0,0,0.08);
}

/* ********************************* Wrap ********************************* */

/* ********************************* QPushButton ********************************* */
QPushButton#add_inter_stage_button,
QPushButton#add_action_button,
QPushButton#remove_button,
QPushButton#update_button {
    color: white;
    font-weight: bold;
    border-radius: 14px;
    padding: 6px 16px;
    font-size: 16px;
    border: none;
    min-height: 36px;
}

/* Add Inter Stage Button */
QPushButton#add_inter_stage_button {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #00bfa5, stop:1 #26c6da);
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}
QPushButton#add_inter_stage_button:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #26c6da, stop:1 #00bfa5);
    box-shadow: 0 6px 8px rgba(0,0,0,0.15);
}
QPushButton#add_inter_stage_button:pressed {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #009688, stop:1 #00acc1);
    box-shadow: none;
}

/* Add Action Button */
QPushButton#add_action_button {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #76ff03, stop:1 #4caf50);
    border: 1px solid #1a98ff;
}
QPushButton#add_action_button:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #5fd000, stop:1 #338237);
}

/* Remove Button */
QPushButton#remove_button {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #ff5252, stop:1 #b71c1c);
}
QPushButton#remove_button:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #ff1744, stop:1 #d50000);
}

/* Update Button */
QPushButton#update_button {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #6ee96e, stop:1 #4caf50);
}
QPushButton#update_button:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #5fba63, stop:1 #338237);
}

/* ********************************* QComboBox ********************************* */
QComboBox {
    border: 1px solid #a6c8ff;
    border-radius: 8px;
    padding: 4px 6px;
    font-size: 14px;
    background-color: #ffffff;
}
QComboBox::drop-down {
    border-left: 1px solid #a6c8ff;
}
QComboBox QAbstractItemView {
    border: 1px solid #a6c8ff;
    selection-background-color: #cceeff;
    selection-color: #1f3b4d;
    background-color: #ffffff;
}

/* ********************************* QLineEdit ********************************* */
QLineEdit {
    border: 1px solid #a6c8ff;
    border-radius: 6px;
    padding: 4px 8px;
    background: #ffffff;
    font-size: 14px;
}
QLineEdit:focus {
    border: 1px solid #1a98ff;
    background: #f0f9ff;
}

/* ********************************* QCheckBox ********************************* */
QCheckBox {
    spacing: 6px;
    font-size: 14px;
    color: #2c3e50;
}
QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border-radius: 4px;
    border: 2px solid #7ea1ff;
    background: #ffffff;
}
QCheckBox::indicator:hover {
    border: 2px solid #1a98ff;
}
QCheckBox::indicator:checked {
    background-color: #0077d8;
    border: 2px solid #0077d8;
}

"""
main_window_style = """
        QMainWindow {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #cce0ff, stop:1 #e6f2fe);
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

parameters_nta_style = """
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
QTableWidget#tbl QLineEdit#value_cell:focus {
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