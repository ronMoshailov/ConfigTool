from PyQt6.QtCore import Qt

from Modules.Constants.enums import TransitionState
from Modules.Constants.style import inter_stage_panel_style
from View.base_view import BaseView


class PhueView(BaseView):
    def __init__(self):
        super().__init__()
        # Field
        self.table_wrap_list = []

        # Controller Methods - Phue
        self.add_phue_method                = None
        self.update_phue_len_method         = None
        self.remove_phue_method             = None
        self.show_flow_method               = None
        self.export_method                  = None

        # Controller Methods - Transition
        self.add_transition_method          = None
        self.remove_transition_method       = None
        self.update_transition_move_method  = None
        self.update_color_method            = None
        self.update_duration_method         = None

        # Self
        self.setLayout(self._create_root_layout())
        self.setObjectName("root")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)  # needed for #root background/border
        self.setStyleSheet(inter_stage_panel_style)
        self.hide()

    def show_view(self, all_phue, all_images_name_list, all_moves_names):
        self._reset_view()

        self._create_btn_flow()
        self._create_add_phue_layout(all_images_name_list)
        self._create_filter_phue_layout(all_images_name_list)

        # create the tables
        for phue in all_phue:
            container = self._create_container(phue["image_out"], phue["image_in"], phue["length"], phue["transitions"], all_moves_names)
            self.table_wrap_list.append(container)
            self.tables_layout.addWidget(container)
        self.tables_layout.addStretch()
        self.show()

    # ============================== Layout ============================== #
    def _create_root_layout(self):
        """
        Create the root layout of the view

        Up   (toolbar, right to left):  [הוספת מעבר] [סינון] ........ [תרשים זרימה]
        Down (scroll):                  one card for every phue
        """
        # Up - every group is a card with a title; the content is rebuilt in show_view
        self.add_phue_layout    = self.create_h_layout()
        self.filter_layout      = self.create_h_layout()
        self.flow_layout        = self.create_v_layout()

        add_card        = self._create_top_card("הוספת מעבר", self.add_phue_layout)
        filter_card     = self._create_top_card("סינון", self.filter_layout)

        self.up_layout  = self.create_h_layout([self.flow_layout, "s", filter_card, add_card])

        # Down
        self.tables_layout  = self.create_h_layout()
        self.scroll_area    = self.init_scroll(self.tables_layout)

        # Root Layout
        root_layout = self.create_v_layout([self.up_layout, self.scroll_area])

        return root_layout

    def _create_top_card(self, title_text: str, content_layout):
        """
        Card for the toolbar: title on top, content_layout below it.
        """
        card = self.create_widget(object_name="top_card")
        card.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        title = self.create_label(title_text, object_name="card_title", center=True)
        self.create_v_layout([title, content_layout], parent=card)

        return card

    def _create_add_phue_layout(self, images: list[str]):
        """
        Create the layout that handle the adding phue

        :param images: List of possible names of images
        """
        # Move out
        move_out_label          = self.create_label("מופע יוצא", object_name="field_label")
        move_out_combo_top      = self.create_combo(data=images, disable_wheel_event=True, add_dash=True)
        move_out_layout         = self.create_v_layout([move_out_label, move_out_combo_top])

        # Move in
        move_in_label       = self.create_label("מופע נכנס", object_name="field_label")
        move_in_combo_top   = self.create_combo(data=images, disable_wheel_event=True, add_dash=True)
        move_in_layout      = self.create_v_layout([move_in_label, move_in_combo_top])

        # Add button
        callback    = lambda _=None: self.add_phue_method(move_out_combo_top.currentText(), move_in_combo_top.currentText())
        btn         = self.create_button("הוסף מעבר", object_name="add_inter_stage_button", callback_clicked=callback)

        # Create the layout (right to left: out -> in -> button)
        self.add_phue_layout.addWidget(btn, alignment=Qt.AlignmentFlag.AlignBottom)
        self.add_phue_layout.addLayout(move_in_layout)
        self.add_phue_layout.addLayout(move_out_layout)

    def _create_btn_flow(self):
        callback = lambda _: self.show_flow_method()

        btn = self.create_button(text="תרשים זרימה", callback_clicked=callback, object_name="flow_button")
        self.flow_layout.addWidget(btn)

        callback = lambda _: self.export_method()

        btn = self.create_button(text="יצא", callback_clicked=callback, object_name="flow_button")
        self.flow_layout.addWidget(btn)

    def _create_filter_phue_layout(self, images: list[str]):
        """
        Create the layout that handle filter phues

        :param images: List of possible names of images
        """
        callback = lambda _=None: self._filter(move_out_combo_center.currentText(), move_in_combo_center.currentText())

        # Move out
        move_out_label          = self.create_label("מופע יוצא", object_name="field_label")
        move_out_combo_center   = self.create_combo(data=images, disable_wheel_event=True, callback_text_changed=callback, add_dash=True)
        move_out_layout         = self.create_v_layout([move_out_label, move_out_combo_center])

        # Move in
        move_in_label           = self.create_label("מופע נכנס", object_name="field_label")
        move_in_combo_center    = self.create_combo(data=images, disable_wheel_event=True, callback_text_changed=callback, add_dash=True)
        move_in_layout          = self.create_v_layout([move_in_label, move_in_combo_center])

        # Create the layout (right to left: out -> in)
        self.filter_layout.addLayout(move_in_layout)
        self.filter_layout.addLayout(move_out_layout)

    def _create_update_phue_len_layout(self, img_out, img_in, length):
        """
        Create the layout that handle the update of the length of the phue
        """
        len_label   = self.create_label("אורך מעבר", object_name="field_label")
        callback    = lambda value, image_out=img_out, image_in=img_in: self.update_phue_len_method(image_out, image_in, value)
        len_textbox = self.create_textbox(text=str(length), placeholder="אורך מעבר", callback_text_edited=callback)

        length_layout = self.create_h_layout([len_textbox, len_label])

        return length_layout

    def _create_button_layout(self, img_out, img_in):
        """
        Create the layout that handle the adding transition/removing phue
        """
        callback        = lambda _, image_out=img_out, image_in=img_in: self.add_transition_method(image_out, image_in)
        add_action_btn  = self.create_button(text="הוסף פעולה", object_name="add_action_button", callback_clicked=callback)

        callback        = lambda _, image_out=img_out, image_in=img_in: self.remove_phue_method(image_out, image_in)
        remove_btn      = self.create_button(text="מחק מעבר", object_name="remove_button", callback_clicked=callback)

        btn_layout      = self.create_h_layout([add_action_btn, remove_btn])

        return btn_layout

    def _create_col_0(self, img_out, img_in, tbl, row, current_move, all_moves_names: list[str]):
        """
        Create the combo of first column (transition name)
        """
        callback = lambda value: self.update_transition_move_method(img_out, img_in, current_move, value)
        combo_widget = self.create_combo(data=all_moves_names, add_dash=True, disable_wheel_event=True, set_value=current_move, callback_text_changed=callback)
        tbl.setCellWidget(row, 0, combo_widget)

    def _create_col_1(self, img_out, img_in, tbl, row, move_name, current_state):
        """
        Create the button of second column (color)
        """
        color = "🔴" if current_state == TransitionState.OFF else "🟢"
        callback = lambda _: self.update_color_method(img_out, img_in, move_name)
        color_btn = self.create_button(text=color, callback_clicked=callback, object_name="cell_button")
        tbl.setCellWidget(row, 1, color_btn)

    def _create_col_2(self, img_out, img_in, tbl, row, move_name, time: str):
        """
        Create the textbox of third column (transition length)
        """
        callback = lambda value: self.update_duration_method(img_out, img_in, move_name, value)
        duration_table_widget = self.create_textbox(text=time, callback_text_edited=callback, int_validator=True)
        tbl.setCellWidget(row, 2, duration_table_widget)

    def _create_col_3(self, img_out, img_in, tbl, row, move_name):
        """
        Create the button of forth column (remove transition)
        """
        callback = lambda _: self.remove_transition_method(img_out, img_in, move_name)
        remove_btn = self.create_button(text="✕", callback_clicked=callback, object_name="cell_remove_button")
        tbl.setCellWidget(row, 3, remove_btn)

    def _create_container(self, img_out, img_in, length, transitions, all_moves_names):
        """
        Initialize the widget of the table (title, table with values and signals)
        """
        container   = self.create_widget(object_name="Wrap")  # container
        container.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        tbl         = self._create_table(img_out, img_in, transitions, all_moves_names, container)
        title       = self.create_label(f"{img_out} → {img_in}", "title", center=True)

        length_layout   = self._create_update_phue_len_layout(img_out, img_in, length)
        btn_layout      = self._create_button_layout(img_out, img_in)

        # set layout
        column_layout = self.create_v_layout([title, tbl, 10, length_layout, btn_layout])
        container.setLayout(column_layout)

        container.img_out   = img_out
        container.img_in    = img_in

        return container

    def _create_table(self, img_out, img_in, transitions, all_moves_names, container):
        """
        Create and configure the table of the transition of the phue
        Fill with values
        """
        tbl = self.create_table(row_count=len(transitions), column_count=4, parent=container, focus=False, vertical_header=False, stretch_horizontal_header=True, choosing=False, horizontal_header=["Move", "State", "Duration", "Remove"])
        tbl.setObjectName("phue_table")

        for row, transition in enumerate(transitions):
            self._create_col_0(img_out, img_in, tbl, row, transition["move"], all_moves_names)
            self._create_col_1(img_out, img_in, tbl, row, transition["move"], transition["state"])
            self._create_col_2(img_out, img_in, tbl, row, transition["move"], str(transition["duration"]))
            self._create_col_3(img_out, img_in, tbl, row, transition["move"])
        return tbl

    # ============================== Logic ============================== #
    def _reset_view(self):
        self.clear_widget_from_layout([self.add_phue_layout])
        self.clear_widget_from_layout([self.filter_layout])
        self.clear_widget_from_layout([self.flow_layout])
        self.clear_widget_from_layout([self.tables_layout])
        self.table_wrap_list.clear()

    def _filter(self, image_out, image_in):
        """
        Filter the phue depend on the given images names
        """
        for wrap in self.table_wrap_list:
            wrap.hide()

            show_wrap = True
            if image_out != "-" and wrap.img_out != image_out:
                show_wrap = False
            if image_in != "-" and wrap.img_in != image_in:
                show_wrap = False

            if show_wrap:
                wrap.show()