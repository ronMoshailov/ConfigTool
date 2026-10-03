from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QFrame

from Utilities.style import inter_stage_panel_style
from View.base_view import BaseView


class PhueView(BaseView):
    def __init__(self):
        super().__init__()

        # Controller Methods
        self.add_phue_method                = None
        self.add_transition_method          = None
        self.remove_phue_method             = None
        self.remove_transition_method       = None
        self.update_transition_move_method  = None
        self.update_color_method            = None
        self.update_duration_method         = None
        self.update_phue_len_method         = None

        # Data
        self.table_wrap_list = []

        #
        root_layout = self._create_root_layout()

        # Self
        self.setLayout(root_layout)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setObjectName("root")
        self.setStyleSheet(inter_stage_panel_style)
        self.hide()

    def show_view(self, all_phue, all_images_name_list, all_moves_names):
        self._reset_view()

        self._create_add_phue_layout(all_images_name_list)
        self._create_filter_phue_layout(all_images_name_list)

        # create the tables
        # out_in_images = [(inter_stage.image_out, inter_stage.image_in, inter_stage.length, inter_stage.transitions) for inter_stage in all_phue]
        #
        for phue in all_phue:
            wrap = self._init_table(phue["image_out"], phue["image_in"], phue["length"], phue["transitions"], all_moves_names)
            self.table_wrap_list.append(wrap)
            self.tables_layout.addWidget(wrap)
        self.tables_layout.addStretch()
        self.show()

    # ============================== Layout ============================== #
    def _create_root_layout(self):
        # Layout
        # self._create_add_phue_layout()
        # self._create_filter_phue_layout()

        self.add_phue_layout = self.create_h_layout()
        self.filter_layout = self.create_h_layout()

        self.tables_layout  = self.create_h_layout()

        # Scroll
        self.scroll_area = self.init_scroll(self.tables_layout)

        # Root Layout
        root_layout = self.create_v_layout([self.add_phue_layout, self._create_line(), self.filter_layout, self.scroll_area])

        return root_layout

    def _create_add_phue_layout(self, images:list[str]):
        # move out
        move_out_label          = self.create_label("מופע יושצא")
        move_out_combo_top      = self.create_combo(data=images, disable_wheel_event=True, add_dash=True)
        move_out_layout         = self.create_v_layout([move_out_label, move_out_combo_top])

        # move in
        move_in_label       = self.create_label("מופע נשכנס")
        move_in_combo_top   = self.create_combo(data=images, disable_wheel_event=True, add_dash=True)
        move_in_layout      = self.create_v_layout([move_in_label, move_in_combo_top])

        callback    = lambda: self.add_phue_method(move_out_combo_top.currentText(), move_in_combo_top.currentText())
        btn         = self.create_button("הוסף מעבר", object_name="add_inter_stage_button", callback_clicked=callback)

        self.add_phue_layout.addStretch()
        self.add_phue_layout.addWidget(btn)
        self.add_phue_layout.addLayout(move_in_layout)
        self.add_phue_layout.addLayout(move_out_layout)

    def _create_filter_phue_layout(self, images:list[str]):
        callback = lambda: self._filter(move_out_combo_center.currentText(), move_in_combo_center.currentText())

        # move out
        move_out_label          = self.create_label("מופע יוצא")
        move_out_combo_center   = self.create_combo(data=images, disable_wheel_event=True, callback_text_changed=callback, add_dash=True)
        move_out_layout         = self.create_v_layout([move_out_label, move_out_combo_center])

        # move in
        move_in_label           = self.create_label("מופע נכנס")
        move_in_combo_center    = self.create_combo(data=images, disable_wheel_event=True, callback_text_changed=callback, add_dash=True)
        move_in_layout          = self.create_v_layout([move_in_label, move_in_combo_center])

        #
        self.filter_layout.addStretch()
        self.filter_layout.addLayout(move_in_layout)
        self.filter_layout.addLayout(move_out_layout)

    def _create_line(self):
        line = QFrame()                                     # QFrame
        line.setFrameShape(QFrame.Shape.HLine)              # Horizontal Line
        line.setStyleSheet("background-color: black;")      # Set Style
        line.setFixedHeight(1)                              # Thickness
        return line

    def _create_col_0(self, all_moves_names:list[str], current_move, img_out, img_in):
        callback = lambda value: self.update_transition_move_method(img_out, img_in, current_move, value)
        combo_widget = self.create_combo(data=all_moves_names, add_dash=True, disable_wheel_event=True, set_value=current_move, callback_text_changed=callback)

        return combo_widget

    def _create_col_1(self, img_out, img_in, current_state, move_name):
        color = "🔴" if current_state == "TurnOff" else "🟢"
        # color_widget = self.create_table_item(text=color, editable=False, center=True)
        callback = lambda _: self.update_color_method(img_out, img_in, move_name)
        color_btn = self.create_button(text=color, callback_clicked=callback)
        return color_btn

    def _create_col_3(self, img_out, img_in, move_name, time:str):
        callback = lambda value: self.update_duration_method(img_out, img_in, move_name, value)
        duration_table_widget = self.create_textbox(text=time, callback_text_edited=callback)
        # duration_table_widget.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        # self.update_duration_handler(img_out, img_in, duration_table_widget, transition["move"])

        return duration_table_widget

    def _create_col_4(self, img_out, img_in, move_name):
        callback = lambda _: self.remove_transition_method(img_out, img_in, move_name)
        remove_btn = self.create_button(text="❌", callback_clicked=callback)
        # self.remove_transition_handler(remove_btn, tbl, img_out, img_in)

        return remove_btn

    # ============================== Logic ============================== #
    def _reset_view(self):
        self.clear_widget_from_layout([self.add_phue_layout])
        self.clear_widget_from_layout([self.filter_layout])
        self.clear_widget_from_layout([self.tables_layout])
        self.table_wrap_list.clear()

        # Block Signals
        # self.move_out_combo_top.blockSignals(True)
        # self.move_in_combo_top.blockSignals(True)
        # self.move_out_combo_center.blockSignals(True)
        # self.move_in_combo_center.blockSignals(True)
        #
        # #
        # self.move_out_combo_top.clear()
        # self.move_in_combo_top.clear()
        #
        # self.move_out_combo_center.clear()
        # self.move_in_combo_center.clear()
        #
        # # Active Signals
        # self.move_out_combo_top.blockSignals(False)
        # self.move_in_combo_top.blockSignals(False)
        # self.move_out_combo_center.blockSignals(False)
        # self.move_in_combo_center.blockSignals(False)

        #
        # for table in self.table_wrap_list:
        #     # self.tables_layout.removeWidget(table)  # remove from layout
        #     # table.setParent(None)  # release the child from the father (helps in the child removed before the father now)
        #     table.deleteLater()
        #

    def _filter(self, move_out, move_in):
        for wrap in self.table_wrap_list:
            wrap.hide()

            show_wrap = True
            if move_out != "-" and wrap.img_out != move_out:
                show_wrap = False
            if move_in != "-" and wrap.img_in != move_in:
                show_wrap = False

            if show_wrap:
                wrap.show()


    # ============================== Logic ============================== #
    def _init_table(self, img_out, img_in, length, transitions, all_moves_names):
        """
        This method initialize the widget of the table (title, table with values and signals)
        """
        container   = self.create_widget(object_name="Wrap")  # container
        title       = self.create_label(f"{img_out} → {img_in}", "title", center=True)
        tbl         = self.create_table(row_count=len(transitions), column_count=4, parent=container, focus=False, vertical_header=False, stretch_horizontal_header=True, choosing=False, horizontal_header=["Move", "State", "Duration", "Remove"])

        for row, transition in enumerate(transitions):
            # col 1
            combo_widget = self._create_col_0(all_moves_names, transition["move"], img_out, img_in)
            tbl.setCellWidget(row, 0, combo_widget)

            # col 2
            color_widget = self._create_col_1(img_out, img_in, str(transition["state"]), transition["move"])
            # tbl.setItem(row, 1, color_widget)
            tbl.setCellWidget(row, 1, color_widget)

            # col 3
            duration_table_widget = self._create_col_3(img_out, img_in, transition["move"], str(transition["duration"]))
            tbl.setCellWidget(row, 2, duration_table_widget)

            # col 4
            remove_btn = self._create_col_4(img_out, img_in, transition["move"])
            tbl.setCellWidget(row, 3, remove_btn)

        length_layout = self._create_update_phue_len_layout(img_out, img_in, length)
        btn_layout = self._create_button_layout(img_out, img_in)

        # set layout
        column_layout = self.create_v_layout([title, tbl, 10, length_layout, btn_layout])
        container.setLayout(column_layout)

        container.img_out   = img_out
        container.img_in    = img_in

        return container

    def _create_update_phue_len_layout(self, img_out, img_in, length):
        len_label   = self.create_label(f"אורך מעבר")
        callback    = lambda value, image_out=img_out, image_in=img_in: self.update_phue_len_method(image_out, image_in, value)
        len_textbox = self.create_textbox(text=str(length), placeholder="אורך מעבר", callback_text_edited=callback)

        length_layout = self.create_h_layout([len_textbox, len_label])

        return length_layout

    def _create_button_layout(self, img_out, img_in):
        callback        = lambda _, image_out=img_out, image_in=img_in: self.add_transition_method(image_out, image_in)
        add_action_btn  = self.create_button(text="הוסף פעולה", object_name="add_action_button", callback_clicked=callback)

        callback        = lambda _, image_out=img_out, image_in=img_in: self.remove_phue_method(image_out, image_in)
        remove_btn      = self.create_button(text="מחק מעבר", object_name="remove_button", callback_clicked=callback)

        btn_layout      = self.create_h_layout([add_action_btn, remove_btn])

        return btn_layout
