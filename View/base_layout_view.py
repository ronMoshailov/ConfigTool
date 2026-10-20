from PyQt6.QtCore import Qt, QTime
from PyQt6.QtGui import QFont, QIntValidator
from PyQt6.QtWidgets import QWidget, QLabel, QComboBox, QPushButton, QLineEdit, QCheckBox, QListWidget, QHBoxLayout, \
    QLayout, QVBoxLayout, QListWidgetItem, QTableWidget, QHeaderView, QTableWidgetItem, QAbstractItemView, QScrollArea, \
    QTimeEdit, QAbstractSpinBox


class BaseLayoutView(QWidget):
    def __init__(self):
        super().__init__()

    # ========== Create Layout - Combo ========== #
    @staticmethod
    def create_widget(layout=None, object_name = None):
        widget = QWidget()

        if layout is not None:
            widget.setLayout(layout)

        if object_name is not None:
            widget.setObjectName(object_name)

        return widget

    @staticmethod
    def create_label(name, object_name = None, center=None, font=None):
        """
        This method creates a QLabel object.

        == Parameters ==
        :param name: The text to display inside the label.
        :param object_name: Optional - object name used for styling or identification.
        :param center: Optional - Determines whether the label text should be center-aligned.
        :param font: Optional - Determines whether the label text should be fonted.

        :return: Configured QLabel instance.
        """
        label = QLabel(name)

        if center is not None:
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        if object_name is not None:
            label.setObjectName(object_name)

        if font is not None:
            label.setFont(font)

        return label

    @staticmethod
    def create_combo(data=None,
                     # callback
                     callback_index_changed=None, callback_text_changed=None, callback_activated=None,
                     # flags
                     add_dash=False, set_value=None, disable_wheel_event=False,
                     # etc
                     object_name=None):
        """
        This method creates a QComboBox object.

        == Send Values ==
        callback_index_changed send the chosen index each time new value has chosen.
        callback_text_changed send the chosen value each time new value has chosen.
        callback_activated send the index each time any value has chosen.

        == Parameters ==
        :param data: List of items to insert into the combo box.
        :param callback_index_changed: Optional - Function to connect to the combo box change event.
        :param callback_text_changed: Optional - Function to connect to the combo box change event by the user or by the code.
        :param callback_activated: Optional      - Function to connect to the combo box change event.
        :param add_dash: Optional - Determines whether to add a default "-" item at the top.
        :param set_value: Optional - value to select as the current item.
        :param disable_wheel_event: Optional - Determines whether mouse wheel scrolling is disabled.

        :return: Configured QComboBox instance.
        """
        combo = QComboBox()

        if data is not None:
            if add_dash:
                data = ["-"] + data
            combo.addItems(data)

        # set value to combo
        if set_value is not None:
            if set_value in data:
                combo.setCurrentText(set_value)
            else:
                combo.setCurrentIndex(0)

        if disable_wheel_event:
            combo.wheelEvent = lambda event: None # override the wheel mouse event (disable the wheel mouse)

        if callback_index_changed:
            combo.currentIndexChanged.connect(callback_index_changed)

        if callback_text_changed:
            combo.currentTextChanged.connect(callback_text_changed)

        if callback_activated:
            combo.activated.connect(callback_activated)

        if object_name is not None:
            combo.setObjectName(object_name)

        return combo

    @staticmethod
    def create_checkbox(name = "", callback_clicked = None, callback_toggled=None, callback_state_changed=None, is_checked = False, object_name = None):
        """
        This method creates a QCheckBox object.

        == Send Values ==
        callback_clicked send the 'True' if the checkbox is checked or 'False' if the checkbox is unchecked (the signal send just if the user really clicked on the checkbox).
        callback_toggled send the 'True' if the checkbox is checked or 'False' if the checkbox is unchecked (the signal send if the checkbox changed state because the user clicked or changed in the code).
        callback_state_changed send: 2 - if the checkbox is "checked" (Qt.CheckState.Checked.value), 1 - if the checkbox is "partially checked" (Qt.CheckState.PartiallyChecked.value), 2 - if the checkbox is "unchecked" (Qt.CheckState.Unchecked.value).

        == Parameters ==
        :param name: Optional - Text displayed next to the checkBox.
        :param callback_clicked: Optional - Function to connect to the checkbox change event.
        :param callback_toggled: Optional - Function to connect to the checkbox change event.
        :param callback_state_changed: Optional - Function to connect to the checkbox change event.
        :param is_checked: Optional - Determines whether the checkBox is initially checked.
        :param object_name: Optional - object name used for styling or identification.

        :return: Configured QCheckBox instance.
        """
        check_box = QCheckBox(name)

        check_box.setChecked(is_checked)

        if callback_clicked is not None:
            check_box.clicked.connect(callback_clicked)

        if callback_toggled is not None:
            check_box.toggled.connect(callback_toggled)

        if callback_state_changed is not None:
            check_box.stateChanged.connect(callback_state_changed)

        if object_name is not None:
            check_box.setObjectName(object_name)

        return check_box

    @staticmethod
    def create_button(text=None,
                      callback_pressed=None, callback_released=None, callback_clicked=None, callback_toggled=None,
                      width=None,            min_width=None,        max_width=None,
                      checkable=False,       object_name=None,       property_name=None):
        """
        This method creates a QPushButton object.

        == More Information ==
        callback_pressed fire each time the button is pressed (If the user keeps the mouse button pressed, moves the cursor outside the button and then back inside without releasing it, the callback is fired again).
        callback_released fire each time the button is released (If the user keeps the mouse button pressed without releasing it, each time the cursor move outside the button the callback is fired again).
        callback_clicked will always send 'False' if the button is not checkable.
        callback_toggled will fire a signal just if the button is checkable, otherwise it will not send anything.

        == Send Values ==
        callback_clicked send the 'True' if the checkbox is checked or 'False' if the checkbox unchecked ().
        callback_toggled send the 'True' if after the click the button is pressed or 'False' if after the click the button is not pressed.

        == Parameters ==
        :param text: The text displayed on the button.
        :param callback_pressed: Optional - Function to connect to press event.
        :param callback_released: Optional - Function to connect to release event.
        :param callback_clicked: Optional - Function to connect to click event.
        :param callback_toggled: Optional - Function to connect to press & release event.

        :param checkable: Optional - make the button checkable.
        :param object_name: Optional - object name used for styling or identification.
        :param property_name: Optional - custom property name for styling or behavior.

        :return: Configured QPushButton instance.
        """
        btn = QPushButton()

        if text is not None:
            btn.setText(text)

        if callback_pressed is not None:
            btn.pressed.connect(callback_pressed)

        if callback_released is not None:
            btn.released.connect(callback_released)

        if callback_clicked is not None:
            btn.clicked.connect(callback_clicked)

        if callback_toggled is not None:
            btn.toggled.connect(callback_toggled)

        if width is not None:
            btn.setFixedWidth(width)

        if min_width is not None:
            btn.setMinimumWidth(min_width)

        if max_width is not None:
            btn.setMaximumWidth(max_width)

        if object_name is not None:
            btn.setObjectName(object_name)

        if property_name is not None:
            btn.setProperty("class", property_name)

        btn.setCheckable(checkable)
        return btn

    @staticmethod
    def create_textbox(text=None,
                       # callbacks
                       callback_text_changed=None    , callback_text_edited=None      , callback_return_pressed=None,
                       callback_editing_finished=None, callback_selection_changed=None, callback_cursor_position_changed=None,
                       # flag
                       placeholder=None, center=False, width=None, min_width=None,
                       # Validation
                       int_validator:bool=False, validation_start:int=0, validation_end:int=999
                       ):
        """
        This method creates a QLineEdit object.

        == More Information ==
        callback_return_pressed fire when the user presses on 'Enter'.
        callback_editing_finished fire when the QLineEdit lose focus.
        callback_selection_changed fire when the user mark text and hold it (to get the text need to use 'QLineEdit.selectedText')

        == Send Values ==
        callback_text_changed send the value in the textbox.
        callback_text_edited send the value in the textbox.
        callback_cursor_position_changed send the (previous location, new location) of the cursor in the text, the method fire the text cursor change because the user or by the code.

        == Parameters ==
        :param text: Optional - The writen text in the textbox.
        :param callback_text_changed:  Optional - Function to connect for each time the value changed by the user or by the code.
        :param callback_text_edited: Optional - Function to connect for each time the value changed just by the user.
        :param callback_return_pressed: Optional - Function to connect to press 'Enter' event.
        :param callback_editing_finished: Optional - Function to connect to press 'Enter' event or changing focus.
        :param callback_selection_changed: Optional - Function to connect when the selecting text is changed.
        :param callback_cursor_position_changed: Optional - Function to connect when the cursor position is changed.

        :param placeholder: Optional - Value to set as 'placeholder'.
        :param center: Optional - Flag that set the value in the center of the textbox
        :param width: Optional - Value to set fixed width for the textbox.
        :param min_width: Optional - Value to set the minimum width for the textbox (default=200).
        :param int_validator: Optional - Flag to set validate the integer value.
        :param validation_start: Optional - Value to set the start value for the textbox (default=0).
        :param validation_end: Optional - Value to set the end value for the textbox (default=999).

        :return: Configured QLineEdit instance.
        """
        line_edit = QLineEdit()

        if text is not None:
            line_edit.setText(text)

        if callback_text_changed is not None:
            line_edit.textChanged.connect(callback_text_changed)

        if callback_text_edited is not None:
            line_edit.textEdited.connect(callback_text_edited)

        if callback_return_pressed is not None:
            line_edit.returnPressed.connect(callback_return_pressed)

        if callback_editing_finished is not None:
            line_edit.editingFinished.connect(callback_editing_finished)

        if callback_selection_changed is not None:
            line_edit.selectionChanged.connect(callback_selection_changed)

        if callback_cursor_position_changed is not None:
            line_edit.cursorPositionChanged.connect(callback_cursor_position_changed)

        if placeholder is not None:
            line_edit.setPlaceholderText(placeholder)

        if center:
            line_edit.setAlignment(Qt.AlignmentFlag.AlignCenter)

        if width is not None:
            line_edit.setFixedWidth(width)

        if min_width is not None:
            line_edit.setMinimumWidth(min_width)

        if int_validator:
            validator = QIntValidator(validation_start, validation_end)
            line_edit.setValidator(validator)

        return line_edit

    @staticmethod
    def create_list(data:list=None,
                    # callbacks
                    callback_item_clicked=None       , callback_item_double_click=None    ,  callback_item_pressed=None,
                    callback_item_activated=None     , callback_item_entered=None         ,  callback_current_item_changed=None,
                    callback_current_row_changed=None, callback_current_text_changed=None ,  callback_item_changed = None,
                    callback_item_selection_changed=None,
                    # flag
                    mouse_tracking=False, editable=False, checkable=False):
        """
        This method creates a QListWidget object.

        == More Information ==
        * value=item.text()
        * callback_item_entered must allow list.setMouseTracking(True) with the flag 'mouse_tracking'.
        * callback_current_item_changed fire when items is added, fire empty object and the fist item that was added.
        * callback_current_row_changed fire when items is added, fire with index 0.
        * callback_current_text_changed fire when items is added, fire with the text of the first item.
        * callback_item_changed must allow for each item 'item.setFlags(item.flags() | Qt.ItemFlag.ItemIsEditable)'.
        * callback_item_selection_changed fire each time the user press on different item from before. recommend to use: list_widget.selectedItems().

        == Send Values ==
        callback_item_clicked send the clicked item (the item send just if the item was pressed and released).
        callback_item_double_click send the double-clicked item.
        callback_item_pressed send the pressed item.
        callback_item_activated send the double-clicked item or the user pressed 'Enter' item.
        callback_item_entered send the item that the cursor hover above.
        callback_current_item_changed send the (current item, previous item) after a click.
        callback_current_row_changed send the index of the selected row (item).
        callback_current_text_changed send the value of the selected item.
        callback_item_changed send the item that changed his value or changed his state (Checked <-> Unchecked).

        == Parameters ==
        :param data: Optional - list of the strings to add to the list

        :param callback_item_clicked: Optional - Function to connect to press & release event.
        :param callback_item_double_click: Optional - Function to connect to double-click event.
        :param callback_item_pressed: Optional - Function to connect to press event.
        :param callback_item_activated: Optional - Function to connect to double-clicked event or press 'Enter' event.
        :param callback_item_entered: Optional - Function to connect hover above item event.
        :param callback_current_item_changed: Optional - Function to connect to press event.
        :param callback_current_row_changed: Optional - Function to connect to press event.
        :param callback_current_text_changed: Optional - Function to connect to press event.
        :param callback_item_changed: Optional - Function to connect for event that item change his value.
        :param callback_item_selection_changed: Optional - Function to connect to press event.

        :param mouse_tracking: Optional - flag to set mouse tracking.
        :param editable: Optional - flag to set the items editable.
        :param checkable: Optional - flag to set the items checkable.

        :return: Configured QListWidget instance.
        """
        lst = QListWidget()

        if data is not None:
            for text in data:
                item = QListWidgetItem(text)
                if editable:
                    item.setFlags(item.flags() | Qt.ItemFlag.ItemIsEditable)
                if checkable:
                    # item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable) # not needed
                    item.setCheckState(Qt.CheckState.Unchecked)

        # Set flags
        lst.setMouseTracking(mouse_tracking)

        # Set callbacks
        if callback_item_clicked is not None:
            lst.itemClicked.connect(callback_item_clicked)

        if callback_item_double_click is not None:
            lst.itemDoubleClicked.connect(callback_item_double_click)

        if callback_item_pressed is not None:
            lst.itemPressed.connect(callback_item_pressed)

        if callback_item_activated is not None:
            lst.itemActivated.connect(callback_item_activated)

        if callback_item_entered is not None:
            if not mouse_tracking:
                print_warning("The 'mouse_tracking' flag is needed for 'itemEntered'.")
                print_warning("Because your forgot to set this flag as 'True' I did this for you.")
                lst.setMouseTracking(True)
            lst.itemEntered.connect(callback_item_entered)

        if callback_current_item_changed is not None:
            lst.currentItemChanged.connect(callback_current_item_changed)

        if callback_current_row_changed is not None:
            lst.currentRowChanged.connect(callback_current_row_changed)

        if callback_current_text_changed is not None:
            lst.currentTextChanged.connect(callback_current_text_changed)

        if callback_item_changed is not None:
            if not editable:
                print_error("itemChanged method didn't applied because the flag 'editable' wasn't activated.")
            if not checkable:
                print_warning("The 'checkable' flag is not activated.")
            lst.itemChanged.connect(callback_item_changed)

        if callback_item_selection_changed is not None:
            lst.itemSelectionChanged.connect(callback_current_row_changed)

        return lst

    @staticmethod
    def create_time_edit(h:int=None, m:int=None, s:int=None, ms:int=None, display_format:str=None,
                         # callback
                         callback_item_clicked=None, callback_editing_finished=None, callback_text_changed=None,
                         #
                         object_name:str=None, disable_wheel_event:bool=False, hide_button:bool=False
                         ):
        """
        == More Information ==
        callback_item_clicked The change should be from the QTimeEdit itself with 'setTime(QTime(HH, MM))' (not by changing the QTime itself).
        callback_editing_finished fire when the QTimeEdit lose focus.

        == Send Values ==
        callback_item_clicked send the QTime item with the new value.
        callback_text_changed send the value in the textbox. (Example: 11:30 PM)

        == Parameters ==
        :param h: The hour time
        :param m: The minute time
        :param s: The second time
        :param ms: The millisecond time

        :param callback_item_clicked: Optional - Function to connect to change event of the time (by the user or the code).
        :param callback_editing_finished: Optional - Function to connect to press 'Enter' event or changing focus.
        :param callback_text_changed:  Optional - Function to connect for each time the value changed by the user or by the code.

        :param object_name: Optional - object name used for styling or identification.
        :param disable_wheel_event: Optional - Determines whether mouse wheel scrolling is disabled.
        :param hide_button: Optional - Flag that determines whether button up/down will be shown or hidden.

        :return: Configured QTimeEdit instance
        """
        qtime = BaseLayoutView.create_qtime(h, m, s, ms)
        time_edit = QTimeEdit(qtime)

        if callback_item_clicked is not None:
            time_edit.timeChanged.connect(callback_item_clicked)

        if callback_editing_finished is not None:
            time_edit.editingFinished.connect(callback_editing_finished)

        if callback_text_changed is not None:
            time_edit.lineEdit().textChanged.connect(callback_text_changed)

        if object_name is not None:
            time_edit.setObjectName(object_name)

        if disable_wheel_event:
            time_edit.wheelEvent = lambda event: None # override the wheel mouse event (disable the wheel mouse)

        if hide_button:
            time_edit.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)

        if display_format is not None:
            time_edit.setDisplayFormat(display_format)

        return time_edit

    @staticmethod
    def create_qtime(h:int=None, m:int=None, s:int=None, ms:int=None):
        """

        :param h: hour
        :param m: minute
        :param s: second
        :param ms: millisecond

        :return: return QTimeEdit object
        """
        if h is not None:
            hour = h
        else:
            hour = 0

        if ms is not None:
            miliscond = ms
        else:
            miliscond = 0

        if s is not None:
            second = s
        else:
            second = 0

        if m is not None:
            minute = m
        else:
            minute = 0

        return QTime(hour, minute, second, miliscond)

    @staticmethod
    def create_table(row_count=None, column_count=None,
                     # callback
                     callback_cell_clicked=None, callback_cell_double_clicked=None, callback_cell_changed=None,
                     callback_item_clicked=None, callback_item_changed=None, callback_item_selection_changed=None,
                     # flags
                     even_row_color=False, focus=True, stretch_horizontal_header=False, stretch_vertical_header=False,
                     choosing=False, vertical_header=True, min_col_px=None, min_row_px=None, parent=None,
                     # etc
                    horizontal_header: list = None):

        """
        This method creates a QTableWidget object.

        == More Information ==
        * item = table.item(row, column)
        * text = item.text()
        * row = item.row()
        * column = item.column()
        * row = table.currentRow()
        * column = table.currentColumn()
        * callback_cell_changed fire just if the value has been changed.
        * callback_item_changed fire just if the value has been changed.
        * callback_item_selection_changed fire without argument so to know the selected item the callback need to use 'currentRow()' and 'currentColumn()'.

        == Send Values ==
        callback_cell_clicked send the (row, column) after a click.
        callback_cell_double_clicked send the (row, column) after a click.
        callback_cell_changed send the (row, column) after a change.
        callback_item_clicked send the clicked item.
        callback_item_changed send the clicked item.

        == Parameters ==
        :param callback_cell_clicked: Optional - Function to connect to click event on the table.
        :param callback_cell_double_clicked: Optional - Function to connect to double-click event on the table.
        :param callback_cell_changed: Optional - Function to connect to edit value event of an item.
        :param callback_item_clicked: Optional - Function to connect to click event on an item.
        :param callback_item_changed: Optional - Function to connect to edit value event of an item.
        :param callback_item_selection_changed: Optional - Function to connect selection on different item.

        :param horizontal_header: Optional - List of strings for the horizontal header of the table.

        :param even_row_color: Optional - Flag the set each even row in different color
        :param vertical_header: Optional - Flag the set each vertical header in different color

        :return: Configured QTableWidget instance.
        """
        if horizontal_header is None:
            horizontal_header = []
        table = QTableWidget()

        if callback_cell_clicked is not None:
            table.cellClicked.connect(callback_cell_clicked)

        if callback_cell_double_clicked is not None:
            table.cellDoubleClicked.connect(callback_cell_double_clicked)

        if callback_cell_changed is not None:
            table.cellChanged.connect(callback_cell_changed)

        if callback_item_clicked is not None:
            table.itemClicked.connect(callback_item_clicked)

        if callback_item_changed is not None:
            table.itemChanged.connect(callback_item_changed)

        if callback_item_selection_changed is not None:
            table.itemSelectionChanged.connect(callback_item_selection_changed)

        # flags
        table.setAlternatingRowColors(even_row_color)  # allows every even row to be colored in different color (default=false)

        table.verticalHeader().setVisible(vertical_header) # allow remove the vertical header (default = true)

        if not focus:
            table.setFocusPolicy(Qt.FocusPolicy.NoFocus)  # disable the focus

        if stretch_horizontal_header:
            table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)  # Stretch the horizontal header

        if stretch_vertical_header:
            table.verticalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)  # Stretch the vertical header

        if row_count is not None:
            table.setRowCount(row_count)

        if column_count is not None:
            table.setColumnCount(column_count)

        if horizontal_header:
            table.setHorizontalHeaderLabels(horizontal_header)

        if min_col_px is not None:
            table.horizontalHeader().setMinimumSectionSize(min_col_px)  # Set minimum size

        if min_row_px is not None:
            table.verticalHeader().setMinimumSectionSize(min_row_px)  # Set minimum size

        if not choosing:
            table.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)  # disable the choosing

        if parent is not None:
            table.setParent(parent)

        return table

    @staticmethod
    def create_table_item(text="", center=True, font_size=None, editable=True, background=None):
        item = QTableWidgetItem(text)

        if center:
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

        if font_size is not None:
            font = QFont()
            font.setPointSize(font_size)
            item.setFont(font)

        if not editable:
            # מסיר את האפשרות לערוך
            item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)

        if background is not None:
            item.setBackground(background)

        return item

    @staticmethod
    def set_table_item_editable(item, state):
        if state:
            item.setFlags(item.flags() & Qt.ItemFlag.ItemIsEditable)  # make it editable
        else:
            item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)  # make it unable to edit

    @staticmethod
    def set_table_item_text(item, value):
        item.setText(value)

    @staticmethod
    def set_table_item_background(item, color):
        item.setBackground(color)  # light gray

    @staticmethod
    def add_row_to_table(tbl: QTableWidget):
        """
        This method add new row to the table.
        """
        tbl.insertRow(tbl.rowCount())  # add new row

    @staticmethod
    def remove_all_rows_from_table(tbl: QTableWidget):
        """
        This method remove all rows from the table and release all the .

        :param tbl: QTableWidget instance to remove all rows from.
        :return: None
        """
        tbl.setRowCount(0)

    @staticmethod
    def create_h_layout(data:list=None, right:bool=False, center:bool=False, parent:QWidget=None, remove_margin:bool=False, spacing=0):
        layout = QHBoxLayout(parent)

        if data is not None:
            for item in data:
                if isinstance(item, QWidget):
                    layout.addWidget(item)

                elif isinstance(item, QLayout):
                    layout.addLayout(item)

                elif item == "s":
                    layout.addStretch()

        if right:
            layout.setAlignment(Qt.AlignmentFlag.AlignRight)

        if center:
            layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        if remove_margin:
         layout.setContentsMargins(0, 0, 0, 0)

        if spacing != 0:
            layout.addSpacing(spacing)
        return layout

    @staticmethod
    def create_v_layout(data:list=None, parent:QWidget=None):
        layout = QVBoxLayout(parent)

        if data is not None:
            for item in data:
                if isinstance(item, QWidget):
                    layout.addWidget(item)

                elif isinstance(item, (int, float)):
                    layout.addSpacing(item)

                elif isinstance(item, QLayout):
                    layout.addLayout(item)
        return layout

    @staticmethod
    def clear_widget_from_layout(layout_list):
        """
            This method clears the layout from all his widgets.

            :param layout_list: List of layouts to clear.
            :return: None
            """
        for row in layout_list:
            # Warning: 'row.takeAt(0)' remove from first item in the 'row' list, I added just widgets, so I just remove them, it someone will add in the future any layout they will be removed from 'row' but still exist in Qt and because it belongs to Qt the garbage collector will not remove them
            while row.count():  # return how many 'QLayoutItem' exist in the list of 'QLayoutItem'
                item = row.takeAt(0)  # get the first QLayoutItem of the layout 'row' and remove him from the list of the 'QLayoutItem'
                widget = item.widget()  # get the widget
                if widget:
                    widget.deleteLater()  # remove widget (when widget remove -> all his layouts and children removed also), safer not remove now so he will be removed safely later by Qt

    @staticmethod
    def clear_widget_from_layout(layout_list):
        """
            This method clears the layout from all his widgets.

            :param layout_list: List of layouts to clear.
            :return: None
            """
        for row in layout_list:
            # Warning: 'row.takeAt(0)' remove from first item in the 'row' list, I added just widgets, so I just remove them, it someone will add in the future any layout they will be removed from 'row' but still exist in Qt and because it belongs to Qt the garbage collector will not remove them
            while row.count():  # return how many 'QLayoutItem' exist in the list of 'QLayoutItem'
                item = row.takeAt(0)  # get the first QLayoutItem of the layout 'row' and remove him from the list of the 'QLayoutItem'
                widget = item.widget()  # get the widget
                if widget:
                    widget.deleteLater()  # remove widget (when widget remove -> all his layouts and children removed also), safer not remove now so he will be removed safely later by Qt

    @staticmethod
    def create_font(family=None, size=None):
        """

        :return:
        """

        font = QFont()

        if family is not None:
            font.setFamily(family)

        if size is not None:
            font.setPointSize(size)

        return font

    @staticmethod
    def init_scroll(scroll_layout):
        """
        This method initializes the scroll area.

        :param scroll_layout: Layout of the scroll area.
        :return: QScrollArea
        """
        scroll_area = QScrollArea()  # create the container of the scroll bar. (get only widget)
        scroll_area.setWidgetResizable(True)  # make the scroll area resizable
        scroll_area.setObjectName("scroll_area")  #

        scroll_content = QWidget()  # create the widget that will be in the layout.
        scroll_content.setObjectName("ScrollContent")  #

        scroll_area.setWidget(scroll_content)  # set 'scroll_area' as father of 'scroll_content'
        scroll_content.setLayout(scroll_layout)  # set the widget as the father of the layout

        return scroll_area


# ================================================== #
# -------------------- QLineEdit ------------------- #
# textChanged -> fire every change.
# textEdited -> fire when the user edit the text (not from the code)
# editingFinished -> fire when the user lose focus or press enter


def print_warning(text):
    print(f"\033[38;5;208m{text}\033[0m")

def print_error(text):
    print(f"\033[31m{text}\033[0m")
