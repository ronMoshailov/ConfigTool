# import Utilities
#
# from Utilities.variables import Var
# from docx import Document
# from datetime import datetime
#
# from Managers.files_code_manager import FilesCodeManager
#
#
# class WriteDataManager:
#     # ============================================================================== #
#     # ---------------------------------- Settings ---------------------------------- #
#     # ============================================================================== #
#     @staticmethod
#     def get_settings_code_init_ta(path, model_dict):
#         code = []
#         with open(path, 'r', encoding='utf-8') as file:
#             for line in file:
#                 if "write settings here" in line:
#                     code.append(f"\tpublic static String anlagenName = \"{model_dict['junction_num']}\";\n")
#                     code.append(f"\tpublic static String tk1Name     = \"{model_dict['junction_name']}\";\n")
#                     code.append(f"\tpublic static String version     = \"{model_dict['version']}\";\n")
#                     code.append("\tpublic static String[] versions = {\n")
#                     for date, author in model_dict['history']:
#                         code.append(f"\t\t\"{date} - {author}\",\n")
#                     code[-1] = code[-1][:-2]
#                     code.append("\n};\n")
#                     continue
#                 code.append(line)
#         return code
#
#     @staticmethod
#     def get_settings_code_init_jerusalem(path, model_dict):
#         code = []
#         with open(path, 'r', encoding='utf-8') as file:
#             for line in file:
#                 if "write settings here" in line:
#
#                     date, author = model_dict['history'][-1]
#
#                     code.append(f"\tpublic static String anlagenName = \"{model_dict['junction_num']}\";\n")
#                     code.append(f"\tpublic static String tk1Name     = \"{model_dict['junction_name']}\";\n")
#                     code.append(f"\tpublic static String version     = \"{model_dict['version']}\";\n")
#                     code.append(f"\tpublic static String date        = \"{date}\";\n")
#                     code.append(f"\tpublic static String editor      = \"{author}\";\n")
#                     continue
#                 code.append(line)
#         return code
#
#     @staticmethod
#     def get_settings_code_init_maatz_falcon(path, model_dict):
#         code = []
#         with open(path, 'r', encoding='utf-8') as file:
#             for line in file:
#                 if "write settings here" in line:
#
#                     date, author = model_dict['history'][-1]
#
#                     code.append(f"\tpublic static String anlagenName = \"{model_dict['junction_num']}\";\n")
#                     code.append(f"\tpublic static String tk1Name     = \"{model_dict['junction_name']}\";\n")
#                     code.append(f"\tpublic static String version     = \"{model_dict['version']}\";\n")
#                     code.append(f"\tpublic static String revision    = \"28/01/2025\";\n")
#                     code.append(f"\tpublic static String date        = \"{date}\";\n")
#                     code.append(f"\tpublic static String editor      = \"{author}\";\n")
#                     code.append("\n};\n")
#                     continue
#                 code.append(line)
#         return code
#
#
#     # ============================================================================== #
#     # ------------------------------------ Moves ----------------------------------- #
#     # ============================================================================== #
#     @staticmethod
#     def get_moves_code_tk1_ta(path, all_moves_names):
#         code = []
#
#         with open(path, 'r', encoding='utf-8') as file:
#             for line in file:
#                 if "write moves here" in line:
#                     cars_line = "\tpublic Move "
#                     pedestrians_line = "\tpublic Move "
#                     blinkers_line = "\tpublic Move "
#                     moves_dictionary = {"k": [], "p": [], "B": []}
#
#                     # build the dictionary
#                     for name in all_moves_names:
#                         moves_dictionary[name[0]].append(name)
#
#                     # create the line of the traffic lights moves
#                     for item in moves_dictionary["k"]:
#                         cars_line += f"{item}, "
#                     cars_line = cars_line[:-2] + ";  // traffic\n"
#
#                     # create the line of the pedestrian moves
#                     for item in moves_dictionary["p"]:
#                         pedestrians_line += f"{item}, "
#                     pedestrians_line = pedestrians_line[:-2] + "; // pedestrians\n"
#
#                     # create the line of the Blinkers moves
#                     for item in moves_dictionary["B"]:
#                         blinkers_line += f"{item}, "
#                     blinkers_line = blinkers_line[:-2] + ";	// blinkers\n"
#
#                     # append the lines of the moves to the code
#                     if not moves_dictionary["k"] == []:
#                         code.append(cars_line)
#                     if not moves_dictionary["p"] == []:
#                         code.append(pedestrians_line)
#                     if not moves_dictionary["B"] == []:
#                         code.append(blinkers_line)
#                     continue
#
#                 # append line that are not related to moves
#                 code.append(line)
#
#         # return the code
#         return code
#
#     @staticmethod
#     def get_moves_code_tk1_jerusalem(path, all_moves_names):
#         return WriteDataManager.get_moves_code_tk1_ta(path, all_moves_names)
#
#     @staticmethod
#     def get_moves_code_tk1_maatz_falcon(path, all_moves_names):
#         code = []
#
#         with open(path, 'r', encoding='utf-8') as file:
#             for line in file:
#                 if "write moves here" in line:
#                     cars_line = "\tpublic Move "
#                     pedestrians_line = "\tpublic Move "
#                     blinkers_line = "\tpublic Move "
#                     moves_dictionary = {"k": [], "p": [], "B": []}
#
#                     # build the dictionary
#                     for name in all_moves_names:
#                         moves_dictionary[name[0]].append(name)
#
#                     # create the line of the traffic lights moves
#                     for item in moves_dictionary["k"]:
#                         cars_line += f"{item}, "
#                     cars_line = cars_line[:-2] + ";\n"
#
#                     # create the line of the pedestrian moves
#                     for item in moves_dictionary["p"]:
#                         pedestrians_line += f"{item}, "
#                     pedestrians_line = pedestrians_line[:-2] + ";\n"
#
#                     # create the line of the Blinkers moves
#                     for item in moves_dictionary["B"]:
#                         blinkers_line += f"{item}, "
#                     blinkers_line = blinkers_line[:-2] + ";\n"
#
#                     # append the lines of the moves to the code
#                     if not moves_dictionary["k"]:
#                         code.append("\t// Moves (signal groups)\n")
#                         code.append("\t// Traffic moves: vehicles, LRTs, BRTs, bicycles\n")
#                         code.append("//\tpublic Move k1, k2, k3, k4;\n")
#                     else:
#                         code.append("\t// Moves (signal groups)\n")
#                         code.append("\t// Traffic moves: vehicles, LRTs, BRTs, bicycles\n")
#                         code.append(cars_line)
#
#                     if not moves_dictionary["p"]:
#                         code.append("\t// Pedestrians\n")
#                         code.append("//\tpublic Move pa, pb, pc, pd, pe, pf, pg, ph, pi;\n")
#                     else:
#                         code.append("\t// Pedestrians\n")
#                         code.append(pedestrians_line)
#
#                     if not moves_dictionary["B"]:
#                         code.append("\t// Blinkers (regular and conditional) (FFTs should not be defined in here)\n")
#                         code.append("//\tpublic Move Be, Bg, Bi;\n")
#                     else:
#                         code.append("\t// Blinkers (regular and conditional) (FFTs should not be defined in here)\n")
#                         code.append(blinkers_line)
#                     continue
#
#                 # append line that are not related to moves
#                 code.append(line)
#
#         # return the code
#         return code
#
#     @staticmethod
#     def get_moves_code_init_tk1_ta(path, all_moves, is_maatz_falcon=False):
#         all_moves_names = [m.name for m in all_moves]
#         code = []
#
#         with open(path, 'r', encoding='utf-8') as file:
#             for line in file:
#                 if "write moves here" in line:
#                     car_lines = []
#                     pedestrians_lines = []
#                     blinkers_lines = []
#                     moves_dictionary = {"k": [], "p": [], "B": []}
#
#                     # Get all moves names
#                     for name in all_moves_names:
#                         moves_dictionary[name[0]].append(name)
#
#                     for move in all_moves:
#                         # calc min green
#                         min_green = move.min_green
#
#                         line = ""
#                         line += f"\t\ttk.{move.name}"
#                         line += " " * (12 - (len(line)))
#                         move_name = move.name if move.name.startswith("B") else move.name[1:]
#                         line += f"=  new Move(   tk    , \"_{move_name}\""
#                         line += " " * (42 - (len(line)))
#                         line += f", MoveType.{move.type}"
#                         line += " " * (72 - (len(line)))
#                         line += ",     "
#                         if min_green >= 10:
#                             line += f"{min_green}"
#                         else:
#                             line += f" {min_green}"
#                         line += " ,   0 , "
#                         if move.is_main:
#                             line += "true "
#                         else:
#                             line += "false"
#
#                         if is_maatz_falcon:
#                             line += " , false "
#
#                         line += ");\n"
#
#                         if move.name.startswith("k"):
#                             car_lines.append(line)
#                         elif move.name.startswith("p"):
#                             pedestrians_lines.append(line)
#                         else:
#                             blinkers_lines.append(line)
#
#                     code.extend(car_lines)
#                     code.append("\n")
#                     code.extend(pedestrians_lines)
#                     code.append("\n")
#                     code.extend(blinkers_lines)
#                     continue
#                 code.append(line)
#         return code
#
#     @staticmethod
#     def get_moves_code_init_tk1_jerusalem(path, all_moves):
#         return WriteDataManager.get_moves_code_init_tk1_ta(path, all_moves)
#
#     @staticmethod
#     def get_moves_code_init_tk1_maatz_falcon(path, all_moves):
#         return WriteDataManager.get_moves_code_init_tk1_ta(path, all_moves, is_maatz_falcon=True)
#
#     # ============================================================================== #
#     # ----------------------------------- Matrix ----------------------------------- #
#     # ============================================================================== #
#     @staticmethod
#     def get_matrix_code_init_tk1_ta(path, all_cells, is_maatz_falcon=False):
#         code = []
#
#
#
#         with open(path, 'r', encoding='utf-8') as file:
#             for line in file:
#                 if "write matrix here" in line:
#                     if all_cells == []:
#                         code.append(f"//\t\tThe length of all_cells is {len(all_cells)}")
#                         continue
#
#                     tuple_list = []
#                     line = ""
#                     all_cells = all_cells
#                     prev_start = all_cells[0].move_out
#
#                     for cell in all_cells:
#                         if (cell.move_out, cell.move_in) in tuple_list:
#                             continue
#                         if prev_start != cell.move_out:
#                             code.append("\n")
#                         if is_maatz_falcon:
#                             line += "\t\tsetMatrixConflict( tk  , "
#                         else:
#                             line += "\t\ttk.zwz.setzeZwz( "
#                         line += f"tk.{cell.move_out}"
#                         line += " " * (26 - len(line))  # add spaces
#                         line += f", tk.{cell.move_in}"
#                         line += " " * (37 - len(line))  # add spaces
#                         line += f", "
#                         if cell.wait_time == '':
#                             continue
#                         time = int(cell.wait_time)
#                         # if get_move_type(cell.move_out) == "Traffic_Flashing":
#                         #     time += 3
#
#                         if time >= 10:
#                             line += f"   {time}"
#                         else:
#                             line += f"    {time}"
#                         line += "    ,  "
#
#                         # add opposite
#                         for c in all_cells:
#                             if c.move_in == cell.move_out and c.move_out == cell.move_in:
#                                 time = int(c.wait_time)
#                                 # if get_move_type(c.move_out) == "Traffic_Flashing":
#                                 #     time += 3
#                                 if time >= 10:
#                                     line += f"{time}"
#                                 else:
#                                     line += f" {time}"
#                                 tuple_list.append((c.move_out, c.move_in))
#                                 break
#                         line += " );\n"
#
#                         code.append(line)
#                         prev_start = cell.move_out
#                         line = ""
#                     continue
#                 code.append(line)
#         return code
#
#     @staticmethod
#     def get_matrix_code_init_tk1_jerusalem(path, all_cells):
#         return WriteDataManager.get_matrix_code_init_tk1_ta(path, all_cells)
#
#     @staticmethod
#     def get_matrix_code_init_tk1_maatz_falcon(path, all_cells):
#         return WriteDataManager.get_matrix_code_init_tk1_ta(path, all_cells, is_maatz_falcon=True)
#
#     # ============================================================================== #
#     # ------------------------------------- SK ------------------------------------- #
#     # ============================================================================== #
#     @staticmethod
#     def create_sk_init_code(path, sk_list):
#         code = []
#         # update tk1.java file
#         with open(path, 'r', encoding='utf-8') as f:
#             lines = f.readlines()
#
#         for line in lines:
#             if "write sk cards here" in line:
#                 for idx, card in enumerate(sk_list):
#                     code.append(f"\t\tSK24 sk{idx + 1} = new SK24(cardsIndex++, (HwTeilknoten)Var.hwTk1);\n")
#                     continue
#
#             if "write sk channels here" in line:
#                 for sk_card in sk_list:
#                     card_num = sk_card.card_number
#                     all_channels = sk_card.all_channels
#                     for channel in all_channels:
#                         if not channel.name:
#                             continue
#                         line = ""
#                         color_mapping = {"hwRed200": "lred", "hwAmber200": "lamber", "hwGreen200": "lgreen"}
#                         line += f"\t\tnew SchaltKanal(Var.tk1.{channel.name}"
#                         line += " " * (33 - len(line))
#                         line += f", Move.{color_mapping[channel.color]}"
#                         line += " " * (51 - len(line))
#                         line += f", {channel.color}"
#                         line += " " * (63 - len(line))
#                         line += f", Hw.HF, sk{card_num},"
#                         line += " " * (33 - len(line))
#                         if channel.channel >= 10:
#                             line += f"{channel.channel}, Hw.SK);\n"
#                         else:
#                             line += f" {channel.channel}, Hw.SK);\n"
#
#                         if channel.is_comment:
#                             line = "//" + line
#
#                         code.append(line)
#                     code.append("\n")
#                 continue
#
#             code.append(line)
#         return code
#
#     # ============================================================================== #
#     # ------------------------------------- IO24 ----------------------------------- #
#     # ============================================================================== #
#     @classmethod
#     def create_io24_code(cls, path, io_list):
#         code = []
#         # update tk1.java file
#         with open(path, 'r', encoding='utf-8') as f:
#             lines = f.readlines()
#
#         for line in lines:
#             if "write io cards here" in line:
#                 for i in range(len(io_list)):
#                     code.append(f"\t\tIO24 io{i + 1} = new IO24(cardsIndex++);\n")
#                     continue
#
#             if "write io channels here" in line:
#                 for io_card in io_list:
#                     card_num = io_card.card_number
#                     all_channels = io_card.all_channels
#                     for channel in all_channels:
#                         if not channel.name:
#                             continue
#
#                         line = ""
#                         line += f"\t\tnew IoKanal({channel.name}"
#                         line += " " * (33 - len(line))
#                         line += f", io{card_num}"
#                         line += " " * (51 - len(line))
#                         line += f", {channel.channel}"
#                         line += f");\n"
#                         if channel.is_comment:
#                             line = "//" + line
#
#                         code.append(line)
#                     code.append("\n")
#                 continue
#
#             code.append(line)
#         return code
#
#     # ============================================================================== #
#     # ---------------------------------- Detectors --------------------------------- #
#     # ============================================================================== #
#     @staticmethod
#     def get_detectors_code_init_tk1_ta(path, all_detectors, is_jerusalem=False):
#         code = []
#         with open(path, 'r', encoding='utf-8') as file:
#             for line in file:
#                 if "write detectors here" in line:
#                     for detector in all_detectors:
#                         line = ""
#                         line += f"\t\ttk.{detector.var_name}"  # add code
#                         line += " " * (12 - len(line))  # add spaces
#                         line += f"= new {detector.class_name}"  # add code
#                         line += " " * (28 - len(line))  # add spaces
#                         line += f"( \"{detector.datector_name}\""  # add code
#                         line += " " * (38 - len(line))  # add spaces
#                         line += f", tk.{detector.move_name}"  # add code
#                         line += " " * (46 - len(line))  # add spaces
#                         if is_jerusalem:
#                             line += ", false   , true        , true );\n"  # add code
#                         else:
#                             line += ", true    , true        , true );\n"  # add code
#                         code.append(line)
#                     continue
#                 code.append(line)
#         return code
#
#     @staticmethod
#     def get_detectors_code_init_tk1_jerusalem(path, all_detectors):
#         return WriteDataManager.get_detectors_code_init_tk1_ta(path, all_detectors, is_jerusalem=True)
#
#     @staticmethod
#     def get_detectors_code_init_tk1_maatz_falcon(path, all_detectors):
#         code = []
#         with open(path, 'r', encoding='utf-8') as file:
#             for line in file:
#                 if "write detectors here" in line:
#                     for detector in all_detectors:
#                         idx = 1
#
#                         line = ""
#                         ############
#                         # tk.e_1   = new EDetector   ( "E1"   , tk.k1 , NetiveiIsraelParameters.PARAM_DM_EX_DET_01);
#                         ##########
#                         line += f"\t\ttk.{detector.var_name}"  # add code
#                         line += " " * (11 - len(line))  # add spaces
#                         line += f"= new {detector.class_name}"  # add code
#                         line += " " * (28 - len(line))  # add spaces
#                         line += f"( \"{detector.datector_name}\""  # add code
#                         line += " " * (38 - len(line))  # add spaces
#                         line += f", tk.{detector.move_name}"  # add code
#                         line += " " * (46 - len(line))  # add spaces
#                         if idx < 10:
#                             line += f", NetiveiIsraelParameters.PARAM_DM_EX_DET_0{idx});\n"  # add code
#                         else:
#                             line += f", NetiveiIsraelParameters.PARAM_DM_EX_DET_{idx});\n"  # add code
#                         idx += 1
#                         code.append(line)
#                     continue
#                 code.append(line)
#         return code
#
#     @staticmethod
#     def get_detectors_code_tk1_ta(path, all_d_detectors, all_e_detectors, all_de_detectors, all_tp_detectors, all_q_detectors):
#         code = []
#
#         with open(path, 'r', encoding='utf-8') as file:
#             for line in file:
#                 if "write detectors here" in line:
#                     # DDETECTOR
#                     if len(all_d_detectors) > 0:
#                         line = "\t"
#                         line += "public DDetector "
#                         for detector in all_d_detectors:
#                             line += f"{detector.var_name}, "
#                         line = line[:-2]
#                         line += ";\n"
#                         code.append(line)
#
#                     # EDETECTOR
#                     if len(all_e_detectors) > 0:
#                         line = "\t"
#                         line += "public EDetector "
#                         for detector in all_e_detectors:
#                             line += f"{detector.var_name}, "
#                         line = line[:-2]
#                         line += ";\n"
#                         code.append(line)
#
#                     # DE_DETECTOR
#                     if len(all_de_detectors) > 0:
#                         line = "\t"
#                         line += "public DEDetector "
#                         for detector in all_de_detectors:
#                             line += f"{detector.var_name}, "
#                         line = line[:-2]
#                         line += ";\n"
#                         code.append(line)
#
#                     # TPDETECTOR
#                     if len(all_tp_detectors) > 0:
#                         line = "\t"
#                         line += "public TPDetector "
#                         for detector in all_tp_detectors:
#                             line += f"{detector.var_name}, "
#                         line = line[:-2]
#                         line += ";\n"
#                         code.append(line)
#
#                     # QDETECTOR
#                     if len(all_q_detectors) > 0:
#                         line = "\t"
#                         line += "public QDetector "
#                         for detector in all_q_detectors:
#                             line += f"{detector.var_name}, "
#                         line = line[:-2]
#                         line += ";\n"
#                         code.append(line)
#                     continue
#                 code.append(line)
#         return code
#
#     @staticmethod
#     def get_detectors_code_tk1_jerusalem(path, all_d_detectors, all_e_detectors, all_de_detectors, all_tp_detectors, all_q_detectors):
#         return WriteDataManager.get_detectors_code_tk1_ta(path, all_d_detectors, all_e_detectors, all_de_detectors, all_tp_detectors, all_q_detectors)
#
#     @staticmethod
#     def get_detectors_code_tk1_maatz_falcon(path, all_d_detectors, all_e_detectors, all_de_detectors, all_tp_detectors, all_q_detectors):
#         code = []
#
#         with open(path, 'r', encoding='utf-8') as file:
#             for line in file:
#                 if "write detectors here" in line:
#                     # DDETECTOR
#                     if len(all_d_detectors) > 0:
#                         line = "\t"
#                         line += "public DDetector "
#                         for detector in all_d_detectors:
#                             line += f"{detector.var_name}, "
#                         line = line[:-2]
#                         line += ";\n"
#                         code.append(line)
#                     else:
#                         line = "\t// Moves (signal groups)"
#                         line += "\t// Traffic moves: vehicles, LRTs, BRTs, bicycles"
#                         line += "\tpublic DDetector "
#                         for detector in all_d_detectors:
#                             line += f"{detector.var_name}, "
#                         line = line[:-2]
#                         line += ";\n"
#                         code.append(line)
#
#                     # EDETECTOR
#                     if len(all_e_detectors) > 0:
#                         line = "\t"
#                         line += "public EDetector "
#                         for detector in all_e_detectors:
#                             line += f"{detector.var_name}, "
#                         line = line[:-2]
#                         line += ";\n"
#                         code.append(line)
#                     else:
#                         line = "\t// Moves (signal groups)"
#                         line += "\t// Traffic moves: vehicles, LRTs, BRTs, bicycles"
#                         line += "\tpublic Move "
#                         for detector in all_d_detectors:
#                             line += f"{detector.var_name}, "
#                         line = line[:-2]
#                         line += ";\n"
#                         code.append(line)
#
#                     # DE_DETECTOR
#                     if len(all_de_detectors) > 0:
#                         line = "\t"
#                         line += "public DEDetector "
#                         for detector in all_de_detectors:
#                             line += f"{detector.var_name}, "
#                         line = line[:-2]
#                         line += ";\n"
#                         code.append(line)
#
#                     # TPDETECTOR
#                     if len(all_tp_detectors) > 0:
#                         line = "\t"
#                         line += "public TPDetector "
#                         for detector in all_tp_detectors:
#                             line += f"{detector.var_name}, "
#                         line = line[:-2]
#                         line += ";\n"
#                         code.append(line)
#
#                     # QDETECTOR
#                     if len(all_q_detectors) > 0:
#                         line = "\t"
#                         line += "public QDetector "
#                         for detector in all_q_detectors:
#                             line += f"{detector.var_name}, "
#                         line = line[:-2]
#                         line += ";\n"
#                         code.append(line)
#                     continue
#                 code.append(line)
#         return code
#
#     # ============================================================================== #
#     # ---------------------------------- Schedule ---------------------------------- #
#     # ============================================================================== #
#     @staticmethod
#     def create_schedule_init_tk1_code(path, is_copy_sunday, all_schedule_tables):
#         with open(path, 'r', encoding='utf-8') as f:
#             lines = f.readlines()
#
#         new_lines = []
#         for line in lines:
#             if "write schedule here" in line:
#                 first_row = True
#
#                 # sunday - thursday
#                 if is_copy_sunday:
#                     table = all_schedule_tables[0]
#                     cell_list = table.cell_list  # get schedule cells
#                     for cell in cell_list:  #
#                         # prepare data
#                         if cell.prog_num < 10:
#                             prog_num = f"0{cell.prog_num}"
#                         else:
#                             prog_num = f"{cell.prog_num}"
#
#                         # first row
#                         if first_row:
#                             first_row = False
#                             line = f"\t\tTagesPlan sun_thur = new TagesPlan(\"Sun_Thur\", tk.p{prog_num});\n"
#                             new_lines.append(line)
#                             continue
#
#                         # all other rows
#                         line = f"\t\tsun_thur.initProgWunsch("
#                         if cell.hour >= 10:
#                             line += f"{cell.hour}, "
#                         else:
#                             line += f" {cell.hour}, "
#
#                         if cell.minute >= 10:
#                             line += f"{cell.minute},  tk.p{prog_num} );\n"
#                         else:
#                             line += f" {cell.minute},  tk.p{prog_num} );\n"
#
#                         new_lines.append(line)
#                     new_lines.append("\n")
#
#                 else:
#                     for i in range(5):
#                         table = all_schedule_tables[i]  # get table
#                         cell_list = table.cell_list  # get schedule cells
#                         day = {0: "sunday", 1: "monday", 2: "tuesday", 3: "wednesday", 4: "thursday"}.get(i, "לא קיים")
#                         for cell in cell_list:  #
#                             # prepare data
#                             if cell.prog_num < 10:
#                                 prog_num = f"0{cell.prog_num}"
#                             else:
#                                 prog_num = f"{cell.prog_num}"
#
#                             # first row
#                             if first_row:
#                                 first_row = False
#                                 line = f"\t\tTagesPlan {day} = new TagesPlan(\"{day}\", tk.p{prog_num});\n"
#                                 new_lines.append(line)
#                                 continue
#
#                             # all other rows
#                             line = f"\t\t{day}.initProgWunsch("
#                             if cell.hour >= 10:
#                                 line += f"{cell.hour}, "
#                             else:
#                                 line += f" {cell.hour}, "
#
#                             if cell.minute >= 10:
#                                 line += f"{cell.minute},  tk.p{prog_num} );\n"
#                             else:
#                                 line += f" {cell.minute},  tk.p{prog_num} );\n"
#                                 print(f"{day}, {prog_num}")
#                             new_lines.append(line)
#                         new_lines.append("\n")
#                         first_row = True
#
#                 # friday
#                 new_lines.append("\n")
#
#                 friday_table = all_schedule_tables[5]
#                 first_row = True
#                 cell_list = friday_table.cell_list
#                 for cell in cell_list:
#                     # make program number for the line
#                     if cell.prog_num < 10:
#                         prog_num = f"0{cell.prog_num}"
#                     else:
#                         prog_num = f"{cell.prog_num}"
#
#                     # if it's the first row
#                     if first_row:
#                         first_row = False
#                         line = f"\t\tTagesPlan fr = new TagesPlan(\"Fr\",  tk.p{prog_num});\n"
#                         new_lines.append(line)
#                         continue
#
#                     #
#                     line = (f"\t\tfr.initProgWunsch("
#                             f"{Utilities.special.get_space(0, 1, str(cell.hour))}{cell.hour} ,"
#                             f"{Utilities.special.get_space(1, 2, str(cell.minute))}{cell.minute},  tk.p{prog_num} );\n")
#                     new_lines.append(line)
#                 new_lines.append("\n")
#
#                 # saturday
#                 saturday_table = all_schedule_tables[6]
#                 first_row = True
#                 cell_list = saturday_table.cell_list
#                 for cell in cell_list:
#                     # make program number for the line
#                     if cell.prog_num < 10:
#                         prog_num = f"0{cell.prog_num}"
#                     else:
#                         prog_num = f"{cell.prog_num}"
#
#                     # if it's the first row
#                     if first_row:
#                         first_row = False
#                         line = f"\t\tTagesPlan sa = new TagesPlan(\"Sat\",  tk.p{prog_num});\n"
#                         new_lines.append(line)
#                         continue
#
#                     #
#                     line = (f"\t\tsa.initProgWunsch("
#                             f"{Utilities.special.get_space(0, 1, str(cell.hour))}{cell.hour} ,"
#                             f"{Utilities.special.get_space(1, 2, str(cell.minute))}{cell.minute},  tk.p{prog_num} );\n")
#                     new_lines.append(line)
#                 new_lines.append("\n")
#                 continue
#
#             if "write schedule order here" in line:
#                 if is_copy_sunday:
#                     new_lines.append(
#                         "\t\tnew WochenPlan(\"time table\", sun_thur, sun_thur, sun_thur, sun_thur, fr, sa, sun_thur);")
#                 else:
#                     new_lines.append(
#                         "\t\tnew WochenPlan(\"time table\", monday, tuesday, wednesday, thursday, fr, sa, sunday);")
#                 continue
#
#             new_lines.append(line)
#
#         return new_lines
#
#     # ============================================================================== #
#     # ----------------------------------- Images ----------------------------------- #
#     # ============================================================================== #
#     @staticmethod
#     def create_images_file_code(path, all_images_names):
#         for image_name in all_images_names:
#             if image_name == "A":
#                 continue
#             line = FilesCodeManager.get_image_code(image_name)
#
#             # create file
#             file_path = path / f"Phase{image_name}.java"
#             with open(file_path, "w", encoding="utf-8") as f:
#                 f.write(line)
#
#     @staticmethod
#     def create_image_tk1_code(path, all_images_names):
#         code = []
#
#         with open(path, 'r', encoding='utf-8') as f:
#             lines = f.readlines()
#
#         for line in lines:
#             if "write images here" in line:
#                 line = "\tpublic Stage "
#                 for image_name in all_images_names:
#                     if image_name == "A":
#                         continue
#                     line += f"Ph{image_name}, "
#                 line = line[:-2]
#                 line += ";\n"
#                 code.append(line)
#                 continue
#             code.append(line)
#         return code
#
#     @staticmethod
#     def create_image_init_tk1_code(path_init_tk, all_images):
#         code = []
#
#         # update tk1.java file
#         with open(path_init_tk, 'r', encoding='utf-8') as f:
#             lines = f.readlines()
#
#         for line in lines:
#             if "write image A here" in line:
#                 for image in all_images:
#                     if image.image_name == "A":
#                         line = "\t\ttk.MainPhase = tk.PhA = new PhaseA(tk, \"PhaseA\"    , 10  , new int[] "
#                         if int(image.skeleton) >= 10:
#                             line += "{"
#                             line += f"{image.skeleton}"
#                             line += " }"
#                         else:
#                             line += "{ "
#                             line += f"{image.skeleton}"
#                             line += " }"
#                         line += " , new int[] { 0 } , false      , new Move[] {"
#                         for move_name in image.move_names_list:
#                             line += f"tk.{move_name}, "
#                         line = line[:-2] + "});\n"
#                         break
#
#             if "write images here" in line:
#                 all_images = all_images
#
#                 for image in all_images:
#                     if image.image_name == "A":
#                         continue
#                     line = "\t\ttk.Ph"  # tk.Ph
#                     line += f"{image.image_name}"  # tk.PhEQA
#                     line += " " * (17 - len(line))  # add spaces
#                     line += f"= new Phase{image.image_name}"  # tk.PhEQA = new PhaseEQA
#                     line += " " * (36 - len(line))  # add spaces
#                     line += f"(tk, \"Phase{image.image_name}\""  # tk.PhEQA = new PhaseEQA (tk, "PhaseEQA"
#                     line += " " * (53 - len(line))  # add spaces
#                     if int(image.image_num) >= 10:  # tk.PhEQA = new PhaseEQA (tk, "PhaseEQA", 11
#                         line += f", {image.image_num}  "  #
#                     else:  #
#                         line += f",  {image.image_num}  "  #
#                     if int(image.skeleton) >= 10:
#                         line += f",   {image.skeleton} "  # tk.PhEQA = new PhaseEQA (tk, "PhaseEQA", 11, 3
#                     else:
#                         line += f",    {image.skeleton} "  # tk.PhEQA = new PhaseEQA (tk, "PhaseEQA", 11, 3
#                     line += f",  {image.sp} , "  # tk.PhEQA = new PhaseEQA (tk, "PhaseEQA", 11, 3, 1
#                     line += f"  {str(image.is_police).lower()}"  # tk.PhEQA = new PhaseEQA (tk, "PhaseEQA", 11, 3, 1, true
#                     line += " " * (84 - len(line))  # add spaces
#                     line += ", new Move[] {"
#                     for move_name in image.move_names_list:
#                         line += f"tk.{move_name}, "
#                     line = line[:-2] + "});\n"
#                     code.append(line)  #
#                 continue
#             code.append(line)
#         return code
#
#     @staticmethod
#     def write_phase_imports(path_init_tk1_dst, all_images):
#         with open(path_init_tk1_dst, 'r', encoding='utf-8') as file:
#             code = []
#             for line in file:
#                 if "write imports here" in line:
#                     for image in all_images:
#                         if image.image_name == "A":
#                             continue
#                         line = f"import phase.Phase{image.image_name};\n"
#                         code.append(line)
#                     continue
#                 code.append(line)
#
#         with open(path_init_tk1_dst, 'w', encoding='utf-8') as f:
#             f.writelines(code)
#
#     # ============================================================================== #
#     # ------------------------------------ Phue ------------------------------------ #
#     # ============================================================================== #
#     @staticmethod
#     def create_phue_file_code(all_phue, phue_folder_dst):
#         for phue in all_phue:
#             line = ""
#             line += "package phue;\n"
#             line += "\n"
#             line += "\n"
#             line += "import vt.*;\n"
#             line += "import special.InterStage;\n"
#             line += f"import {Var.PROJECT_NUMBER}.Tk1;"
#             line += "\n"
#             line += f"public class Phue{phue.image_out}_{phue.image_in} "
#             line += "extends InterStage {\n"
#             line += "\tprivate static Tk1 _tk;\n"
#             line += f"public Phue{phue.image_out}_{phue.image_in}(Tk1 tk, String name, int laenge, Phase quelle, Phase ziel) "
#             line += "{\n"
#             line += "\t\tsuper(tk, name, laenge, quelle, ziel);\n"
#             line += "\t\t_tk = tk;\n"
#             line += "\t\t}\n"
#             line += "\n"
#             line += "\tpublic Phase phasenFunktion() {\n"
#
#             for transition in phue.transitions:
#                 if transition.state == "TurnOff":
#                     line += f"\t\t_tk.{transition.move_name}.TurnOff("
#                     if int(transition.duration) >= 10:
#                         line += f"{transition.duration});\n"
#                     else:
#                         line += f" {transition.duration});\n"
#
#             line += "\n"
#
#             for transition in phue.transitions:
#                 if transition.state == "TurnOn":
#                     line += f"\t\t_tk.{transition.move_name}.TurnOn ("
#                     if int(transition.duration) >= 10:
#                         line += f"{transition.duration});\n"
#                     else:
#                         line += f" {transition.duration});\n"
#
#             line += "\n"
#             line += "\t\tif (isTargetStageBuilt()) {\n"
#             line += "\t\t\t_tk.lenPhue = this.getPhasenZeit();\n"
#             line += "\t\t\tthis.entfernen();\n"
#             line += "\t\t}\n"
#             line += "\t\treturn KEINE_UMSCHALTUNG;\n"
#             line += "\t}\n"
#             line += "}\n"
#             line += "\n"
#             line += "\n"
#
#             # create file
#             file_path = phue_folder_dst / f"Phue{phue.image_out}_{phue.image_in}.java"
#             with open(file_path, "w", encoding="utf-8") as f:
#                 f.write(line)
#
#     @staticmethod
#     def create_phue_init_tk1_code(init_tk1_dst, all_phue):
#         with open(init_tk1_dst, 'r', encoding='utf-8') as f:
#             lines = f.readlines()
#
#         code = []
#         for line in lines:
#             if "write phues here" in line:
#                 # code = []
#                 line = ""
#
#                 for phue in all_phue:
#                     line += f"\t\ttk.Phue{phue.image_out}_{phue.image_in}"  # add code
#                     line += " " * (16 - len(line))  # add spaces
#                     line += f"= new Phue{phue.image_out}_{phue.image_in}"  # add code
#                     line += " " * (36 - len(line))  # add spaces
#                     line += f"(tk, \"Phue{phue.image_out}_{phue.image_in}\""  # add code
#                     line += " " * (53 - len(line))  # add spaces
#                     if int(phue.length) >= 10:
#                         line += f",  {phue.length}"  # add code
#                     else:
#                         line += f",   {phue.length}"  # add code
#                     line += f" , tk.Ph{phue.image_out}"  # add code
#                     line += " " * (71 - len(line))  # add spaces
#                     line += f", tk.Ph{phue.image_in}"  # add code
#                     line += " " * (84 - len(line))  # add spaces
#                     line += ");\n"
#
#                     code.append(line)
#                     line = ""
#                 continue
#             code.append(line)
#         return code
#
#     @staticmethod
#     def create_phue_tk1_code(tk1_dst, all_phue):
#         with open(tk1_dst, 'r', encoding='utf-8') as f:
#             lines = f.readlines()
#
#         code = []
#         for line in lines:
#             if "write phues here" in line:
#                 # code = []
#                 line = "\tpublic InterStage "
#
#                 for phue in all_phue:
#                     line += f"Phue{phue.image_out}_{phue.image_in}, "
#                 line = line[:-2] + ";\n"
#
#                 code.append(line)
#                 continue
#             code.append(line)
#         return code
#
#     # ============================================================================== #
#     # --------------------------------- Parameters --------------------------------- #
#     # ============================================================================== #
#     @staticmethod
#     def create_parameters_ta_code(path_parameters_ta_dst, img_list, all_parameters, is_equal_method):
#         code = []
#         # update tk1.java file
#         with open(path_parameters_ta_dst, 'r', encoding='utf-8') as f:
#             lines = f.readlines()
#
#         for line in lines:
#             if "write parameters here" in line:
#                 # data
#                 line = ""
#                 param_length = len(all_parameters[0].min_list)
#                 min_idx = 51
#                 max_idx = 66
#                 type_idx = 81
#                 str_param = 96
#                 cycle_param = 97
#
#                 # ----- add comment index line ----- #
#                 line += "//												"
#                 for _ in range(param_length):
#                     line += f"{min_idx}    "
#                     min_idx += 1
#                 line += " "
#
#                 for _ in range(param_length):
#                     line += f"{max_idx}    "
#                     max_idx += 1
#                 line += " "
#
#                 for _ in range(param_length):
#                     line += f"{type_idx}    "
#                     type_idx += 1
#
#                 line = line[:-1] + f"{str_param}    {cycle_param}\n"
#
#                 # ----- add index code line ----- #
#                 line += "\tstatic final int[] parameters_indexes = {"
#
#                 # write min++
#                 for _ in range(param_length):
#                     line += "min++,"
#                 line += " "
#
#                 # write max++
#                 for _ in range(param_length):
#                     line += "max++,"
#                 line += " "
#
#                 # write typ++
#                 for _ in range(param_length):
#                     line += "typ++,"
#                 line += "  96,   97 };\n"
#                 code.append(line)
#
#                 # ----- comments ----- #
#                 line = "//\t                                        "
#                 for img in img_list:
#                     line += " " * (6 - len(img))
#                     line += img
#                 line += " "
#                 for img in img_list:
#                     line += " " * (6 - len(img))
#                     line += img
#                 line += " "
#                 for img in img_list:
#                     line += " " * (6 - len(img))
#                     line += img
#                 code.append(line + "\n")
#
#                 # ----- comments ----- #
#                 all_types = all_parameters[0].type_list
#                 line = "//\t                                        "
#                 temp = ""
#                 for idx, value in enumerate(all_types):
#                     if idx == 0 and value == 1:
#                         temp += "    SY"
#                         continue
#                     elif value == 0:
#                         temp += f"   ET{idx}"
#                     elif value == 1:
#                         temp += f"   FO{idx}"
#
#                 line += temp + " " + temp + " " + temp
#                 code.append(line + "\n")
#
#                 # ----- programs ----- #
#                 first_program_param = all_parameters[0]
#                 first_iteration = True
#                 for param in all_parameters:
#                     # data
#                     line = ""
#
#                     # write program number
#                     if param.program_number >= 10:
#                         line += f"\tstatic int[]       DVI35_P{param.program_number}          ="
#                     else:
#                         line += f"\tstatic int[]       DVI35_P0{param.program_number}          ="
#                     line += " {   "
#
#                     # write min
#                     for min_num in param.min_list:
#                         if min_num >= 10:
#                             line += f"{min_num},   "
#                         else:
#                             line += f" {min_num},   "
#
#                     # write max
#                     for max_num in param.max_list:
#                         if max_num >= 100:
#                             line += f"{max_num},  "
#                         elif 10 <= max_num <= 99:
#                             line += f" {max_num},  "
#                         else:
#                             line += f"  {max_num},  "
#
#                     line += "   "
#                     # write type
#                     for type_num in param.type_list:
#                         line += f"{type_num},    "
#
#                     # write str
#                     line = line[:-2]
#                     line += str(param.str) + ",  "
#
#                     # write cycle
#                     if param.cycle >= 100:
#                         line += f"{param.cycle}"
#                     else:
#                         line += f" {param.cycle}"
#                     line += " }"
#
#                     if param.program_number >= 10:
#                         if is_equal_method(first_program_param, param) and not first_iteration:
#                             line += f"; // {param.program_number} - P0{first_program_param.program_number}\n"
#                         else:
#                             line += f"; // {param.program_number} - ACTIVE\n"
#                     else:
#                         if is_equal_method(first_program_param, param) and not first_iteration:
#                             line += f"; //  {param.program_number} - P0{first_program_param.program_number}\n"
#                         else:
#                             line += f"; //  {param.program_number} - ACTIVE\n"
#
#                     first_iteration = False
#                     code.append(line)
#                     continue
#             code.append(line)
#         return code
#
#     @staticmethod
#     def create_parameters_ta_init_tk1_code(path_init_tk1, get_program_method, get_sp_by_image_method):
#         code = []
#
#         with open(path_init_tk1, 'r', encoding='utf-8') as f:
#             lines = f.readlines()
#
#         for line in lines:
#             if "write sy here" in line:
#                 for i in range(32):
#                     # data
#                     program = get_program_method(i)
#                     sy_num = program.max_list[get_sp_by_image_method("A")]
#
#                     # write line
#                     line = "\t\ttk.p"
#                     if program.program_number >= 10:
#                         line += f"{program.program_number}"
#                     else:
#                         line += f"0{program.program_number}"
#
#                     line += "         = new VAProg(  tk , "
#
#                     if program.program_number >= 10:
#                         line += f"\"P{program.program_number}\""
#                     else:
#                         line += f"\"P0{program.program_number}\""
#
#                     line += " , "
#
#                     if program.program_number >= 10:
#                         line += f"{program.program_number}"
#                     else:
#                         line += f" {program.program_number}"
#
#                     line += "  ,   "
#
#                     if program.cycle >= 100:
#                         line += f"{program.cycle}"
#                     elif 10 <= program.cycle <= 99:
#                         line += f" {program.cycle}"
#                     else:
#                         line += f"  {program.cycle}"
#
#                     line += " ,   "
#
#                     if sy_num >= 100:
#                         line += f"{sy_num}"
#                     elif 10 <= sy_num <= 99:
#                         line += f" {sy_num}"
#                     else:
#                         line += f"  {sy_num}"
#
#                     line += " ,   "
#
#                     if sy_num >= 100:
#                         line += f"{sy_num}"
#                     elif 10 <= sy_num <= 99:
#                         line += f" {sy_num}"
#                     else:
#                         line += f"  {sy_num}"
#
#                     line += f" ,      999 ,   0 ); //"
#
#                     if program.program_number >= 10:
#                         line += f"{program.program_number} - "
#                     else:
#                         line += f" {program.program_number} - "
#
#                     if program.is_copied:
#                         line += "P01\n"
#                     else:
#                         line += "ACTIVE\n"
#
#                     code.append(line)
#                 continue
#
#             code.append(line)
#         return code
#
#     #
#     #
#     #
#     @staticmethod
#     def write_ta_docs(path_manager):
#         # ===== Cards ===== #
#         doc = Document(path_manager.path_cards_dst)
#         today = datetime.now().strftime("%d/%m/%Y")
#
#         for section in doc.sections:
#             header = section.header
#             for table in header.tables:
#                 for row in table.rows:
#                     for cell in row.cells:
#                         for paragraph in cell.paragraphs:
#                             if "<date>" in paragraph.text:
#                                 paragraph.text = paragraph.text.replace("<date>", today)        # שמירה
#
#         doc.save(f"{path_manager.path_cards_dst}")
#
#         # ===== Parameters TA ===== #
#         doc = Document(path_manager.path_parameters_ta_doc_dst)
#         for section in doc.sections:
#             header = section.header
#             print(header.paragraphs)
#             # for table in header.tables:
#             #     for row in table.rows:
#             #         for cell in row.cells:
#             #             for paragraph in cell.paragraphs:
#             #                 if "<date>" in paragraph.text:
#             #                     paragraph.text = paragraph.text.replace("<date>", today)        # שמירה
#
#     # ============================================================================== #
#     # ----------------------------------- General ---------------------------------- #
#     # ============================================================================== #
#     @staticmethod
#     def write_code(path, code):
#         with open(path, 'w', encoding='utf-8') as f:
#             f.writelines(code)
#
#     @staticmethod
#     def write_json(json_path):
#         code = "{"
#         code += "\n"
#         code += "  \"ControllerDetails\": {"
#         code += "\n"
#         code += f"\"Name\": \"{Var.PROJECT_NUMBER}\",\n\","
#
