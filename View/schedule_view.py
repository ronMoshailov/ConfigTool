from PyQt6.QtCore import Qt, QTime
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QTimeEdit, QAbstractSpinBox, QHeaderView

from Utilities.style import schedule_panel_style
from View.base_view import BaseView


class ScheduleView(BaseView):
    def __init__(self):
        super().__init__()

        # Controller Methods
        self.remove_row_method          = None # working
        self.add_row_method             = None # working
        self.set_prog_number_method     = None # working
        self.copy_sunday_method         = None
        # self.set_new_cells_method       = None

        # Root
        self._create_root()

        # Data
        self.table_list = []
        self.add_row_btn_list = []

        # Style
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setStyleSheet(schedule_panel_style)
        self.setObjectName("RootWidget")

        # Self
        self.setLayout(self.root_layout)
        self.hide()

    def show_view(self, data: list[dict], is_copy_sunday:bool=False):
        """
        This method clear the view and rebuild it with the data
        :param data: list of dictionaries that hold the data from the controller
        """
        # clear the tables
        self.clear_widget_from_layout([self.all_schedule_layout])
        self.table_list.clear()
        self.add_row_btn_list.clear()

        # Build the tables
        for idx in range(7):

            tbl = self._create_table()      # create table
            self.table_list.append(tbl)     # create table

            container = self._create_container(idx, tbl)    # create container
            self.all_schedule_layout.addWidget(container)   # add container to layout

        self._fill_table(data)                                      # fill table with values

        if is_copy_sunday:
            self._disable_monday_to_thursday()
            self._disable_add_prog_btn()

        self.show()

    # ============================== Layout ============================== #
    def _create_root(self):
        """
        This method create the root widget of the window
        """
        # Schedule Layout
        self.all_schedule_layout = self.create_h_layout()

        # Button Layout
        self.bottom_layout = self.create_h_layout()
        callback = self.copy_sunday
        self.check_box = self.create_checkbox(name = "ראשון עד חמישי", callback_clicked=callback, object_name="check_box")
        self.bottom_layout.addWidget(self.check_box, alignment=Qt.AlignmentFlag.AlignCenter)
        bottom_widget = self.create_widget(layout=self.bottom_layout, object_name="bottom_widget")

        # Root Layout
        self.root_layout = self.create_v_layout()
        self.root_layout.addLayout(self.all_schedule_layout)
        self.root_layout.addWidget(bottom_widget)

    def _create_table(self):
        """
        Create the table with no values

        :return: Table QTableWidget
        """
        tbl = self.create_table(row_count=0, column_count=3, vertical_header=False)
        tbl.setObjectName("tbl")                                                # Set object name
        tbl.setHorizontalHeaderLabels(["", "שעה", "מס' תוכנית"])                # Set headers
        tbl.setColumnWidth(0, 10)                                  # Set width
        tbl.setColumnWidth(1, 65)                                  # Set width
        tbl.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        return tbl

    def _create_container(self, table_num: int, tbl):
        """
        This method initialize column that contain the elements (no values of the elements).

        :param table_num: number of the table
        :return: column widget, table widget
        """
        #
        title = self._create_title(table_num)
        btn_add = self._create_add_prog_btn(table_num)
        self.add_row_btn_list.append(btn_add)

        # container
        container = self.create_widget(object_name="column_wrap")
        container_layout = self.create_v_layout([title, tbl])
        container_layout.addWidget(btn_add, alignment=Qt.AlignmentFlag.AlignHCenter)
        container.setLayout(container_layout)

        return container

    def _fill_table(self, data: list[dict]):
        """
        This method fill the table with all the schedules of this day

        :param table_num: number of the table
        :param table: Table QTableWidget
        :return: None
        """
        for sample in data:
            table_num = sample["table_num"]
            table = self.table_list[table_num]
            channels = sample["channels"]

            for row, ch in enumerate (channels):
                self.add_row_to_table(table)

                btn_remove      = self._create_remove_prog_btn(table_num, row)
                time_edit       = self._create_time_edit_prog(ch["hour"], ch["minute"])
                combo_num_prog  = self._create_combo_prog_number(table_num, row, str(ch["prog_num"]))

                table.setCellWidget(row, 0, btn_remove)
                table.setCellWidget(row, 1, time_edit)
                table.setCellWidget(row, 2, combo_num_prog)

    def _create_title(self, table_num):
        day = {0: "ראשון", 1: "שני", 2: "שלישי", 3: "רביעי", 4: "חמישי", 5: "שישי", 6: "שבת"}.get(table_num, "לא קיים")
        title = self.create_label(f"{day}", object_name="title", center=True) # title

        return title

    def _create_add_prog_btn(self, table_num):
        callback = lambda _, tbl_num=table_num: self.add_row_method(tbl_num)
        btn_add = self.create_button(text = "הוסף שורה", callback_clicked=callback, object_name="add_row_button")
        return btn_add

    def _create_remove_prog_btn(self, table_num, row_num):
        callback = lambda tbl_num=table_num, r=row_num: self.remove_row_method(tbl_num, r)
        btn_remove = self.create_button("x", callback, object_name="remove_button")

        return btn_remove

    def _create_time_edit_prog(self, hour, minute):
        time_edit = self.create_time_edit(hour, minute, object_name="edit_time", disable_wheel_event=True, hide_button=True, display_format="HH:mm")

        return time_edit

    def _create_combo_prog_number(self, table_num, row_num, prog_mum):
        callback = lambda value, tbl_num=table_num, r=row_num: self.set_prog_number_method(tbl_num, r, value)
        combo_num_prog = self.create_combo(data=[str(i) for i in range(1, 33)], callback_text_changed=callback, set_value=prog_mum, disable_wheel_event=True, object_name="combo_num_prog")

        return combo_num_prog
    # ============================== Logic ============================== #
    def copy_sunday(self, state):
        self.copy_sunday_method(state)
        self._disable_monday_to_thursday()
        self._disable_add_prog_btn()

    def _disable_monday_to_thursday(self):
        for table in self.table_list[1:5]:
            table.setDisabled(self.check_box.isChecked())

    def _disable_add_prog_btn(self):
        for btn in self.add_row_btn_list[1:5]:
            btn.setDisabled(self.check_box.isChecked())

