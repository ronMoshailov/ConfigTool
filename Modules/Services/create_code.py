from Modules.Constants.enums import TrafficColor, DetectorType


def get_new_settings_code(data: dict) -> list:
    lines = []

    lines.append(f"\tpublic static String anlagenName = \" Jerusalem Junc. {data['junction_num']}\";\n")
    lines.append(f"\tpublic static String tk1Name     = \" {data['junction_name']}\";\n")
    lines.append(f"\tpublic static String version     = \" {data['version']}\";\n")
    lines.append("\tpublic static String[] versions = {\n")
    for item in data["history"]:
        lines.append(f"\t\t\"{item[0]} - {item[1]}\",\n")
    lines.append("\t};\n")

    return lines

def get_moves_tk1_code(data: list[dict]) -> list:
    lines = []

    traffic_list = []
    pedestrian_list = []
    blinkers_list = []

    # order the data
    for sg in data:
        if sg["name"].lower().startswith("k"):
            traffic_list.append(sg)
        elif sg["name"].lower().startswith("p"):
            pedestrian_list.append(sg)
        elif sg["name"].lower().startswith("b"):
            blinkers_list.append(sg)

    # write traffic
    if traffic_list:
        lines.append(f"\tpublic Move ")
        for sg in traffic_list:
            lines.append(f"{sg['name']}")
            lines.append(f", ")
        lines = lines[:-1]
        lines.append(";	// traffic\n")
    else:
        lines.append(f"//\tpublic Move k1, k2; // traffic\n")

    # write pedestrian
    if pedestrian_list:
        lines.append(f"\tpublic Move ")
        for sg in pedestrian_list:
            lines.append(f"{sg['name']}")
            lines.append(f", ")
        lines = lines[:-1]
        lines.append(";	// pedestrians\n")
    else:
        lines.append(f"//\tpublic Move pa, pb; // pedestrians\n")

    # write traffic
    if blinkers_list:
        lines.append(f"\tpublic Move ")
        for sg in blinkers_list:
            lines.append(f"{sg['name']}")
            lines.append(f", ")
        lines = lines[:-1]
        lines.append(";	// blinkers\n")
    else:
        lines.append(f"//\tpublic Move Ba, Bb; // blinkers\n")

    return lines

def get_moves_init_tk1_code(data: list[dict]) -> list:
    lines = []
    last_type = None

    for sg in data:
        line = f"\t\ttk.{sg['name']}"
        line = line.ljust(14)
        if sg['name'].startswith("B"):
            line += f"=  new Move(     tk  , \"_{sg['name']}\""
        else:
            line += f"=  new Move(     tk  , \"_{sg['name'][1:]}\""
        line = line.ljust(42)
        line += f", MoveType.{sg['type'].value}"
        line = line.ljust(70)
        line += f",      {sg['min_green']}"
        line = line.ljust(80)
        line += f",   0 , {str(sg['main']).lower()}"
        line = line.ljust(93)
        line += f");\n"

        if not last_type == sg['type']:
            line += "\n"
            last_type = sg['type']
        lines.append(line)

    return lines

def get_matrix_code(data: list[dict]):
    time_dict = {(item["out"], item["in"]): item["time"] for item in data}

    # data
    new_data = []
    visited = set()

    #
    for item in data:
        # get moves names
        x = item["out"]
        y = item["in"]

        # if the opposite tuple already visited than continue
        if (y, x) in visited:
            continue

        # get the time and the opposite time
        t1 = item["time"]
        t2 = time_dict.get((y, x))

        # update the data
        new_data.append((x, y, t1, t2))
        visited.add((x, y))

    lines = []
    prefix = new_data[0][0]
    for d in new_data:
        line = f"\t\ttk.zwz.setzeZwz( tk.{d[0]}"
        line = line.ljust(28)
        line += f", tk.{d[1]}"
        line = line.ljust(40)
        line += f",  {d[2]}"
        line = line.ljust(46)
        line += f",  {d[3]});\n"
        line = line.ljust(51)

        if d[0] != prefix:
            line = '\n' + line
            prefix = d[0]

        lines.append(line)
    return lines

