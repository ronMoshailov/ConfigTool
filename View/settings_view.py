from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QHBoxLayout, QVBoxLayout, QListWidgetItem

from Utilities.constants import Constants
from Utilities.enums import Authority
from Utilities.variables import Var

import Utilities
from View.base_view import BaseView


class SettingsView(BaseView):
    """
    SettingsView manages the settings of the app.

    Layout:
    The View have 2 sides.
    Left Side - This side manages the information about previous programmers.
    Right Side - This side manages the general settings (Node name, Node Number, etc.).
    """
    def __init__(self):
        super().__init__()

        # Controller Methods
        self.update_junction_number_method  = None
        self.update_junction_name_method    = None
        self.update_version_method          = None
        self.update_first_cycle_ext_method  = None
        self.update_planning_date_method    = None
        self.update_update_date_method      = None
        self.push_to_history_method         = None
        self.remove_from_history_method     = None
        self.get_date_method                = None

        # ========== Build Layout ========== #
        history_list_layout = self._build_history_layout()
        settings_layout = self._build_settings_layout()
        root_layout = self._build_root_layout([history_list_layout, settings_layout])

        # ========== Self ========== #
        self.setObjectName("root_settings")
        self.setProperty("class", "background")     # property → קבוצה
        self.setLayout(root_layout)
        self.setStyleSheet(Utilities.style.settings_panel_style)
        self.hide()

    def show_view(self, data):
        # Clear
        self.history_list.clear()

        # Update data from DB to view
        self.junc_textbox.setText(str(data["junction_num"]))
        self.junction_name_textbox.setText(data["junction_name"])
        self.version_textbox.setText(data["version"])
        self.first_cycle_ext_textbox.setText(str(data["first_ext"]))
        self.planning_date_textbox.setText(data["planning_date"].strftime("%d.%m.%Y"))
        self.update_date_textbox.setText(data["update_date"].strftime("%d.%m.%Y"))

        # Insert data to the list
        for date, author in data["history"]:
            text = f"{date} - {author}"
            item = QListWidgetItem(text)
            self.history_list.addItem(item)

        # Show view
        self.show()

    # ============================== Layout ============================== #
    def _build_history_layout(self):
        """
        This method build the left side of the view.
        The left side manages the history.
        """
        # Title
        title                       = self.create_label("היסטוריה", center=True)

        # List
        self.history_list           = self.create_list(callback_item_double_click=self._remove_item_from_list)

        # Programmer
        combo                       = self.create_combo(list(Constants.EMPLOYEES.keys()), callback_text_changed=self._on_change_programmer)
        self.programmer_textbox     = self.create_textbox()
        label                       = self.create_label("שם", center=True)
        programmer_layout           = self.create_h_layout([combo, self.programmer_textbox, label])

        # Date
        btn                         = self.create_button("רשום תאריך", self._on_write_date, property_name="nav_button")
        btn.setProperty("class", "settings_button")
        self.date_textbox           = self.create_textbox()
        label                       = self.create_label("תאריך", center=True)
        date_layout                 = self.create_h_layout([btn, self.date_textbox, label])

        # "Add To List" Button
        add_btn                     = self.create_button("הוסף", self._add_to_history, property_name="nav_button")
        add_btn.setProperty("class", "settings_button")

        return self.create_v_layout([title, self.history_list, programmer_layout, date_layout, add_btn])

    def _build_settings_layout(self):
        """
        This method build the right side of the view.
        The right side manages the settings of the app.
        """
        # ========== Settings Layout ========== #
        settings_layout     = QVBoxLayout()

        # Junction Number
        label = self.create_label("מספר צומת", center=True)
        self.junc_textbox = self.create_textbox(callback_text_edited=self._on_change_junction_number)

        layout = QHBoxLayout()
        layout.addWidget(self.junc_textbox)
        layout.addWidget(label)

        settings_layout.addLayout(layout)

        # Junction Name
        label = self.create_label("שם צומת", center=True)
        self.junction_name_textbox = self.create_textbox(callback_text_edited=self._on_change_junction_name)

        layout = QHBoxLayout()
        layout.addWidget(self.junction_name_textbox)
        layout.addWidget(label)

        settings_layout.addLayout(layout)

        # Version
        label = self.create_label("גרסה", center=True)
        self.version_textbox = self.create_textbox(callback_text_edited=self._on_change_version)

        layout = QHBoxLayout()
        layout.addWidget(self.version_textbox)
        layout.addWidget(label)

        settings_layout.addLayout(layout)

        # First Cycle Extension
        label = self.create_label("הארכה ראשונית", center=True)
        self.first_cycle_ext_textbox = self.create_textbox(callback_text_edited=self._on_change_first_cycle_ext)

        layout = QHBoxLayout()
        layout.addWidget(self.first_cycle_ext_textbox)
        layout.addWidget(label)

        settings_layout.addLayout(layout)

        #
        settings_layout.addSpacing(20)

        label = self.create_label("תאריך תכנון", center=True)
        self.planning_date_textbox = self.create_textbox(callback_text_edited=self._on_change_planning_date)

        layout = QHBoxLayout()
        layout.addWidget(self.planning_date_textbox)
        layout.addWidget(label)

        settings_layout.addLayout(layout)

        label = self.create_label("תאריך עדכון", center=True)
        self.update_date_textbox = self.create_textbox(callback_text_edited=self._on_change_update_date)

        layout = QHBoxLayout()
        layout.addWidget(self.update_date_textbox)
        layout.addWidget(label)

        settings_layout.addLayout(layout)


        settings_layout.addStretch()
        return settings_layout

    def _build_root_layout(self, layout_list):
        # ========== Root Layout ========== #
        root_layout = QVBoxLayout()

        # Title
        if Var.AUTHORITY == Authority.TEL_AVIV:
            title = "Tel Aviv Version"
        elif Var.AUTHORITY == Authority.NETIVEI_ISRAEL:
            title = "Maatz Version"
        elif Var.AUTHORITY == Authority.JERUSALEM:
            title = "Jerusalem Version"
        elif Var.AUTHORITY == Authority.NTA:
            title = "NTA Version"
        elif Var.AUTHORITY == Authority.NETIVEI_ISRAEL_FALCON:
            title = "Maatz (FALCON) Version"
        else:
            title = "Authority not found"

        title = self.create_label(title, object_name="Title", center=True)

        # ========== Content Layout ========== #
        content_layout = self.create_h_layout(layout_list)

        # Root Layout
        root_layout.addWidget(title)
        root_layout.addLayout(content_layout)

        return root_layout


    # ============================== CRUD ============================== #
    def _add_to_history(self):
        self.push_to_history_method(self.date_textbox.text(), self.programmer_textbox.text())
        self.programmer_textbox.clear()
        self.date_textbox.clear()

    def _on_change_junction_number(self, text):
        self.update_junction_number_method(text)

    # def _on_change_full_junction_number(self):
    #     self.update_junction_number_method(self.junc_textbox.text())

    def _on_change_junction_name(self, text):
        self.update_junction_name_method(text)

    def _on_change_version(self, text):
        self.update_version_method(text)

    def _on_change_first_cycle_ext(self, text):
        self.update_first_cycle_ext_method(text)

    def _on_change_programmer(self, text):
        if text == "-":
            return
        self.programmer_textbox.setText(Constants.EMPLOYEES[text])
        self._on_write_date()

    def _on_write_date(self):
        date = self.get_date_method()
        self.date_textbox.setText(date)

    def _remove_item_from_list(self, item: QListWidgetItem):
        value = item.text()
        date, author = value.split(" - ", 1)
        self.remove_from_history_method(date, author)

    def _on_change_planning_date(self, text):
        self.update_planning_date_method(text)

    def _on_change_update_date(self, text):
        self.update_update_date_method(text)
