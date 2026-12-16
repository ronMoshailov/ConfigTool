from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QCheckBox, QWidget

from Modules.Constants.style import image_panel_style
from View.base_view import BaseView


class ImageView(BaseView):
    MOVE_NAME_WIDTH = 70
    CHECKBOX_WIDTH = 70
    CARD_EXTRA_WIDTH = 120      # room for "label + textbox" rows (was 80 -> the labels overlapped the textboxes)

    def __init__(self):
        super().__init__()
        # Fields
        self.table_dict = {}

        # Controller Methods
        self.add_image_method = None
        self.remove_image_method = None
        self.update_stop_point_method = None
        self.update_skeleton_method = None
        self.update_image_number_method = None
        self.update_move_assignment_method = None
        self.get_code_method = None
        self.export_method = None

        # Self
        self.setLayout(self._create_root())
        self.setObjectName("RootWidget")                                    # the style has #RootWidget but the name was never set
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)    # needed for #RootWidget background/border
        self.setStyleSheet(image_panel_style)
        self.hide()

    def show_view(self, all_images: list[dict], all_moves_names: list[str]):
        self._clear_view()

        for img_data in all_images:
            self._create_image_column(img_data, all_moves_names)
        self.scroll_layout.addStretch(1)
        self.show()

    # ============================== Layout ============================== #
    def _create_root(self):
        """
        Creates the root layout: image cards (scroll) + side panel
        """
        # Cards
        self.scroll_layout = self.create_h_layout(remove_margin=True)   # Scroll
        self.scroll_layout.setSpacing(16)                               # Scroll
        self.scroll_area = self.init_scroll(self.scroll_layout)         # QScrollArea

        # Side panel
        side_panel = self._create_side_panel()

        # Root Layout
        root_layout = self.create_h_layout([self.scroll_area, side_panel])

        return root_layout

    def _create_side_panel(self) -> QWidget:
        """
        Side panel: title + image name + buttons, pinned to the top.
        """
        panel = self.create_widget(object_name="side_panel")
        panel.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        title           = self.create_label("אפשרויות", object_name="side_title", center=True)
        callback        = lambda _: self.get_code_method()
        code_btn        = self.create_button(text="הצג קוד", object_name="side_button", callback_clicked=callback)
        self.edit_add   = self.create_textbox(placeholder="שם התמונה", center=True)    # QLineEdit
        self.edit_add.setMinimumWidth(0)                                                # let the textbox shrink to the panel width
        self.edit_add.setMaximumWidth(16777215)
        self.btn_add    = self._create_add_btn()                                        # Add Button
        callback = lambda _: self.export_method()
        export_btn        = self.create_button(text="יצא", object_name="side_button", callback_clicked=callback)

        panel_layout = self.create_v_layout([title, code_btn, self.edit_add, self.btn_add, export_btn])
        panel_layout.addStretch(1)

        panel.setLayout(panel_layout)
        return panel

    def _create_sp_layout(self, image_name:str, image_sp:int):
        """
        Creates the SP layout that contain label and configured textbox

        :param image_name: Image name
        :param image_sp: Number stop point
        """
        callback = lambda text: self.update_stop_point_method(image_name, text)
        textbox_sp = self.create_textbox(text=str(image_sp), callback_text_edited=callback, width=120)
        label = self.create_label("נקודת החלטה", object_name="field_label")

        return self.create_h_layout([textbox_sp, label])

    def _create_skeleton_layout(self, image_name: str, skeleton: int):
        """
        Creates the skeleton layout that contain label and configured textbox

        :param image_name: Image name
        :param skeleton: Number of the skeleton time
        """
        callback = lambda value: self.update_skeleton_method(image_name, value)
        textbox_skeleton = self.create_textbox(text=str(skeleton), callback_text_edited=callback, width=150)
        label = self.create_label("שלד", object_name="field_label")

        return self.create_h_layout([textbox_skeleton, label])

    def _create_image_num_layout(self, image_name: str, image_num: int):
        """
        Creates the image number layout that contain label and configured textbox

        :param image_name: Image name
        :param image_num: Number of the image
        """
        callback = lambda value: self.update_image_number_method(image_name, value)
        textbox_image_number = self.create_textbox(text=str(image_num), callback_text_edited=callback, width=120)
        label = self.create_label("מספר תמונה", object_name="field_label")

        return self.create_h_layout([textbox_image_number, label])

    def _create_remove_btn(self, image_name: str):
        """
        Create and configure the button that handle the remove image

        :param image_name: The name of the image
        """
        callback = lambda _: self.remove_image_method(image_name)
        remove_button   = self.create_button("מחק", callback_clicked=callback , object_name="remove_button")

        return remove_button

    def _create_add_btn(self):
        """
        Create and configured the button for adding images
        """
        callback = lambda :self.add_image_method(self.edit_add.text())
        btn = self.create_button("הוסף", callback_clicked=callback, object_name="add_button")

        return btn

    def _create_container(self):
        wrap = self.create_widget(object_name="column_wrap")
        wrap.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)    # needed for the card background/border
        wrap.setFixedWidth(self.MOVE_NAME_WIDTH + self.CHECKBOX_WIDTH + self.CARD_EXTRA_WIDTH)

        return wrap

    def _create_image_column(self, image: dict, all_moves_names: list[str]):
        """
        Create the widget that contains all the objects of the image

        :param image: The name of the image
        :param all_moves_names: all the moves names that assigned to the image
        """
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
        """
        Create the configure the table
        """
        headers = ["מופע", "קיים"]
        tbl = self.create_table(row_count=0, column_count=2, even_row_color=True, vertical_header=False, stretch_horizontal_header=True, focus=False, horizontal_header=headers)
        tbl.setObjectName("tbl")
        # tbl.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        tbl.setColumnWidth(0, self.MOVE_NAME_WIDTH)
        tbl.setColumnWidth(1, self.CHECKBOX_WIDTH)
        tbl.verticalHeader().setMinimumSectionSize(40)                               # Set minimum size
        return tbl

    def _init_table(self, image_name: str, all_moves_names: list[str]):
        """
        Initialize the table with possible moves
        """
        tbl = self._create_table()

        for row_num, move_name in enumerate (all_moves_names):
            self.add_row_to_table(tbl)

            # col 0 (label)
            font = self.create_font(family="Arial", size=16)
            label = self.create_label(move_name, center=True, font=font, object_name="move_name")
            tbl.setCellWidget(row_num, 0, label)

            # col 1 (checkbox)
            callback = lambda _, m=move_name: self.update_move_assignment_method(image_name, m)
            check_box = self.create_checkbox(is_checked=False, callback_state_changed=callback, object_name="checkbox_comment")
            container = self.create_widget()
            self.create_h_layout(["s", check_box, "s"], parent=container, remove_margin=True)
            tbl.setCellWidget(row_num, 1, container)

        return tbl

    # ============================== Logic ============================== #
    def _clear_view(self):
        """
        Clear the view
        """
        self.clear_widget_from_layout([self.scroll_layout])
        self.table_dict.clear()

    def _fill_table(self, table, all_moves_names: list[str]):
        """
        This method fill the table with all moves and values.

        :param table: The table to be filled
        :param all_moves_names: All moves that belong to the image(table)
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