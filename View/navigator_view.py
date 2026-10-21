from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget

from Utilities.special import set_property
from Utilities.enums import Authority
from Utilities.style import navigator_panel_style
from View.base_view import BaseView


class NavigatorView(BaseView):
    def __init__(self):
        super().__init__()
        # =============== Methods =============== #
        self.show_view_method           = None
        self.write_to_code_method       = None
        self.start_new_project_method   = None
        self.read_json_method           = None
        self.close_project_method       = None
        self.print_all_method           = None

        # =============== QPushButton =============== #
        self.buttons_list   = self._initialize_buttons()

        save_btn            = self.create_button(text="💾 עדכן קוד 💾"   , callback_clicked=lambda: self.write_to_code_method()     , property_name="navigator_button")                  # 13
        new_project_btn     = self.create_button(text="🗽 פרויקט חדש 🗽" , callback_clicked=lambda: self.start_new_project_method() , property_name="navigator_button")     # 13
        read_json_btn       = self.create_button(text="🗽 קיראה מ-JSON 🗽" , callback_clicked=lambda: self.read_json_method() , property_name="navigator_button")     # 13
        close_project_btn   = self.create_button(text="🔐 סגור פרויקט 🔐", callback_clicked=lambda: self.close_project_method()     , property_name="navigator_button")     # 13

        # =============== Authority Combo =============== #
        # combo_data              = [(a.value, a) for a in Authority]
        self.authority_combo    = self.create_combo()
        for a in Authority:
            self.authority_combo.addItem(a.value, a)

        # =============== List =============== #
        self.documentation_list = self.create_list()
        self.documentation_list.addItem("Not used")

        # =============== Set Layout =============== #
        buttons_layout = self.create_v_layout()
        for idx, btn in enumerate (self.buttons_list):
            buttons_layout.addWidget(btn)
            if idx == 1:
                buttons_layout.addSpacing(20)
        buttons_layout.addWidget(self.authority_combo)
        # buttons_layout.addStretch()
        buttons_layout.addWidget(self.documentation_list)
        buttons_layout.addWidget(close_project_btn)
        buttons_layout.addWidget(read_json_btn)
        buttons_layout.addWidget(new_project_btn)
        buttons_layout.addWidget(save_btn)

    #     # =============== Grid QWidget =============== #
        self.container = QWidget()
        self.container.setLayout(buttons_layout)
        self.container.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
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
        self.setObjectName("root_panel")
        self.setStyleSheet(navigator_panel_style)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
    #
    def _initialize_buttons(self):
        # =============== create buttons =============== #
        set_paths_btn           = self.create_button("👨🏻‍🦯‍➡️הגדר נתיב🧑🏻‍🦯", object_name="MainButton")     # 0
        settings_btn            = self.create_button("⚙️ הגדרות ⚙️", object_name="MainButton")      # 1
        move_panel_btn          = self.create_button("🚦 מופעים 🚦")                                     # 2
        matrix_panel_btn        = self.create_button("🔢 מטריצה 🔢")                                     # 4
        sk24_panel_btn          = self.create_button("🧑‍💻   SK24   👩‍💻")                                   # 5
        io24_panel_btn          = self.create_button("🔌   IO24   🔌")                                   # 6
        io64_panel_btn          = self.create_button("⚡   IO64   ⚡")                                     # 6
        detector_panel_btn      = self.create_button("👩🏻‍🔧  גלאים  👨🏻‍🔧")                                    # 7
        schedule_panel_btn      = self.create_button("🕛    לו\"ז    🕛")                                # 8
        image_panel_btn         = self.create_button("🖼️ תמונות 🖼️")                                     # 9
        inter_stage_panel_btn   = self.create_button("➡️ מעברים ➡️")                                     # 11
        display_all_btn         = self.create_button("🖨️ הדפס הכל 🖨️")                                   # 12
        parameters_panel_btn    = self.create_button("📐פרמטרים📐")                                      # 13

    #
    #     # =============== create button list =============== #
        buttons = [
            set_paths_btn,           #  0
            settings_btn,            #  1
            move_panel_btn,          #  2
            matrix_panel_btn,        #  3
            sk24_panel_btn,          #  4
            io24_panel_btn,          #  5
            io64_panel_btn,          #  6
            detector_panel_btn,      #  7
            schedule_panel_btn,      #  8
            image_panel_btn,         #  9
            inter_stage_panel_btn,   # 10
            parameters_panel_btn,    # 11
            display_all_btn,       # 12
        ]

    #     # =============== connect listener =============== #
        buttons[ 0].clicked.connect(lambda: self.show_view_method("init"))
        buttons[ 1].clicked.connect(lambda: self.show_view_method("settings"))
        buttons[ 2].clicked.connect(lambda: self.show_view_method("move"))
        buttons[ 3].clicked.connect(lambda: self.show_view_method("matrix"))
        buttons[ 4].clicked.connect(lambda: self.show_view_method("sk"))
        buttons[ 5].clicked.connect(lambda: self.show_view_method("io24"))
        buttons[ 6].clicked.connect(lambda: self.show_view_method("io64"))
        buttons[ 7].clicked.connect(lambda: self.show_view_method("detector"))
        buttons[ 8].clicked.connect(lambda: self.show_view_method("schedule"))
        buttons[ 9].clicked.connect(lambda: self.show_view_method("image"))
        buttons[10].clicked.connect(lambda: self.show_view_method("phue"))
        # buttons[11].clicked.connect(lambda: self.show_view_method("parameters_ta"))
        buttons[12].clicked.connect(lambda: self.print_all_method())
    #
    #     # =============== special methods =============== #
        set_property("class", "navigator_button", buttons)
    #
        return buttons

    # def add_documentation(self, text):
    #     self.documentation_list.addItem(text)
