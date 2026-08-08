from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QLabel, QComboBox, QPushButton, QLineEdit, QCheckBox, QListWidget, QHBoxLayout, \
    QLayout, QVBoxLayout, QListWidgetItem


class BaseLayoutView(QWidget):
    def __init__(self):
        super().__init__()

    # ========== Create Layout - Combo ========== #
    @staticmethod
    def create_label(name, object_name = None, to_center=None):
        """
        This method creates a QLabel object.

        == Parameters ==
        :param name: The text to display inside the label.
        :param object_name: Optional object name used for styling or identification.
        :param to_center: Determines whether the label text should be center-aligned.

        :return: Configured QLabel instance.
        """
        label = QLabel(name)

        if to_center is not None:
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        if object_name is not None:
            label.setObjectName(object_name)

        return label

    @staticmethod
    def create_combo(data, callback_index_changed=None, callback_text_changed=None, callback_activated=None, add_dash=False, set_value=None, disable_wheel_event=False):
        """
        This method creates a QComboBox object.

        == Send Values ==
        callbackIndexChanged send the chosen index each time new value has chosen.
        callbackTextChanged send the chosen value each time new value has chosen.
        callbackActivated send the index each time any value has chosen.

        == Parameters ==
        :param data: List of items to insert into the combo box.
        :param callback_index_changed: Optional - Function to connect to the combo box change event.
        :param callback_text_changed: Optional - Function to connect to the combo box change event.
        :param callback_activated: Optional      - Function to connect to the combo box change event.
        :param add_dash: Optional - Determines whether to add a default "-" item at the top.
        :param set_value: Optional - value to select as the current item.
        :param disable_wheel_event: Optional - Determines whether mouse wheel scrolling is disabled.

        :return: Configured QComboBox instance.
        """
        combo = QComboBox()

        if add_dash:
            data = [" - "] + data
        combo.addItems(data)

        if set_value is not None:
            combo.setCurrentText(set_value)

        if not disable_wheel_event:
            combo.wheelEvent = lambda event: None # override the wheel mouse event (disable the wheel mouse)

        if callback_index_changed:
            combo.currentIndexChanged.connect(callback_text_changed)

        if callback_text_changed:
            combo.currentTextChanged.connect(callback_text_changed)

        if callback_activated:
            combo.activated.connect(callback_activated)
        return combo

    @staticmethod
    def create_check_box(name = "", callback_clicked = None, callback_toggled=None, callback_state_changed=None, is_checked = False, object_name = None):
        """
        This method creates a QCheckBox object.

        == Send Values ==
        callbackClicked send the 'True' if the checkbox is checked or 'False' if the checkbox is unchecked (the signal send just if the user really clicked on the checkbox).
        callbackToggled send the 'True' if the checkbox is checked or 'False' if the checkbox is unchecked (the signal send if the checkbox changed state because the user clicked or changed in the code).
        callbackStateChanged send: 2 - if the checkbox is "checked" (Qt.CheckState.Checked.value), 1 - if the checkbox is "partially checked" (Qt.CheckState.PartiallyChecked.value), 2 - if the checkbox is "unchecked" (Qt.CheckState.Unchecked.value).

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

    @staticmethod
    def create_button(text, callback_pressed=None, callback_released=None, callback_clicked=None, callback_toggled=None, is_checkable=False, object_name=None, property_name=None):
        """
        This method creates a QPushButton object.

        == More Information ==
        callbackPressed fire each time the button is pressed (If the user keeps the mouse button pressed, moves the cursor outside the button and then back inside without releasing it, the callback is fired again).
        callbackReleased fire each time the button is released (If the user keeps the mouse button pressed without releasing it, each time the cursor move outside the button the callback is fired again).
        callbackClicked will always send 'False' if the button is not checkable.
        callbackToggled will fire a signal just if the button is checkable, otherwise it will not send anything.

        == Send Values ==
        callbackClicked send the 'True' if the checkbox is checked or 'False' if the checkbox unchecked ().
        callbackToggled send the 'True' if after the click the button is pressed or 'False' if after the click the button is not pressed.

        == Parameters ==
        :param text: The text displayed on the button.
        :param callback_pressed: Optional - Function to connect to press event.
        :param callback_released: Optional - Function to connect to release event.
        :param callback_clicked: Optional - Function to connect to click event.
        :param callback_toggled: Optional - Function to connect to press & release event.
        :param is_checkable: Optional - make the button checkable.
        :param object_name: Optional - object name used for styling or identification.
        :param property_name: Optional - custom property name for styling or behavior.

        :return: Configured QPushButton instance.
        """
        btn = QPushButton(text)

        if callback_pressed is not None:
            btn.pressed.connect(callback_pressed)

        if callback_released is not None:
            btn.released.connect(callback_released)

        if callback_clicked is not None:
            btn.clicked.connect(callback_clicked)

        if callback_toggled is not None:
            btn.toggled.connect(callback_toggled)

        if object_name is not None:
            btn.setObjectName(object_name)

        if property_name is not None:
            btn.setProperty("class", property_name)

        btn.setCheckable(is_checkable)
        return btn

    @staticmethod
    def create_textbox(text=None, callback_text_changed=None, callback_text_edited=None, callback_return_pressed=None, callback_editing_finished=None, callback_selection_changed=None, callback_cursor_position_changed=None, placeholder=None, center=False, width=None):
        """
        This method creates a QLineEdit object.

        == More Information ==
        callbackReturnPressed fire when the user presses on 'Enter'.
        callbackEditingFinished fire when the QLineEdit lose focus.
        callbackSelectionChanged fire when the user mark text and hold it (to get the text need to use 'QLineEdit.selectedText')

        == Send Values ==
        callbackTextChanged send the value each time the value changed by the user or by the code.
        callbackTextEdited send the value each time the value changed just by the user.
        callbackCursorPositionChanged send the previous location and the new location of the cursor in the text, the method fire the text cursor change because the user or by the code.

        == Parameters ==
        :param text:
        :param callback_text_changed:
        :param callback_text_edited:
        :param callback_return_pressed:
        :param callback_editing_finished:
        :param callback_selection_changed:
        :param callback_cursor_position_changed:
        :param placeholder:
        :param center:
        :param width:
        :return:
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
            line_edit.Alignment = Qt.AlignmentFlag.AlignRight

        if width is not None:
            line_edit.setFixedWidth(300)

        return line_edit

    @staticmethod
    def create_list(data:list=None,   # data
                    # callbacks
                    callback_item_clicked=None, callback_item_double_clicked=None, callback_item_pressed=None,
                    callback_item_activated=None, callback_item_entered=None, callback_item_changed=None,
                    callback_current_row_changed=None, callback_item_selection_changed=None, callback_current_text_changed=None,
                    # flag
                    mouse_tracking=False, editable=False, checkable=False):
        """
        This method creates a QListWidget object.

        == More Information ==
        * value=item.text()
        * callback_current_row_changed fire when items is added, fire with index 0.

        == Send Values ==
        callbackItemClicked send the clicked item (the item send when the click released).
        callbackDoubleClick send the double-clicked item.
        callbackItemPressed send the clicked item when it is pressed.
        callbackItemActivated send the double-clicked item or the user pressed 'Enter'.
        callbackItemEntered send the item that the cursor hover above.
        callbackItemChanged send the item that changed his value (Qt.ItemFlag.ItemIsEditable must be active).
        callbackCurrentRowChanged send the index of the selected row.
        callbackCurrentTextChanged send the value of the selected item.

        :param callback_item_clicked:
        :param callback_item_double_clicked:
        :param callback_item_pressed:
        :param callback_item_activated:
        :param callback_item_selection_changed: Optional - Function to connect to press event.
        :return:
        """
        lst = QListWidget()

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
        if callback_item_pressed is not None:
            lst.itemPressed.connect(callback_item_pressed)

        if callback_item_clicked is not None:
            lst.itemClicked.connect(callback_item_clicked)

        if callback_item_double_clicked is not None:
            lst.itemDoubleClicked.connect(callback_item_double_clicked)

        if callback_item_activated is not None:
            lst.itemActivated.connect(callback_item_activated)

        if callback_item_entered is not None:
            if not mouse_tracking:
                print_warning("The 'mouse_tracking' flag is needed for 'itemEntered'.")
                lst.setMouseTracking(True)
            lst.itemEntered.connect(callback_item_entered)

        if callback_item_changed is not None:
            if not editable:
                print_warning("The 'editable' flag is needed for 'itemChanged'.")

            lst.itemChanged.connect(callback_item_changed)

        if callback_current_row_changed is not None:
            lst.currentRowChanged.connect(callback_current_row_changed)  # כאשר השורה הנוכחית השתנתה

        if callback_item_selection_changed is not None:
            lst.itemSelectionChanged.connect(callback_current_row_changed)  # כאשר הבחירה השתנתה

        if callback_current_text_changed is not None:
            lst.currentTextChanged.connect(callback_current_text_changed)  # כאשר הטקסט של הפריט הנוכחי השתנה

        # if callback_current_item_changed is not None:
        #     lst.currentItemChanged.connect(callback_current_item_changed)

        # list_widget.itemChanged.connect(on_item_changed)

        return lst

    @staticmethod
    def create_h_layout(data:list=None, is_centered:bool=False):
        layout = QHBoxLayout()

        if data is not None:
            for item in data:
                if isinstance(item, QWidget):
                    layout.addWidget(item)

                elif isinstance(item, QLayout):
                    layout.addLayout(item)

        if is_centered:
            layout.setAlignment(Qt.AlignmentFlag.AlignRight)

        return layout

    @staticmethod
    def create_v_layout(data:list=None):
        layout = QVBoxLayout()

        if data is not None:
            for item in data:
                if isinstance(item, QWidget):
                    layout.addWidget(item)

                elif isinstance(item, QLayout):
                    layout.addLayout(item)
        return layout

# ================================================== #
# -------------------- QLineEdit ------------------- #
# textChanged -> fire every change.
# textEdited -> fire when the user edit the text (not from the code)
# editingFinished -> fire when the user lose focus or press enter


def print_warning(text):
    print(f"\033[38;5;208m{text}\033[0m")