# def _toggle_button(self):
    #     self.toggle_copy_sunday_method()
    #     self.is_copy_sunday = not self.is_copy_sunday
    #     # self._enable_mon_thu()

    # def _enable_mon_thu(self):
    #     pass
    #     self.check_box.setChecked(self.is_copy_sunday)
    #
    #     for table in self.table_list[1:5]:
    #         table.setDisabled(self.check_box.isChecked())
    #

    # def update_schedule(self, is_copy_sunday, table_list):
    #     """
    #     This method update the model with the new data
    #     """
    #     # check data
    #     if not self._check_time(table_list):
    #         return
    #
    #     # save data
    #     self.is_copy_sunday     = is_copy_sunday
    #     data_list               = []
    #
    #     for idx, table in enumerate(table_list):
    #         if 1 <= idx <= 4 and self.is_copy_sunday:
    #             for row_num in range(table_list[0].rowCount()):
    #                 # get time
    #                 time_edit = table_list[0].cellWidget(row_num, 1)
    #                 hours = time_edit.time().hour()
    #                 minutes = time_edit.time().minute()
    #
    #                 # get number program
    #                 combo = table_list[0].cellWidget(row_num, 2)
    #                 num_prog = int(combo.currentText())
    #                 data_list.append((hours, minutes, num_prog))
    #             self.set_new_cells_method(idx, data_list)
    #             data_list.clear()
    #         else:
    #             for row_num in range(table_list[idx].rowCount()):
    #                 # get time
    #                 time_edit = table_list[idx].cellWidget(row_num, 1)
    #                 hours = time_edit.time().hour()
    #                 minutes = time_edit.time().minute()
    #
    #                 # get number program
    #                 combo = table_list[idx].cellWidget(row_num, 2)
    #                 num_prog = int(combo.currentText())
    #                 data_list.append((hours, minutes, num_prog))
    #             self.set_new_cells_method(idx, data_list)
    #             data_list.clear()
    #
    #     self.show_view()
    #     self.show_message("העדכון הצליח")

    # ============================== Validation ============================== #
    # def _check_time(self, table_list):
    #     """
    #     This method check if the logic of the time is valid
    #     """
    #     for idx, table in enumerate (table_list):      # for each table
    #
    #         prev = None                     # reset
    #         current = None                  # reset
    #         row_count = table.rowCount()    # get row count
    #
    #         for row in range(row_count):                    # for each row in table
    #             prev = current
    #             current = table.cellWidget(row, 1).time()
    #
    #             # if first iteration or if last iteration
    #             if prev is None or current is None:
    #                 continue
    #
    #             # compare
    #             if current <= prev:
    #                 self.show_error(f"יש בעיה עם הזמנים בטבלה מספר {idx + 1}")
    #                 return False
    #     return True

