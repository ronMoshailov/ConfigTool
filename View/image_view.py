import Utilities

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QCheckBox, QAbstractItemView, QSizePolicy

from View.base_view import BaseView


class ImageView(BaseView):
    MOVE_NAME_WIDTH = 70
    CHECKBOX_WIDTH = 70

    def __init__(self):
        super().__init__()

        # Set Controller Methods
        self.add_image_method               = None #
        self.remove_image_method            = None
        self.update_stop_point_method       = None #
        self.update_skeleton_method         = None #
        self.update_image_number_method     = None
        self.update_move_assignment_method  = None

        # Data
        self.table_dict = {}

        # Create Root
        root_layout = self._create_root()

        # =============== Self =============== #
        self.setLayout(root_layout)
        self.setStyleSheet(Utilities.style.image_panel_style)
        self.hide()

    def show_view(self, all_images, all_moves_names):
        self._clear_view()                      # clear view
        for i in range(len(all_images)):
            self._create_image_column(all_images[i], all_moves_names)
        self.scroll_layout.addStretch(1)
        self.show()                                                         # show panel


    # ============================== Layout ============================== #
    def _create_root(self):
        """
        This method creates the root widget.
        """
        # Up
        self.scroll_layout = self.create_h_layout(remove_margin=True)   # Scroll
        self.scroll_layout.setSpacing(16)                               # Scroll
        self.scroll_area = self.init_scroll(self.scroll_layout)         # QScrollArea

        # Down
        self.edit_add = self.create_textbox(placeholder="שם התמונה", center=True, width=300)    # QLineEdit
        self.btn_add = self._create_add_btn()                                                   # Add Button
        self.btn_layout = self.create_h_layout(["s", self.edit_add, self.btn_add])              # Button Layout

        # Root Layout
        root_layout = self.create_v_layout([self.scroll_area, self.btn_layout])

        return root_layout

    def _create_sp_layout(self, image_name:str, image_sp:int):
        callback = lambda text, name=image_name: self.update_stop_point_method(name, text)
        textbox_sp = self.create_textbox(text=str(image_sp), callback_text_edited=callback, width=120)
        label = self.create_label("נקודת החלטה")

        return self.create_h_layout([textbox_sp, label])

    def _create_skeleton_layout(self, image_name, skeleton):
        callback = lambda value, m=image_name: self.update_skeleton_method(m, value)
        textbox_skeleton = self.create_textbox(text=str(skeleton), callback_text_edited=callback, width=150)
        label = self.create_label("שלד")

        return self.create_h_layout([textbox_skeleton, label])

    def _create_image_num_layout(self, image_name, image_num):
        callback = lambda value, m=image_name: self.update_image_number_method(m, value)
        textbox_image_number = self.create_textbox(text=str(image_num), callback_text_edited=callback, width=120)
        label = self.create_label("מספר תמונה")

        return self.create_h_layout([textbox_image_number, label])

    def _create_remove_btn(self, image_name):
        callback = lambda _, img=image_name: self.remove_image_method(img)
        remove_button   = self.create_button("מחק", callback_clicked=callback , object_name="remove_button")

        return remove_button

    def _create_container(self):
        wrap = self.create_widget(object_name="column_wrap")
        wrap.setFixedWidth(self.MOVE_NAME_WIDTH + self.CHECKBOX_WIDTH + 80)

        return wrap

    def _create_add_btn(self):
        callback = lambda :self.add_image_method(self.edit_add.text())
        btn = self.create_button("הוסף", callback_clicked=callback, object_name="add_button")
        btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        btn.setFixedWidth(400)

        return btn

    def _clear_view(self):
        self.clear_widget_from_layout([self.scroll_layout])
        self.table_dict.clear()

    def _create_image_column(self, image, all_moves_names):
        # Data

        img_name = image["name"]
        img_num = image["number"]
        img_sk = image["skeleton"]
        img_sp = image["sp"]
        img_moves = image["moves"]


        #
        container       = self._create_container()
        title           = self.create_label(f"{img_name}({img_num})", object_name="title", center=True)
        table           = self._init_table(img_name, all_moves_names)
        sp_layout       = self._create_sp_layout(img_name, img_sp)
        sk_layout       = self._create_skeleton_layout(img_name, img_sk)
        img_num_layout  = self._create_image_num_layout(img_name, img_num)
        remove_button   = self._create_remove_btn(img_name)

        container_layout = self.create_v_layout([title, table, sp_layout, sk_layout, img_num_layout, remove_button])
        container.setLayout(container_layout)

        #
        self._fill_table(table, img_moves)
        self.table_dict[img_name] = table
        self.scroll_layout.addWidget(container)

    def _create_table(self):
        tbl = self.create_table(row_count=0, column_count=2, even_row_color=True, vertical_header=False, stretch_horizontal_header=True)
        tbl.setObjectName("tbl")
        tbl.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        tbl.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        tbl.setHorizontalHeaderLabels(["מופע", "קיים"])
        tbl.setColumnWidth(0, self.MOVE_NAME_WIDTH)
        tbl.setColumnWidth(1, self.CHECKBOX_WIDTH)
        tbl.verticalHeader().setMinimumSectionSize(40)                               # Set minimum size
        return tbl

    def _init_table(self, image_name, all_moves_names):
        """
        Create table and config the table.

        :return: QTableWidget
        """
        tbl = self._create_table()

        # build move rows in table
        for row_num, move_name in enumerate (all_moves_names):
            self.add_row_to_table(tbl)

            # col 0 (label)
            font    = self.create_font(family="Arial", size=16)
            label   = self.create_label(move_name, center=True, font=font)
            tbl.setCellWidget(row_num, 0, label)

            # col 1 (checkbox)
            callback = lambda _, img=image_name, m=move_name: self.update_move_assignment_method(img, m)
            check_box = self.create_checkbox(is_checked=False, callback_state_changed=callback, object_name="checkbox_comment")
            container = self.create_widget()
            self.create_h_layout(["s", check_box, "s"], parent=container, remove_margin=True)
            tbl.setCellWidget(row_num, 1, container)

        return tbl

    # ============================== Logic ============================== #
    def _fill_table(self, table, all_moves_names):
        """
        This method fill the table with all moves and values.

        :param table: The table to be filled
        :param all_moves: All moves that belong to the image(table)
        :return: None
        """
        row_num = table.rowCount()

        for i in range (row_num):
            table_move_name = table.cellWidget(i, 0).text()
            checkbox = table.cellWidget(i, 1).findChild(QCheckBox)

            for move_name in all_moves_names:
                if move_name == table_move_name:
                    checkbox.blockSignals(True)
                    checkbox.setChecked(True)
                    checkbox.blockSignals(False)




