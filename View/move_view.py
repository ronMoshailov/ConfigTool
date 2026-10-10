from PyQt6.QtWidgets import QTableWidget, QHeaderView

# from Utilities.style import move_panel_style

from Utilities.enums import MoveType
from Utilities.style import move_panel_style
from View.base_view import BaseView


class MoveView(BaseView):
    def __init__(self):
        move_panel_style1 = """
        /* פאנל ראשי */
        QWidget {
            background-color: #1e1e2e;
            color: #cdd6f4;
            font-family: 'Segoe UI', Arial, sans-serif;
            font-size: 13px;
        }

        /* טבלה ראשית */
        QTableWidget#RootTable {
            background-color: #181825;
            alternate-background-color: #1e1e2e;
            gridline-color: #313244;
            border: 1px solid #313244;
            border-radius: 8px;
            selection-background-color: #45475a;
            selection-color: #cdd6f4;
        }

        /* כותרות הטבלה */
        QHeaderView::section {
            background-color: #313244;
            color: #cdd6f4;
            padding: 10px;
            border: none;
            border-bottom: 2px solid #45475a;
            font-weight: bold;
            font-size: 13px;
        }
        QTableCornerButton::section {
            background-color: #313244;
            border: none;
            border-top-left-radius: 8px;
        }

        /* כפתור הוספת מופע (ראשי) */
        QPushButton#add_button {
            background-color: #89b4fa;
            color: #11111b;
            font-weight: bold;
            border-radius: 6px;
            padding: 10px 20px;
            margin-top: 10px;
        }
        QPushButton#add_button:hover {
            background-color: #b4befe;
        }
        QPushButton#add_button:pressed {
            background-color: #74c7ec;
        }

        /* כפתור מחיקה (אדום עדין) */
        QPushButton#remove_button {
            background-color: #f38ba8;
            color: #11111b;
            font-weight: bold;
            border-radius: 4px;
            padding: 4px 8px;
        }
        QPushButton#remove_button:hover {
            background-color: #eba0ac;
        }
        QPushButton#remove_button:pressed {
            background-color: #e38c9f;
        }

        /* תיבות טקסט ותפריטים נפתחים בתוך התאים */
        QTableWidget#RootTable QLineEdit, 
        QTableWidget#RootTable QComboBox {
            background-color: #313244;
            color: #cdd6f4;
            border: 1px solid #45475a;
            border-radius: 4px;
            padding: 4px 8px;
        }
        QTableWidget#RootTable QLineEdit:focus, 
        QTableWidget#RootTable QComboBox:focus {
            border: 1px solid #89b4fa;
        }
        QTableWidget#RootTable QComboBox::drop-down {
            border: none;
            width: 20px;
        }
        QTableWidget#RootTable QComboBox QAbstractItemView {
            background-color: #313244;
            color: #cdd6f4;
            selection-background-color: #45475a;
            selection-color: #cdd6f4;
            border: 1px solid #45475a;
        }

        /* תיבת סימון (Checkbox) בתוך הטבלה */
        QTableWidget#RootTable QCheckBox {
            spacing: 5px;
        }
        QTableWidget#RootTable QCheckBox::indicator {
            width: 18px;
            height: 18px;
            border-radius: 4px;
            border: 1px solid #45475a;
            background-color: #313244;
        }
        QTableWidget#RootTable QCheckBox::indicator:checked {
            background-color: #a6e3a1;
            border: 1px solid #a6e3a1;
        }
        """
        super().__init__()
        # Fields
        self.tbl    = None

        # Controller Methods
        self.add_move_method            = None
        self.remove_move_method         = None
        self.rename_move_method         = None
        self.update_type_method         = None
        self.update_min_green_method    = None
        self.update_main_method         = None

        # Root
        root_layout = self._create_root_layout()

        # Self
        self.setLayout(root_layout)
        # self.setObjectName("RootWidget")
        # self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setStyleSheet(move_panel_style)
        self.hide()

    def show_view(self, moves_data):
        self.remove_all_rows_from_table(self.tbl)

        # Fill Table
        for idx, move in enumerate(moves_data):
            self.add_row_to_table(self.tbl)

            all_types = [t.value for t in MoveType]

            # callbacks
            callback_remove_btn     = lambda _     , m=move["name"]: self.handle_remove_btn(m)
            callback_rename_move    = lambda value , m=move["name"]: self.handle_rename(value, m)
            callback_update_type    = lambda text  , m=move["name"]: self.update_type_method(m, text)
            callback_update_main    = lambda state , m=move["name"]: self.update_main_method(m, state)
            callback_min_green      = lambda value , m=move["name"]: self.update_min_green_method(m, value)

            # items
            remove_btn          = self.create_button (text="X", callback_clicked=callback_remove_btn, object_name="remove_button")
            move_name_textbox   = self.create_textbox(text=move["name"], callback_text_edited=callback_rename_move)
            move_type_combo     = self.create_combo  (data=all_types, callback_text_changed=callback_update_type, disable_wheel_event=True)
            checkbox            = self.create_checkbox(is_checked=move["main"], callback_clicked=callback_update_main)
            container_checkbox  = self.create_widget()
            self.create_h_layout([checkbox], center=True, parent=container_checkbox, remove_margin=True)
            min_green_textbox   = self.create_textbox(text=str(move["min_green"]), callback_text_edited=callback_min_green)

            self.tbl.setCellWidget(idx, 0, remove_btn)
            self.tbl.setCellWidget(idx, 1, move_name_textbox)
            self.tbl.setCellWidget(idx, 2, move_type_combo)
            self.tbl.setCellWidget(idx, 3, container_checkbox)
            self.tbl.setCellWidget(idx, 4, min_green_textbox)

        self.show()

    # ============================== Create ============================== #


    # ============================== Handler ============================== #
    def handle_add_move(self, state):
        self.add_move_method()
        # self.add_documentation_method("new move added")

    def handle_remove_btn(self, move_name):
        self.remove_move_method(move_name)
        # self.add_documentation_method(f"{move_name} removed.")

    def handle_rename(self, value, move_name):
        error = self.rename_move_method(move_name, value)
        if error:
            self.show_error(error)

    def _create_root_layout(self):
        headers = ["מחיקה", "שם מופע", "סוג", "מופע ראשי", "מינימום ירוק"]
        self.tbl = self.create_table(row_count=0, column_count=5, parent=self, horizontal_header=headers, vertical_header=False)
        self.tbl.setColumnWidth(0, 90)
        self.tbl.verticalHeader().setDefaultSectionSize(60)
        self.tbl.setObjectName("RootTable")

        # Headers
        header = self.tbl.horizontalHeader()                                    # get horizontal header
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)            # set fixed width to column 0
        for col in range(1, self.tbl.columnCount()):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.Stretch)    # set each column to stretch
        add_move_btn    = self.create_button(text="הוסף מופע", callback_clicked=self.handle_add_move, object_name="add_button")
        root_layout     = self.create_v_layout([self.tbl, add_move_btn])
        return root_layout