def get_old_sk_code(data: list[dict]):
    initialize_lines = []
    lines = []
    blinkers_lines = []

    for i in range(1, len(data) + 1):
        initialize_lines.append(f"\t\tSK24 sk{i} = new SK24(cardsIndex++, (HwTeilknoten)Var.hwTk1);\n")


    for card in data:
        for channel in card['channels']:
            is_blinker = False
            if channel['name'] == "":
                continue

            line = f"\t\tnew SchaltKanal(Var.tk1.{channel['name'].ljust(4)}   , "

            if channel['name'].startswith("B"):
                is_blinker = True
                line += "Move.lamber_nuge, hwAmber200,"
            else:
                if channel['color'] == TrafficColor.RED:
                    line += "Move.lred,   hwRed200  ,"
                elif channel['color'] == TrafficColor.YELLOW:
                    line += "Move.lamber, hwAmber200,"
                elif channel['color'] == TrafficColor.GREEN:
                    line += "Move.lgreen, hwGreen200,"
                else:
                    raise Exception("Color not supported")

            line += f" Hw.HF, sk{str(card['card_number']).ljust(2)},{str(channel['channel']).rjust(2)}"
            if channel['name'].startswith("B"):
                line += ", Hw.KK);\n"
            else:
                line += ", Hw.SK);\n"

            if is_blinker:
                blinkers_lines.append(line)
            else:
                lines.append(line)

    lines.append("\n")
    lines.append("\t\t//all blinkers, including conditioned (mutne),\n")
    lines.append("\t\t//have to be excluded  from current monitoring\n")
    lines.append("\t\t//therefore the last parameter must be Hw.KK\n")
    lines.append("\n")
    lines = lines + blinkers_lines

    return initialize_lines, lines

def get_detectors_tk1_code(data: list[dict]):
    lines = []


    # sort all detectors
    d_list = []
    de_list = []
    e_list = []
    tp_list = []
    q_list = []

    for detector in data:
        if detector["class_name"] == DetectorType.D:
            d_list.append(detector)
        elif detector["class_name"] == DetectorType.DE:
            de_list.append(detector)
        elif detector["class_name"] == DetectorType.E:
            e_list.append(detector)
        elif detector["class_name"] == DetectorType.TP:
            tp_list.append(detector)
        elif detector["class_name"] == DetectorType.Q:
            q_list.append(detector)

    # Add DDetectors
    if d_list:
        line = "\tpublic DDetector "
        for d in d_list:
            line += f"{d['var_name']}, "
        line = line[:-2]
        line += ";\n"
        lines.append(line)
    else:
        lines.append(f"//\tpublic DDetector d_1, d_2;\n")

    # Add DEDetectors
    if de_list:
        line = "\tpublic DEDetector "
        for de in de_list:
            line += f"{de['var_name']}, "
        line = line[:-2]
        line += ";\n"
        lines.append(line)
    else:
        lines.append(f"//\tpublic DEDetector de_1, de_2;\n")

    # Add EDetectors
    if e_list:
        line = "\tpublic EDetector "
        for e in e_list:
            line += f"{e['var_name']}, "
        line = line[:-2]
        line += ";\n"
        lines.append(line)
    else:
        lines.append(f"//\tpublic EDetector e_1, e_2;\n")

    # Add TPDetectors
    if tp_list:
        line = "\tpublic TPDetector "
        for tp in tp_list:
            line += f"{tp['var_name']}, "
        line = line[:-2]
        line += ";\n"
        lines.append(line)
    else:
        lines.append(f"//\tpublic TPetector tp_a, tp_b;\n")

    # Add QDetectors
    if q_list:
        line = "\tpublic QDetector "
        for q in q_list:
            line += f"{q['var_name']}, "
        line = line[:-2]
        line += ";\n"
        lines.append(line)
    else:
        lines.append(f"//\tpublic QDetector q_1, q_2;\n")

    return lines