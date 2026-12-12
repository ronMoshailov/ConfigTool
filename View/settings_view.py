from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QListWidget, QListWidgetItem, QAbstractItemView, QListView
from datetime import datetime

from Modules.Constants.constants import Constants
from Modules.Constants.enums import Authority
from Modules.Constants.style import settings_panel_style
from Modules.Constants.variables import Var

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
        self.get_code_method            = None

        self.update_planning_date_method    = None
        self.update_update_date_method      = None

        self.push_to_history_method         = None
        self.remove_from_history_method     = None

        # ========== Build Layout ========== #
        history_list_layout = self._build_history_layout()
        settings_layout = self._build_settings_layout()
        root_layout = self._build_root_layout([history_list_layout, settings_layout])

        # ========== Self ========== #
        self.setObjectName("root_settings")
        self.setProperty("class", "background")     # property → קבוצה
        self.setLayout(root_layout)
        self.setStyleSheet(settings_panel_style)
        self.hide()

    def show_view(self, data):
        # Clear
        self.history_list.clear()

        # Title
        if Var.AUTHORITY == Authority.TEL_AVIV:
            self.title_label.setText("Tel Aviv Version")
        elif Var.AUTHORITY == Authority.NETIVEI_ISRAEL:
            self.title_label.setText("Maatz Version")
        elif Var.AUTHORITY == Authority.JERUSALEM:
            self.title_label.setText("Jerusalem Version")
        elif Var.AUTHORITY == Authority.NTA:
            self.title_label.setText("NTA Version")
        elif Var.AUTHORITY == Authority.NETIVEI_ISRAEL_FALCON:
            self.title_label.setText("Maatz (FALCON) Version")
        else:
            self.title_label.setText("Authority not found")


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

        # Comments (display only)
        self._fill_comments(data.get("comments") or [])

        # Show view
        self.show()

    # ============================== Layout ============================== #
    def _build_history_layout(self):
        """
        Build the left side of the view.
        The left side manages the history.
        """
        history_layout = self.create_v_layout()

        # Title
        title = self.create_label("היסטוריה", object_name="section_title", center=True)
        history_layout.addWidget(title)

        # List
        self.history_list           = self.create_list(callback_item_double_click=self._remove_item_from_list)
        history_layout.addWidget(self.history_list)

        # Programmer
        combo                       = self.create_combo(list(Constants.EMPLOYEES.keys()), callback_text_changed=self._on_change_programmer)
        self.programmer_textbox     = self.create_textbox()
        label                       = self.create_label("שם", center=True)
        programmer_layout           = self.create_h_layout([combo, self.programmer_textbox, label])
        history_layout.addLayout(programmer_layout)

        # Date
        btn                 = self.create_button("רשום תאריך", self._on_write_date, property_name="settings_button")
        self.date_textbox   = self.create_textbox()
        label               = self.create_label("תאריך", center=True)

        date_layout         = self.create_h_layout([btn, self.date_textbox, label])
        history_layout.addLayout(date_layout)

        # "Add To List" Button
        add_btn                     = self.create_button("הוסף", self._add_to_history, property_name="settings_button")
        history_layout.addWidget(add_btn)

        return history_layout

    def _build_settings_layout(self):
        """
        This method build the right side of the view.
        The right side manages the settings of the app.
        """
        # ========== Settings Layout ========== #
        settings_layout = self.create_v_layout()

        # Junction Number
        label = self.create_label("מספר צומת", center=True)
        self.junc_textbox = self.create_textbox(callback_text_edited=self._on_change_junction_number)

        layout = self.create_h_layout([self.junc_textbox, label])
        settings_layout.addLayout(layout)

        # Junction Name
        label = self.create_label("שם צומת", center=True)
        self.junction_name_textbox = self.create_textbox(callback_text_edited=self._on_change_junction_name)

        layout = self.create_h_layout([self.junction_name_textbox, label])
        settings_layout.addLayout(layout)

        # Version
        label = self.create_label("גרסה", center=True)
        self.version_textbox = self.create_textbox(callback_text_edited=self._on_change_version)

        layout = self.create_h_layout([self.version_textbox, label])
        settings_layout.addLayout(layout)

        # First Cycle Extension
        label = self.create_label("הארכה ראשונית", center=True)
        self.first_cycle_ext_textbox = self.create_textbox(callback_text_edited=self._on_change_first_cycle_ext)

        layout = self.create_h_layout([self.first_cycle_ext_textbox, label])
        settings_layout.addLayout(layout)

        #
        settings_layout.addSpacing(20)

        label = self.create_label("תאריך תכנון", center=True)
        self.planning_date_textbox = self.create_textbox(callback_text_edited=self._on_change_planning_date)

        layout = self.create_h_layout([self.planning_date_textbox, label])
        settings_layout.addLayout(layout)

        label = self.create_label("תאריך עדכון", center=True)
        self.update_date_textbox = self.create_textbox(callback_text_edited=self._on_change_update_date)

        layout = self.create_h_layout([self.update_date_textbox, label])
        settings_layout.addLayout(layout)

        get_code_btn   = self.create_button(text="הצג קוד", callback_clicked=lambda _: self.get_code_method(), object_name="get_code_button")
        get_code_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        settings_layout.addWidget(get_code_btn)

        # Comments (display only) - takes the remaining height
        settings_layout.addSpacing(12)
        comments_title = self.create_label("הערות", object_name="section_title", center=True)
        settings_layout.addWidget(comments_title)

        self.comments_list = self._create_comments_list()
        settings_layout.addWidget(self.comments_list, 1)

        return settings_layout

    def _create_comments_list(self):
        """
        Read-only list for the comments that come from the LLM JSON.
        Long comments wrap to several lines instead of being cut.
        """
        comments_list = QListWidget()
        comments_list.setObjectName("comments_list")
        comments_list.setLayoutDirection(Qt.LayoutDirection.LeftToRight)   # comments are in English
        comments_list.setWordWrap(True)
        comments_list.setResizeMode(QListView.ResizeMode.Adjust)            # re-wrap when the width changes
        comments_list.setUniformItemSizes(False)
        comments_list.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        comments_list.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        comments_list.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        comments_list.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        comments_list.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        return comments_list

    def _fill_comments(self, comments):
        self.comments_list.clear()

        if not comments:
            item = QListWidgetItem("אין הערות")
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            item.setData(Qt.ItemDataRole.UserRole, "empty")
            self.comments_list.addItem(item)
            return

        for i, comment in enumerate(comments, start=1):
            item = QListWidgetItem(f"{i}. {comment}")
            item.setToolTip(str(comment))
            self.comments_list.addItem(item)

    def _build_root_layout(self, layout_list):
        # ========== Root Layout ========== #
        title = "Authority not found"
        self.title_label = self.create_label(title, object_name="Title", center=True)

        # ========== Content Layout ========== #
        # every side sits inside its own "card" (same order as layout_list)
        cards = [self._wrap_in_card(layout) for layout in layout_list]
        content_layout = self.create_h_layout(cards)

        # Root Layout
        return self.create_v_layout([self.title_label, content_layout])

    def _wrap_in_card(self, layout):
        """
        Put a layout inside a styled widget, so it gets a background, border and rounded corners.
        """
        card = self.create_widget(object_name="settings_card")
        card.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        card.setLayout(layout)
        return card

    # ============================== CRUD ============================== #
    def _add_to_history(self):
        self.push_to_history_method(self.date_textbox.text(), self.programmer_textbox.text())
        self.programmer_textbox.clear()
        self.date_textbox.clear()

    def _on_change_junction_number(self, text):
        self.update_junction_number_method(text)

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
        date = datetime.now().strftime("%d/%m/%Y")
        self.date_textbox.setText(date)

    def _remove_item_from_list(self, item: QListWidgetItem):
        value = item.text()
        date, author = value.split(" - ", 1)
        self.remove_from_history_method(date, author)

    def _on_change_planning_date(self, text):
        self.update_planning_date_method(text)

    def _on_change_update_date(self, text):
        self.update_update_date_method(text)