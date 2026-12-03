from PyQt6.QtWidgets import QWidget

from Modules.Constants.enums import Authority, Entity
from Modules.Constants.style import navigator_panel_style
from Modules.Constants.variables import Var
from View.base_view import BaseView


class NavigatorView(BaseView):
    def __init__(self):
        super().__init__()
        # Controller Methods
        self.show_view_method           = None
        self.write_to_code_method       = None
        self.start_new_project_method   = None
        self.read_json_method           = None
        self.close_project_method       = None
        self.print_all_method           = None
        self.parser_xml_method           = None

        # Layout
        init_buttons_layout = self._initialize_app_buttons()
        view_buttons_layout = self._initialize_buttons()
        close_buttons_layout = self._close_app_buttons()

        # Authority Combo
        self.authority_combo    = self.create_combo()
        for a in Authority:
            self.authority_combo.addItem(a.value, a)


    #     # =============== Grid QWidget =============== #
        self.container = QWidget()
        self.container.setLayout(self.create_v_layout([init_buttons_layout, self.authority_combo, view_buttons_layout, close_buttons_layout]))
        self.container.setObjectName("btn_container")
    #
    #     # =============== Root Layout =============== #
        root_layout = self.create_v_layout()
        root_layout.addWidget(self.container)
    #
    #     # =============== Self =============== #
        self.setLayout(root_layout)
    #
    #     # =============== Style =============== #
        self.setFixedWidth(300)
        self.setObjectName("root_navigator")
        self.setStyleSheet(navigator_panel_style)
