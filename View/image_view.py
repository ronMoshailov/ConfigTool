from sympy.abc import lamda

import Utilities

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QCheckBox, QAbstractItemView, QTableWidget, QHeaderView, QSizePolicy

from View.base_view import BaseView


class ImageView(BaseView):
    MOVE_NAME_WIDTH = 70
    CHECKBOX_WIDTH = 70

    def __init__(self):
        super().__init__()

        # Set Controller Methods
        self.add_image_method               = None
        self.remove_image_method            = None
        self.update_stop_point_method       = None
        self.update_skeleton_method         = None
        self.update_image_number_method     = None
        self.update_move_assignment_method  = None

        # Data
        self.table_dict = {}

        # Create Root
        self._create_root()

        # =============== Self =============== #
        self.setLayout(self.root_layout)
        self.setStyleSheet(Utilities.style.image_panel_style)
        self.hide()



























    def show_view(self, all_images, all_moves_names):
        # clear view
        self.clear_widget_from_layout([self.scroll_layout])
        self.table_dict.clear()

        # widget that holds title and table
        image_count = len(all_images)

        for i in range(image_count):
            wrap = self._create_wrap(all_images[i], all_moves_names)
            self.scroll_layout.addWidget(wrap)
        self.scroll_layout.addStretch(1)
        self.show()                                                         # show panel

    # ============================== Layout ============================== #
    def _create_root(self):
        # Scroll
        self.scroll_layout = self.create_h_layout(remove_margin=True, )
        self.scroll_layout.setSpacing(16)

        # QScrollArea
        self.scroll_area = self.init_scroll(self.scroll_layout)

        # QLineEdit
        self.edit_add = self.create_textbox(placeholder="שם התמונה", center=True, width=300)

        # Add Button
        self.btn_add = self.create_button("הוסף", callback_clicked=lambda :self.add_image_method(self.edit_add.text(), object_name="add_button"))
        # self.handle_add_image(self.btn_add)

        self.btn_add.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.btn_add.setFixedWidth(400)

        # ===============  =============== #

        # Button Layout
        self.btn_layout = self.create_h_layout(["s", self.edit_add, self.btn_add])

        # =============== Root Layout =============== #
        self.root_layout = self.create_v_layout([self.scroll_area, self.btn_layout])

    def _create_wrap(self, image, all_moves_names):
        # warp
        wrap = self.create_widget()
        wrap.setObjectName("column_wrap")
        wrap.setFixedWidth(self.MOVE_NAME_WIDTH + self.CHECKBOX_WIDTH + 30)

        # title
        title = self.create_label(f"{image.image_name}({image.image_num})", object_name="title", center=True)

        wrap.title = image.image_name

        # table
        table = self._init_table(image.image_name, all_moves_names)

        self._fill_table(table, image.move_names_list)

        # # button
        remove_button = self.create_button("מחק", lambda _, w=wrap: self.remove_image_method(w.title), object_name="remove_button")

        # skeleton
        callback = lambda value, m=image.image_name: self.update_skeleton_method(m, value)
        textbox_skeleton = self.create_textbox(text=str(image.skeleton), callback_text_edited=callback)

        label = self.create_label("שלד")

        skeleton_layout = self.create_h_layout([textbox_skeleton, label])

        # image number
        callback = lambda value, m=image.image_name: self.update_image_number_method(m, value)
        textbox_image_number = self.create_textbox(text=str(image.image_num), callback_text_edited=callback)

        label = self.create_label("מספר תמונה")

        skeleton_image_number = self.create_h_layout([textbox_image_number, label])

        # sp
        callback = lambda text, name=image.image_name: self.update_stop_point_method(name, text)
        textbox_sp = self.create_textbox(text=str(image.sp), callback_text_edited=callback)

        label = self.create_label("נקודת החלטה")

        sp_layout = self.create_h_layout([textbox_sp, label])

        # add to wrap
        wrap_layout = self.create_v_layout([title, table, sp_layout, skeleton_layout, skeleton_image_number, remove_button])

        wrap.setLayout(wrap_layout)
        # attribute
        table.skeleton_textbox = textbox_skeleton
        table.image_number = textbox_image_number

        self.table_dict[image.image_name] = table
        return wrap

    def _create_table(self):
        tbl = QTableWidget(0, 2)
        tbl.setObjectName("tbl")
        tbl.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        tbl.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        tbl.verticalHeader().setVisible(False)
        tbl.setHorizontalHeaderLabels(["מופע", "קיים"])
        tbl.setColumnWidth(0, self.MOVE_NAME_WIDTH)
        tbl.setColumnWidth(1, self.CHECKBOX_WIDTH)
        tbl.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)    # Stretch the horizontal header
        tbl.verticalHeader().setMinimumSectionSize(40)                               # Set minimum size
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

    def _init_table(self, image_name, all_moves_names):
        """
        Create table and config the table.

        :return: QTableWidget
        """
        tbl = self._create_table()

        # build move rows in table
        for move_name in all_moves_names:
            row_num = tbl.rowCount()
            tbl.insertRow(row_num)

            font = self.create_font(family="Arial", size=16)
            label = self.create_label(move_name, center=True, font=font)

            tbl.setCellWidget(row_num, 0, label)

            check_box = self.create_checkbox(is_checked=False, object_name="checkbox_comment")
            check_box.stateChanged.connect(lambda _, img=image_name, m=move_name: self.update_move_assignment_method(img, m))

            container = QWidget()
            self.create_h_layout(["s", check_box, "s"], parent=container, remove_margin=True)
            tbl.setCellWidget(row_num, 1, container)

        return tbl

