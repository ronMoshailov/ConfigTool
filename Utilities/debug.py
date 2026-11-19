from PyQt6.QtWidgets import QTextEdit, QDialog, QVBoxLayout

from Utilities.enums import MoveType, DetectorType, TrafficColor, Day
from Utilities.variables import Var


class Debug:
    def __init__(self):
        pass

    @staticmethod
    # def print_all(model_dict, view):
    #     """
    #     This method prints all the data for the window.
    #     :return: None
    #     """
    #     if not Var.IS_INITIALIZED:
    #         return
    #
    #     out = ["\n============================== App =============================="]
    #     out.append(f"Var.AUTHORITY: {Var.AUTHORITY.value}")
    #
    #     out.append("\n============================== Moves ==============================")
    #     if model_dict["move"].is_empty():
    #         out.append(f"Moves model is empty!!!!!")
    #     else:
    #         for move in model_dict["move"].all_moves:
    #             out.append(
    #                 f"name: {move.name:<5}, move_type: {move.type:<25}, is_main: {move.is_main:<8}, min_green: {move.min_green:<3}")
    #
    #     out.append("\n============================== Settings ==============================")
    #     if model_dict["settings"].is_empty():
    #         out.append(f"Settings model is empty!!!!!")
    #     else:
    #         junction_num = model_dict["settings"].junction_num
    #         junction_name = model_dict["settings"].junction_name
    #         version = model_dict["settings"].version
    #         first_ext = model_dict["settings"].first_ext
    #
    #         out.append(f"junction_num: {junction_num:<5}\n")
    #         out.append(f"junction_name: {junction_name:<25}\n")
    #         out.append(f"version: {version:<8}\n")
    #         out.append(f"first_ext: {first_ext:<3}\n")
    #
    #         for h in model_dict["settings"].history:
    #             date, author = h
    #             out.append(f"date: {date:<5}, author: {author:<25}")
    #
    #     out.append("\n============================== Matrix ==============================")
    #     if model_dict["matrix"].is_empty():
    #         out.append(f"Matrix model is empty!!!!!")
    #     else:
    #         for cell in model_dict["matrix"].all_cells:
    #             out.append(f"out: {cell.move_out:<5}, in: {cell.move_in:<5}, wait: {cell.wait_time:<5}")
    #
    #     out.append("\n============================== SK ==============================")
    #     if model_dict["sk"].is_empty():
    #         out.append(f"SK model is empty!!!!!")
    #     else:
    #         for sk_card in model_dict["sk"].sk_list:
    #             out.append(f"----------------------------- sk:{sk_card.card_number} -----------------------------")
    #             for channel in sk_card.all_channels:
    #                 out.append(
    #                     f"name: {channel.name:<10}, color: {channel.color:<25}, channel: {channel.channel:<10}, is_comment: {channel.is_comment}")
    #             out.append("")
    #
    #     out.append("\n============================== Detector ==============================")
    #     if model_dict["detector"].is_empty():
    #         out.append(f"Detector model is empty!!!!!")
    #     else:
    #         for detector in model_dict["detector"].all_detectors:
    #             out.append(
    #                 f"var_name: {detector.var_name:<5}, class_name: {detector.class_name:<10}, datector_name: {detector.datector_name:<5}, move_name: {detector.move_name:<10}, ext_unit: {detector.ext_unit:<10}")
    #
    #     out.append("\n============================== Schedule ==============================")
    #     if model_dict["schedule"].is_empty():
    #         out.append(f"Schedule model is empty!!!!!")
    #     else:
    #         for schedule_table in model_dict["schedule"].all_schedule_tables:
    #             out.append(f"----- table: {schedule_table.table_num} -----")
    #             for cell in schedule_table.cell_list:
    #                 out.append(f"hour: {cell.hour:<5}, minute: {cell.minute:<5}, program_num: {cell.prog_num:<5}")
    #
    #     out.append("\n============================== Image ==============================")
    #     if model_dict["image"].is_empty():
    #         out.append(f"Image model is empty!!!!!")
    #     else:
    #         for image in model_dict["image"].all_images:
    #             if image.image_name == 'A':
    #                 out.append(
    #                     f"name: {image.image_name:<5}, number: {image.image_num:<5}, skeleton: {image.skeleton:<5}, is_police: {image.is_police:<5}")
    #             else:
    #                 out.append(
    #                     f"name: {image.image_name:<5}, number: {image.image_num:<5}, skeleton: {image.skeleton:<5}, sp: {image.sp:<5}, is_police: {image.is_police:<5}")
    #             move_str = ", ".join(image.move_names_list)
    #             out.append(f"moves: {move_str}\n")
    #
    #     # out.append("\n============================== Phue ==============================")
    #     # if model_dict["phue"].is_empty():
    #     #     out.append(f"Phue model is empty!!!!!")
    #     # else:
    #     #     for phue in model_dict["phue"].all_phue:
    #     #         out.append(f"{phue.image_out:<4} → {phue.image_in:<4}, length: {phue.length:<3}")
    #     #         for tran in phue.transitions:
    #     #             out.append(f"move: {tran.move_name:<4}, state: {tran.state:<5}, duration: {tran.duration:<5}")
    #     #         out.append("")
    #     #
    #     # out.append("\n============================== Parameters ==============================")
    #     # if model_dict["parameters_ta"].is_empty():
    #     #     out.append(f"Parameters TA model is empty!!!!!")
    #     # else:
    #     #     for parameter in model_dict["parameters_ta"].parameters:
    #     #         out.append(f"Program number: {parameter.program_number:<4}")
    #     #         min_str = ""
    #     #         for min_param in parameter.min_list:
    #     #             min_str += f"{min_param:<4}"
    #     #         out.append(f"Min: {min_str}")
    #     #         max_str = ""
    #     #         for max_param in parameter.max_list:
    #     #             max_str += f"{max_param:<4}"
    #     #         out.append(f"Max: {max_str}")
    #     #         type_str = ""
    #     #         for type_param in parameter.type_list:
    #     #             type_str += f"{type_param:<4}"
    #     #         out.append(f"Type: {type_str}")
    #     #
    #     #         out.append(f"str: {parameter.str:<4}")
    #     #         out.append(f"cycle: {parameter.cycle:<4}")
    #     #         out.append("")
    #
    #     text_to_show = "\n".join(out)
    #
    #     # create window for the data
    #     dialog = QDialog(view)
    #     dialog.setWindowTitle("Print All Output")
    #     dialog.resize(800, 600)
    #
    #     text_edit = QTextEdit()
    #     text_edit.setReadOnly(True)
    #     text_edit.setText(text_to_show)
    #
    #     layout = QVBoxLayout()
    #     layout.addWidget(text_edit)
    #
    #     dialog.setLayout(layout)
    #     dialog.exec()

    @staticmethod
    def add_samples(controllers_dict):
        if not Var.IS_PRODUCTION:
            Var.IS_DEBUGGING = True
            print("Start debugging")
            controllers_dict["move"].add_move_debug("k1", MoveType.T , False , 1)
            controllers_dict["move"].add_move_debug("k2", MoveType.TF, True  , 2)
            controllers_dict["move"].add_move_debug("k3", MoveType.T , False , 3)
            controllers_dict["move"].add_move_debug("pa", MoveType.P , True  , 4)
            controllers_dict["move"].add_move_debug("pb", MoveType.P , False , 5)
            controllers_dict["move"].add_move_debug("Bc", MoveType.B , True  , 0)

            controllers_dict["matrix"].add_cell_debug("k1", "k2" , "3")
            controllers_dict["matrix"].add_cell_debug("k1", "k3" , "6")
            controllers_dict["matrix"].add_cell_debug("k1", "pa" , "2")
            controllers_dict["matrix"].add_cell_debug("k2", "k1" , "5")
            controllers_dict["matrix"].add_cell_debug("k2", "pb" , "2")
            controllers_dict["matrix"].add_cell_debug("k3", "k1" , "7")
            controllers_dict["matrix"].add_cell_debug("k3", "pa" , "4")
            controllers_dict["matrix"].add_cell_debug("pa", "k1" , "1")
            controllers_dict["matrix"].add_cell_debug("pa", "k3" , "2")
            controllers_dict["matrix"].add_cell_debug("pb", "k2" , "3")

            controllers_dict["sk"].add_sk_card_debug()
            controllers_dict["sk"].add_sk_card_debug()

            controllers_dict["sk"].set_channel_debug(1,  1, "k1" , TrafficColor.RED    , False)
            controllers_dict["sk"].set_channel_debug(1,  2, "k1" , TrafficColor.YELLOW , False)
            controllers_dict["sk"].set_channel_debug(1,  3, "k1" , TrafficColor.GREEN  , False)
            controllers_dict["sk"].set_channel_debug(1,  4, "k2" , TrafficColor.RED    , True)
            controllers_dict["sk"].set_channel_debug(1,  5, "k2" , TrafficColor.YELLOW , True)
            controllers_dict["sk"].set_channel_debug(1,  6, "k2" , TrafficColor.GREEN  , True)
            controllers_dict["sk"].set_channel_debug(1,  7, "k3" , TrafficColor.RED    , False)
            controllers_dict["sk"].set_channel_debug(1,  8, "k3" , TrafficColor.YELLOW , False)
            controllers_dict["sk"].set_channel_debug(1,  9, "k3" , TrafficColor.GREEN  , False)
            controllers_dict["sk"].set_channel_debug(1, 10, "pa" , TrafficColor.RED    , False)
            controllers_dict["sk"].set_channel_debug(1, 11, "pa" , TrafficColor.GREEN  , False)
            controllers_dict["sk"].set_channel_debug(1, 12, "Bc" , TrafficColor.YELLOW , False)
            controllers_dict["sk"].set_channel_debug(2,  1, "pb" , TrafficColor.RED    , False)
            controllers_dict["sk"].set_channel_debug(2,  2, "pb" , TrafficColor.GREEN  , False)

            controllers_dict["detector"].add_detector_debug("d_1" , DetectorType.D , "D1" , "k1", 0)
            controllers_dict["detector"].add_detector_debug("e_1" , DetectorType.E , "E1" , "k1", 1)
            controllers_dict["detector"].add_detector_debug("de_2", DetectorType.DE, "DE2", "k2", 2)
            controllers_dict["detector"].add_detector_debug("tp_a", DetectorType.TP, "TPa", "pa", 0)

            controllers_dict["schedule"].insert_new_cells_debug(Day.SUNDAY   , [( 0,  0, 1), ( 2, 20, 2), ( 4,  0, 3), ( 8, 30, 4), (12,  0, 5), (16, 40, 6), (20,  0, 7), (22,  0, 8)])
            controllers_dict["schedule"].insert_new_cells_debug(Day.FRIDAY   , [( 1, 10, 1), ( 2, 20, 3), ( 3, 30, 5), ( 4, 40, 7), (5, 50, 9)])
            controllers_dict["schedule"].insert_new_cells_debug(Day.SATURDAY , [( 0,  0, 1), ( 1, 20, 3), ( 2, 40, 2), ( 3,  0, 1)])

            controllers_dict["image"].add_image_debug("A")
            controllers_dict["image"].add_image_debug("B")
            controllers_dict["image"].add_image_debug("C")

            controllers_dict["phue"].add_phue_debug("A", "B")
            controllers_dict["phue"].add_phue_debug("B", "C")
            controllers_dict["phue"].add_phue_debug("C", "A")

            controllers_dict["phue"].add_transition_debug("A", "B", "k1")
            controllers_dict["phue"].add_transition_debug("A", "B", "k2")
            controllers_dict["phue"].add_transition_debug("B", "C", "k1")
            controllers_dict["phue"].add_transition_debug("B", "C", "k2")
            controllers_dict["phue"].add_transition_debug("B", "C", "k3")
            controllers_dict["phue"].add_transition_debug("B", "C", "pa")
            controllers_dict["phue"].add_transition_debug("C", "A", "k1")
            controllers_dict["phue"].add_transition_debug("C", "A", "k2")
            controllers_dict["phue"].add_transition_debug("C", "A", "pa")

            controllers_dict["io24"].add_io_card_debug()

            controllers_dict["io64"].update_channel(1, "RM_Gr1")
            controllers_dict["io64"].update_channel(2, "RM_Gr2")

            print("End debugging")
            Var.IS_DEBUGGING = False


    def print_selected_text(self):
        return lambda text: print(text)