#

    def _close_app_buttons(self):
        save_btn            = self.create_button(text="💾 עדכן קוד 💾"    , callback_clicked=lambda _: self.write_to_code_method()     , property_name="nav_button")
        close_project_btn   = self.create_button(text="🔐 סגור פרויקט 🔐" , callback_clicked=lambda _: self.close_project_method()     , property_name="nav_button")
        save_btn.setProperty("button_type", "end_button")
        close_project_btn.setProperty("button_type", "end_button")

        buttons_layout = self.create_v_layout()
        # buttons_layout.addStretch(4)

        buttons_layout.addWidget(close_project_btn)
        buttons_layout.addWidget(save_btn)

        return buttons_layout

    def _initialize_app_buttons(self):
        new_project_btn = self.create_button(text="🗽 פרויקט חדש 🗽"   , callback_clicked=lambda _: self.start_new_project_method()  , property_name="nav_button")
        read_json_btn = self.create_button(  text="🗽 קיראה מ-JSON 🗽" , callback_clicked=lambda _: self.read_json_method()          , property_name="nav_button")
        set_paths_btn = self.create_button(  text="👨🏻‍🦯‍➡️הגדר נתיב🧑🏻‍🦯" , callback_clicked=lambda _: self.show_view_method("init")    , property_name="nav_button")
        xml_parser_btn = self.create_button(  text="📊️ XML קריאה מקובץ 📊️" , callback_clicked=lambda _: self.parser_xml_method()    , property_name="nav_button")
        new_project_btn.setProperty("button_type", "init_button")
        read_json_btn.setProperty("button_type", "init_button")
        set_paths_btn.setProperty("button_type", "init_button")
        xml_parser_btn.setProperty("button_type", "init_button")

        layout = self.create_v_layout()
        layout.addWidget(new_project_btn)
        layout.addWidget(read_json_btn)
        layout.addWidget(set_paths_btn)
        layout.addWidget(xml_parser_btn)
        # layout.addStretch(1)
        layout.addSpacing(10)

        return layout

    def _initialize_buttons(self):
        buttons_layout = self.create_v_layout()
        buttons_layout.addStretch()
        # buttons_layout.addSpacing(20)

        callback = lambda _: self.show_view_method(Entity.SETTINGS)
        settings_btn = self.create_button("⚙️ הגדרות ⚙️", object_name="MainButton", callback_clicked=callback, property_name="nav_button")
        settings_btn.setProperty("button_type", "view_button")
        buttons_layout.addWidget(settings_btn)

        callback = lambda _: self.show_view_method(Entity.SIGNAL_GROUP)
        move_panel_btn          = self.create_button("🚦 מופעים 🚦", callback_clicked=callback, property_name="nav_button")                                     # 2
        move_panel_btn.setProperty("button_type", "view_button")
        buttons_layout.addWidget(move_panel_btn)

        callback = lambda _: self.show_view_method(Entity.MATRIX)
        matrix_panel_btn        = self.create_button("🔢 מטריצה 🔢", callback_clicked=callback, property_name="nav_button")                                     # 4
        buttons_layout.addWidget(matrix_panel_btn)
        matrix_panel_btn.setProperty("button_type", "view_button")

        callback = lambda _: self.show_view_method(Entity.SK)
        sk24_panel_btn          = self.create_button("🧑‍💻   SK24   👩‍💻", callback_clicked=callback, property_name="nav_button")                                   # 5
        buttons_layout.addWidget(sk24_panel_btn)
        sk24_panel_btn.setProperty("button_type", "view_button")

        callback = lambda _: self.show_view_method(Entity.IO24)
        io24_panel_btn          = self.create_button("🔌   IO24   🔌", callback_clicked=callback, property_name="nav_button")                                   # 6
        buttons_layout.addWidget(io24_panel_btn)
        io24_panel_btn.setProperty("button_type", "view_button")

        callback = lambda _: self.show_view_method(Entity.IO64)
        io64_panel_btn          = self.create_button("⚡   IO64   ⚡", callback_clicked=callback, property_name="nav_button")                                     # 6
        buttons_layout.addWidget(io64_panel_btn)
        io64_panel_btn.setProperty("button_type", "view_button")

        callback = lambda _: self.show_view_method(Entity.DETECTOR)
        detector_panel_btn      = self.create_button("👩🏻‍🔧  גלאים  👨🏻‍🔧", callback_clicked=callback, property_name="nav_button")                                    # 7
        buttons_layout.addWidget(detector_panel_btn)
        detector_panel_btn.setProperty("button_type", "view_button")

        callback = lambda _: self.show_view_method(Entity.SCHEDULE)
        schedule_panel_btn      = self.create_button("🕛    לו\"ז    🕛", callback_clicked=callback, property_name="nav_button")                                # 8
        buttons_layout.addWidget(schedule_panel_btn)
        schedule_panel_btn.setProperty("button_type", "view_button")

        callback = lambda _: self.show_view_method(Entity.IMAGE)
        image_panel_btn         = self.create_button("🖼️ תמונות 🖼️", callback_clicked=callback, property_name="nav_button")                                     # 9
        buttons_layout.addWidget(image_panel_btn)
        image_panel_btn.setProperty("button_type", "view_button")

        callback = lambda _: self.show_view_method(Entity.PHUE)
        inter_stage_panel_btn   = self.create_button("➡️ מעברים ➡️", callback_clicked=callback, property_name="nav_button")                                     # 11
        buttons_layout.addWidget(inter_stage_panel_btn)
        inter_stage_panel_btn.setProperty("button_type", "view_button")

        # callback = lambda _: self.print_all_method()
        # display_all_btn         = self.create_button("🖨️ הדפס הכל 🖨️", callback_clicked=callback, property_name="nav_button")                                   # 12
        # buttons_layout.addWidget(display_all_btn)
        # display_all_btn.setProperty("button_type", "view_button")

        parameters_panel_btn    = self.create_button("📐פרמטרים📐", callback_clicked=self.get_param_argument, property_name="nav_button")                                      # 13
        buttons_layout.addWidget(parameters_panel_btn)
        parameters_panel_btn.setProperty("button_type", "view_button")
        buttons_layout.addStretch()
        # buttons_layout.addSpacing(20)

        return buttons_layout

    def get_param_argument(self):
        if Var.AUTHORITY == Authority.TEL_AVIV:
            print("TA parameters")
        elif Var.AUTHORITY == Authority.JERUSALEM:
            self.show_view_method(Entity.PARAM_JERUSALEM)
            print("JERUSALEM parameters")
        elif Var.AUTHORITY == Authority.NTA:
            self.show_view_method(Entity.PARAM_NTA)
            print("NTA parameters")
        elif Var.AUTHORITY == Authority.NETIVEI_ISRAEL_FALCON:
            print("MAATZ parameters")
        else:
            print("No authority")
    # def add_documentation(self, text):
    #     self.documentation_list.addItem(text)

