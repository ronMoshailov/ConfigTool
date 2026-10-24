import gc

from PyQt6 import sip
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QHeaderView, QTableWidget
import traceback
from Utilities.enums import Day
from Utilities.style import schedule_panel_style
from View.base_view import BaseView


class ScheduleView(BaseView):
    def __init__(self):
        super().__init__()
        # Field
        self.table_list = {}
        self.add_row_btn_list = {}

        # Controller Methods
        self.remove_row_method = None
        self.add_row_method = None
        self.update_prog_number_method = None
        self.copy_sunday_method = None
        self.update_time_method = None

        # Self
        self.setLayout(self._create_root_layout())
        self.setStyleSheet(schedule_panel_style)
        self.setObjectName("RootWidget")
        self.hide()

        # w = self
        # while w is not None:
        #     print(type(w).__name__, repr(w.objectName()), "py-owned:", sip.ispyowned(w))
        #     w = w.parent()

    def show_view(self, data: list[dict], is_copy_sunday:bool=False):
        self._clear_view()

        for day in Day:
            # table
            tbl = self._create_table()
            self.table_list[day] = tbl

            # container
            container = self._create_container(day, tbl)
            self.all_schedule_layout.addWidget(container)

        # fill table with values
        self._fill_tables(data)
        print(f"is_copy_sunday: {is_copy_sunday}")
        if is_copy_sunday:
            self.check_box.setChecked(is_copy_sunday)
            self._disable_monday_to_thursday()
            self._disable_add_prog_btn()

        self.show()
        # finally:
        #     gc.enable()

    # ============================== Layout ============================== #
    def _create_root_layout(self):
        """
        Create the root layout of the window
        """
        # Schedule Layout
        self.all_schedule_layout = self.create_h_layout()

        # Button Layout
        self.bottom_layout = self.create_h_layout()
        self.check_box = self.create_checkbox(name = "ראשון עד חמישי", callback_clicked=self.copy_sunday, object_name="check_box")
        self.bottom_layout.addWidget(self.check_box, alignment=Qt.AlignmentFlag.AlignCenter)
        bottom_widget = self.create_widget(layout=self.bottom_layout, object_name="bottom_widget")

        # Root Layout
        layout = self.create_v_layout([self.all_schedule_layout, bottom_widget])

        return layout

    def _create_table(self):
        """
        Create the table with no values
        """
        tbl = self.create_table(row_count=0, column_count=3, vertical_header=False)
        tbl.setObjectName("tbl")                                                # Set object name
        tbl.setHorizontalHeaderLabels(["", "שעה", "מס' תוכנית"])                # Set headers
        tbl.setColumnWidth(0, 10)                                  # Set width
        tbl.setColumnWidth(1, 65)                                  # Set width
        tbl.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        return tbl

    def _create_container(self, day: Day, tbl: QTableWidget):
        """
        Initialize column that contain the elements (no values of the elements).

        :param day: Enum object that present the day
        :param tbl: The table itself
        """
        #
        title = self._create_title(day)
        btn_add = self._create_add_prog_btn(day)
        self.add_row_btn_list[day] = btn_add

        # container
        container = self.create_widget(object_name="column_wrap")
        container_layout = self.create_v_layout([title, tbl])
        container_layout.addWidget(btn_add, alignment=Qt.AlignmentFlag.AlignHCenter)
        container.setLayout(container_layout)

        return container

    def _fill_tables(self, data: list[dict]) -> None:
        """
        Fill the tables with values

        :param data: The data from the model
        """
        for sample in data:
            day = sample["day"]
            channels = sample["channels"]
            table = self.table_list[day]

            for row, ch in enumerate (channels):
                self.add_row_to_table(table)

                btn_remove      = self._create_remove_prog_btn(day, row)
                time_edit       = self._create_time_edit_prog(day, row, ch["hour"], ch["minute"])
                combo_num_prog  = self._create_combo_prog_number(day, row, str(ch["prog_num"]))

                table.setCellWidget(row, 0, btn_remove)
                table.setCellWidget(row, 1, time_edit)
                table.setCellWidget(row, 2, combo_num_prog)

    def _create_title(self, day: Day):
        """
        Create a QLabel with the name of the day in the week

        :param day: Enum object that present the day
        """
        day_name = day.get_heb_name()
        title = self.create_label(f"{day_name}", object_name="title", center=True) # title

        return title

    def _create_add_prog_btn(self, day: Day):
        """
        Create a QPushButton that adds a row to the table

        :param day: Enum object that present the day
        """
        callback = lambda _: self.add_row_method(day)
        btn_add = self.create_button(text = "הוסף שורה", callback_clicked=callback, object_name="add_row_button")

        return btn_add

    def _create_remove_prog_btn(self, day: Day, row_num: int):
        """
        Create a QPushButton that removes a row from the table

        :param day: Enum object that present the day
        :param row_num: Number row of the table
        """
        callback = lambda: self.remove_row_method(day, row_num)
        btn_remove = self.create_button("x", callback, object_name="remove_button")

        return btn_remove

    def _create_time_edit_prog(self, day: Day, row: int, hour: int, minute: int):
        """
        Create QTimeEdit with values that present the hour

        :param day: Enum object that present the day
        :param row: Number row of the table
        :param hour: Number hour for the QTimeEdit
        :param minute: Number minute for the QTimeEdit
        """
        callback = lambda qtime: self.update_time_method(day, row, qtime)
        time_edit = self.create_time_edit(hour, minute, callback_item_clicked=callback, object_name="edit_time", disable_wheel_event=True, hide_button=True, display_format="HH:mm")

        return time_edit

    def _create_combo_prog_number(self, day: Day, row_num: int, prog_mum: str):
        """
        Create QComboBox with values that present the number of the program

        :param day: Enum object that present the day
        :param row_num: Number row of the table
        :param prog_mum: Number of the program
        """
        callback = lambda value: self.update_prog_number_method(day, row_num, value)
        combo_num_prog = self.create_combo(data=[str(i) for i in range(1, 33)], callback_text_changed=callback, set_value=prog_mum, disable_wheel_event=True, object_name="combo_num_prog")

        return combo_num_prog
    # ============================== Logic ============================== #
    def _clear_view(self) -> None:
        """
        Clear all the components in the view
        """
        self.clear_widget_from_layout([self.all_schedule_layout])
        self.table_list.clear()
        self.add_row_btn_list.clear()

    def copy_sunday(self, state) -> None:
        """
        Manage the flow of the coping the table of Sunday to Monday up to thursday

        :param state: State of the checkbox that present if Monday to thursday should be copied by Sunday
        """
        self.copy_sunday_method(state)
        self._disable_monday_to_thursday()
        self._disable_add_prog_btn()

    def _disable_monday_to_thursday(self) -> None:
        """
        Disable/Enable all the tables from Monday to Thursday
        """
        self.table_list[Day.MONDAY].setDisabled(self.check_box.isChecked())
        self.table_list[Day.TUESDAY].setDisabled(self.check_box.isChecked())
        self.table_list[Day.WEDNESDAY].setDisabled(self.check_box.isChecked())
        self.table_list[Day.THURSDAY].setDisabled(self.check_box.isChecked())

    def _disable_add_prog_btn(self) -> None:
        """
        Disable/Enable all the buttons that add programs to the table from Monday to Thursday
        """
        self.add_row_btn_list[Day.MONDAY].setDisabled(self.check_box.isChecked())
        self.add_row_btn_list[Day.TUESDAY].setDisabled(self.check_box.isChecked())
        self.add_row_btn_list[Day.WEDNESDAY].setDisabled(self.check_box.isChecked())
        self.add_row_btn_list[Day.THURSDAY].setDisabled(self.check_box.isChecked())

        # for btn in self.add_row_btn_list[1:5]:
        #     btn.setDisabled(self.check_box.isChecked())

