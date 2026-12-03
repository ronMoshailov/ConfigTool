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
