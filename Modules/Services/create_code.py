import re

from Modules.Constants.enums import TrafficColor, DetectorType

# Settings
def get_settings_code_v2(data: dict) -> list:
    """
    Write the settings of the junction.
    Change located at 'init.java' in the row "write settings here"

    Example:
        public static String anlagenName = " Jerusalem Junc. 2980";
        public static String tk1Name     = " Duchifat / Air Force - Version 01";
        public static String version     = " G5tf.7";
        public static String[] versions = {
            "24/11/2026 - Shachar G.",
        };

    :param init_path: The path to the file 'init.java'.
    :param data: Dictionary with all the data.
    """
    lines = []

    lines.append(f"\tpublic static String anlagenName = \" Jerusalem Junc. {data['junction_num']}\";\n")
    lines.append(f"\tpublic static String tk1Name     = \" {data['junction_name']}\";\n")
    lines.append(f"\tpublic static String version     = \" {data['version']}\";\n")
    lines.append("\tpublic static String[] versions = {\n")
    for item in data["history"]:
        lines.append(f"\t\t\"{item[0]} - {item[1]}\",\n")
    lines.append("\t};\n")

    return lines

# Signal Group
def get_moves_tk1_code(data: list[dict]) -> list:
    """
    Return the code of the declaration of signal groups.

    Example:
        public Move k1, k3, k5, k7;	// traffic
        public Move pa, pb, pc, pd, pe, pf, pg; // pedestrians
        public Move Bb, Bc, Bi;	// blinkers

    :param data: List of dictionaries with all the data.
    """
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
    """
    Write the initialization of the signal groups.

    Example:
         tk.k1     =  new Move(   tk   , "_1"   , MoveType.Traffic            ,     6 ,   0 , true );
         tk.k3     =  new Move(   tk   , "_3"   , MoveType.Traffic            ,     6 ,   0 , true );
         tk.k5     =  new Move(   tk   , "_5"   , MoveType.Traffic            ,     5 ,   0 , false);
         tk.k7     =  new Move(   tk   , "_7"   , MoveType.Traffic            ,     5 ,   0 , false);

         tk.pa     =  new Move(   tk   , "_a"   , MoveType.Pedestrian         ,     6 ,   0 , false);
         tk.pb     =  new Move(   tk   , "_b"   , MoveType.Pedestrian         ,     6 ,   0 , false);
         tk.pc     =  new Move(   tk   , "_c"   , MoveType.Pedestrian         ,     6 ,   0 , true );
         tk.pd     =  new Move(   tk   , "_d"   , MoveType.Pedestrian         ,     6 ,   0 , false);
         tk.pe     =  new Move(   tk   , "_e"   , MoveType.Pedestrian         ,     6 ,   0 , true );
         tk.pf     =  new Move(   tk   , "_f"   , MoveType.Pedestrian         ,     6 ,   0 , false);
         tk.pg     =  new Move(   tk   , "_g"   , MoveType.Pedestrian         ,     6 ,   0 , true );

         tk.Bb     =  new Move(   tk   , "_Bb"  ,  MoveType.Blinker_Conditional,	   0 ,   0 , false);
         tk.Bc     =  new Move(   tk   , "_Bc"  ,  MoveType.Blinker_Conditional,	   0 ,   0 , true );
         tk.Bi     =  new Move(   tk   , "_Bi"  ,  MoveType.Blinker			 ,	   0 ,   0 , true );

    :param data: List of dictionaries with all the data.
    """

    lines = []
    last_type = data[0]['type']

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

# Matrix
def get_matrix_code(data: list[dict]):
    """
    Write the inter-green matrix code.
    Change located at 'InitTk1.java' in the row "write matrix here"

    Example:
         tk.zwz.setzeZwz( tk.k1  , tk.k5    ,    6     ,    5   );
         tk.zwz.setzeZwz( tk.k1  , tk.pa    ,    5     ,    4   );
         tk.zwz.setzeZwz( tk.k1  , tk.pf    ,    7     ,    4   );

         tk.zwz.setzeZwz( tk.k3  , tk.k5    ,    4     ,    8   );
         tk.zwz.setzeZwz( tk.k3  , tk.k7    ,    6     ,    5   );
         tk.zwz.setzeZwz( tk.k3  , tk.pb    ,    7     ,    4   );
         tk.zwz.setzeZwz( tk.k3  , tk.pd    ,    5     ,    5   );

         tk.zwz.setzeZwz( tk.k5  , tk.k7    ,    7     ,    4   );
         tk.zwz.setzeZwz( tk.k5  , tk.pb    ,    8     ,    4   );
         tk.zwz.setzeZwz( tk.k5  , tk.pc    ,    8     ,    5   );
         tk.zwz.setzeZwz( tk.k5  , tk.pe    ,    8     ,    3   );
         tk.zwz.setzeZwz( tk.k5  , tk.pg    ,    5     ,    5   );

         tk.zwz.setzeZwz( tk.k7  , tk.pc    ,    5     ,    8   );

    :param init_tk1_path: The path to the file 'InitTk1.java'.
    :param data: List of dictionaries with all the data. for example: [{'in': 'k5', 'out': 'k1', 'time': 4}, {'in': 'k6', 'out': 'k1', 'time': 4}]
    """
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

# SK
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

def get_sk_channels_code_v1(data):
    """
    Write the initialization SK and all the channels.
    Change located at 'Init.java' in the row "set number of SK cards here" and "write sk channels here"

    Example:
        SK24 sk1 = new SK24(cardsIndex++, (HwTeilknoten)Var.hwTk1);
        SK24 sk2 = new SK24(cardsIndex++, (HwTeilknoten)Var.hwTk1);
        SK24 sk3 = new SK24(cardsIndex++, (HwTeilknoten)Var.hwTk1);

        //traffic
         new SchaltKanal(Var.tk1.k1     , Move.lred       , hwRed200  , Hw.HF, sk1, 1, Hw.SK);
         new SchaltKanal(Var.tk1.k1     , Move.lamber     , hwAmber200, Hw.HF, sk1, 2, Hw.SK);
         new SchaltKanal(Var.tk1.k1     , Move.lgreen     , hwGreen200, Hw.HF, sk1, 3, Hw.SK);
         new SchaltKanal(Var.tk1.k3     , Move.lred       , hwRed200  , Hw.HF, sk1, 4, Hw.SK);
         new SchaltKanal(Var.tk1.k3     , Move.lamber     , hwAmber200, Hw.HF, sk1, 5, Hw.SK);
         new SchaltKanal(Var.tk1.k3     , Move.lgreen     , hwGreen200, Hw.HF, sk1, 6, Hw.SK);
         //pedestrians
         new SchaltKanal(Var.tk1.pa     , Move.lred       , hwRed200  , Hw.HF, sk1,13, Hw.SK);
         new SchaltKanal(Var.tk1.pa     , Move.lgreen     , hwGreen200, Hw.HF, sk1,14, Hw.SK);
         new SchaltKanal(Var.tk1.pb     , Move.lred       , hwRed200  , Hw.HF, sk1,15, Hw.SK);
         new SchaltKanal(Var.tk1.pb     , Move.lgreen     , hwGreen200, Hw.HF, sk1,16, Hw.SK);
         new SchaltKanal(Var.tk1.pc     , Move.lred       , hwRed200  , Hw.HF, sk1,17, Hw.SK);
         new SchaltKanal(Var.tk1.pc     , Move.lgreen     , hwGreen200, Hw.HF, sk1,18, Hw.SK);
// 		//blinkers
// 		//all blinkers, including conditioned (mutne), have to be excluded from current monitoring
// 		//therefore the last parameter must be Hw.KK
         new SchaltKanal(Var.tk1.Bb     , Move.lamber_nuge, hwAmber200, Hw.HF, sk2, 3, Hw.KK);
         new SchaltKanal(Var.tk1.Bc     , Move.lamber_nuge, hwAmber200, Hw.HF, sk2, 4, Hw.KK);
         new SchaltKanal(Var.tk1.Bi     , Move.lamber_nuge, hwAmber200, Hw.HF, sk2, 5, Hw.KK);


    :param init_path: The path to the file 'Init.java'.
    :param data: List of dictionaries with all the data.
    """

    lines = []
    blinkers_lines = []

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
    # add blinkers
    lines.append("\n")
    lines.append("\t\t//all blinkers, including conditioned (mutne),\n")
    lines.append("\t\t//have to be excluded  from current monitoring\n")
    lines.append("\t\t//therefore the last parameter must be Hw.KK\n")
    lines.append("\n")
    lines = lines + blinkers_lines

    return lines

# IO24
def get_io24_channels_code_v1(data):
    """
    Write the initialization IO24 card and all the IO24 channels.
    Change located at 'Init.java' in the row "set number of IO24 cards here" and "write io24 channels here"

    Example:
         IO24 io1  = new IO24(cardsIndex++);
        IO24 io2  = new IO24(cardsIndex++);

         new IoKanal (Var.tk1.d1                     , io1,  1);
         new IoKanal (Var.tk1.e5                     , io1,  2);

        new IoKanal (Var.controller.upsActive       , io1, 10);
        new IoKanal (Var.controller.upsWeak         , io1, 11);
        new IoKanal (Var.controller.upsWarning      , io1, 12);
        new IoKanal (Var.controller.upsFailure      , io1, 13);
        new IoKanal (Var.controller.upsInBypass     , io1, 14);
        new IoKanal (Var.controller.upsNoGridPower  , io1, 15);
        new IoKanal (Var.controller.upsDoorClosed   , io1, 16);

        new IoKanal (Var.tk1.tp_a  .feedback        , io1, 17);
        new IoKanal (Var.tk1.tp_a_b.feedback        , io1, 18);
        new IoKanal (Var.tk1.tp_b  .feedback        , io1, 19);
        new IoKanal (Var.tk1.tp_b_a.feedback        , io1, 20);

        new IoKanal (Signs.signs_on                 , io1, 23);
        new IoKanal	(SpecialInOuts.reset            , io1, 24);


    :param init_path: The path to the file 'Init.java'.
    :param data: List of dictionaries with all the data.
    """
    lines = []

    for card in data:
        for channel in card['channels']:
            if channel['name'] == "":
                continue

            line = "\t\tnew IoKanal ("
            # if not channel['is_special']:
            #     line = f"Var.tk1."
            line += f"{channel['code'].ljust(19)}, io{card['card_number']}, {str(channel['channel']).rjust(2)});\n"
            lines.append(line)

    return lines

# Detectors
def get_detectors_tk1_code(data: list[dict]) -> list[str]:
    """

    Example:
        public DDetector d1, d2;
        public DEDetector de1;
        public EDetector e5;
        public TPDetector tp_a, tp_a_b, tp_b, tp_b_a;
        public QDetector q5;

    :param data: List of dictionaries with all the data.
    """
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

def get_detectors_init_tk1_code(data: list[dict]) -> list[str]:
    """


    Example:
		tk.d_1    = new DDetector  ("D1"    , tk.k1 ,   false ,        true ,                  true );
		tk.d_2    = new DDetector  ("D2"    , tk.k2 ,   false ,        true ,                  true );
		tk.d_6    = new DDetector  ("D6"    , tk.k6 ,   false ,        true ,                  true );
		tk.e_1    = new EDetector  ("E1"    , tk.k1 ,   false ,        true ,                  true );
		tk.e_6    = new EDetector  ("E6"    , tk.k6 ,   false ,        true ,                  true );
		tk.tp_c   = new TPDetector ("TPc"   , tk.pc ,   false ,        true ,                  true );
		tk.tp_d   = new TPDetector ("TPd"   , tk.pd ,   false ,        true ,                  true );
		tk.tp_e   = new TPDetector ("TPe"   , tk.pe ,   false ,        true ,                  true );
		tk.tp_f   = new TPDetector ("TPf"   , tk.pf ,   false ,        true ,                  true );

    :param data:
    :return:
    """
    lines = []

    for detector in data:
        line = f"\t\ttk.{detector['var_name']}"
        line = line.ljust(12)
        line += f"= new {detector['class_name'].value}"
        line = line.ljust(29)
        line += f"(\"{detector['detector_name']}\""
        line = line.ljust(38)
        line += f", tk.{detector['move_name']}"
        line = line.ljust(46)
        # if detector["class_name"] == DetectorType.TP:
        #     line += f",   false ,        true ,                  true );\n"
        # else:
        #     line += f",    true ,        true ,                  true );\n"
        line += f",   false ,        true ,                  true );\n"
        lines.append(line)

    return lines


# Stage
def get_stage_tk1_code(data: list[dict]):
    """
    Write the declaration of the stages.
    Change located at 'Tk1.java' in the row "write stages here"

    Example:
        public MainStage PhA;
        public Stage PhB, PhC, PhD;

    :param tk1_path: The path to the file 'Tk1.java'.
    :param data: List of dictionaries with all the data.
    """

    lines = []
    A_line = ""
    stages_lines = "\tpublic Stage "


    for item in data:
        if item['name'] == "A":
            A_line = f"\tpublic MainStage PhA;\n"
            continue
        stages_lines += f"Ph{item['name']}, "
    stages_lines = stages_lines[:-2]
    stages_lines += ";\n"
    lines.append(A_line)
    lines.append(stages_lines)

    return lines

def get_stage_init_tk1_code(data: list[dict], sp_flag=True) -> tuple[str, list[str]]:
    def _saperate_data(data):
        A_stage = None
        stage_list = []

        for item in data:
            if item['name'] == 'A':
                A_stage = item
            else:
                stage_list.append(item)

        return A_stage, stage_list

    A_stage, stage_list = _saperate_data(data)

    # Main Stage
    main_stage_code = f"\t\ttk.MainPhase = tk.PhA = new PhaseA(tk, \"PhaseA\"            ,    {str(A_stage['number']).rjust(2)} , new int[] "
    main_stage_code += "{"
    main_stage_code += f"{str(A_stage['skeleton']).rjust(2)} "
    main_stage_code += "} , new int[] { 0 } , "
    main_stage_code += f"{str(A_stage['is_police']).lower().ljust(5)}"
    main_stage_code += "      , new Move[] {"
    for move in A_stage['moves']:
        main_stage_code += f"tk.{move}, "
    main_stage_code = main_stage_code[:-2]
    main_stage_code += "});\n"

    # Regular Stage
    regular_stage_code = []
    for stage in stage_list:
        line = f"\t\ttk.Ph{stage['name'].ljust(9)}= new Phase{stage['name'].ljust(9)}(tk, \"Phase{stage['name']}\""
        line = line.ljust(54)

        # line += f",     {str(stage['number']).rjust(2)} ,   {str(stage['skeleton']).rjust(2)} , {str(stage['sp']).rjust(2)} , {str(stage['is_police']).lower().ljust(5)}"


        line += f",     {str(stage['number']).rjust(2)}"
        line += f" ,   {str(stage['skeleton']).rjust(2)}"
        if sp_flag:
            line += f" ,   {str(stage['skeleton']).rjust(2)}"
        line += f" , {str(stage['is_police']).lower().ljust(5)}"


        line += "      , new Move[] {"
        for move in stage['moves']:
            line += f"tk.{move}, "
        line = line[:-2]
        line += "});\n"
        regular_stage_code.append(line)

    return main_stage_code, regular_stage_code

# Phue
def get_phue_tk1_code(data: list[dict]):
    """
    Write the declaration of the phues.
    Change located at 'Tk1.java' in the row "write phue here"

    Example:
        public InterStage PhueA_B, PhueA_D, PhueA_C, PhueB_D, PhueB_C, PhueB_A, PhueD_C, PhueD_A, PhueC_A;

    :param tk1_path: The path to the file 'Tk1.java'.
    :param data: List of dictionaries with all the data.
    """
    lines = []

    line = "\tpublic InterStage "
    for phue in data:
        line += f"Phue{phue['image_out']}_{phue['image_in']}, "
    line = line[:-2]
    line += ";\n"
    lines.append(line)

    return lines

def get_phue_init_tk1_code(data: list[dict]):
    """
    Write the initialization of the phues.
    Change located at 'InitTk1.java' in the row "write phue here"

    Example:
        tk.PhueA_B      = new PhueAB        (tk, "PhueAB"       ,    6, tk.PhA    , tk.PhB     );
        tk.PhueA_D      = new PhueAD        (tk, "PhueAD"       ,    9, tk.PhA    , tk.PhD     );
        tk.PhueA_C      = new PhueAC        (tk, "PhueAC"       ,    7, tk.PhA    , tk.PhC     );
        tk.PhueB_D      = new PhueBD        (tk, "PhueBD"       ,    9, tk.PhB    , tk.PhD     );
        tk.PhueB_C      = new PhueBC        (tk, "PhueBC"       ,   10, tk.PhB    , tk.PhC     );
        tk.PhueB_A      = new PhueBA        (tk, "PhueBA"       ,   11, tk.PhB    , tk.PhA     );
        tk.PhueD_C      = new PhueDC        (tk, "PhueDC"       ,    8, tk.PhD    , tk.PhC     );
        tk.PhueD_A      = new PhueDA        (tk, "PhueDA"       ,   11, tk.PhD    , tk.PhA     );
        tk.PhueC_A      = new PhueCA        (tk, "PhueCA"       ,   12, tk.PhC    , tk.PhA     );

    :param init_tk1_path: The path to the file 'InitTk1.java'.
    :param data: List of dictionaries with all the data.
    """
    lines = []

    for phue in data:
        line = f"\t\ttk.Phue{phue['image_out']}_{phue['image_in']}".ljust(18)
        line += f"= new Phue{phue['image_out']}{phue['image_in']}".ljust(20)
        line += f"(tk, \"Phue{phue['image_out']}{phue['image_in']}\"".ljust(20)
        line += f",   {str(phue['length']).rjust(2)}".ljust(6)
        line += f", tk.Ph{phue['image_out'].ljust(5)}"
        line += f", tk.Ph{phue['image_in'].ljust(6)});\n"
        lines.append(line)

    return lines

# Schedule
def get_fdpp_schedule_code(data: list[dict], copy_sunday):
    """
    Write the schedule.
    Change located at 'InitTk1.java' in the row "write schedule here"

    Example:
        // SUNDAY-THURSDAY
        tk.scheduler.addProgramToSchedule(   0 , 00 ,    4,  true,  true,  true,  true, false, false,  true );
        tk.scheduler.addProgramToSchedule(   6 , 00 ,    1,  true,  true,  true,  true, false, false,  true );
        tk.scheduler.addProgramToSchedule(  11 , 30 ,    2,  true,  true,  true,  true, false, false,  true );
        tk.scheduler.addProgramToSchedule(  15 , 00 ,    3,  true,  true,  true,  true, false, false,  true );
        tk.scheduler.addProgramToSchedule(  20 , 00 ,    4,  true,  true,  true,  true, false, false,  true );
        // FRIDAY
        tk.scheduler.addProgramToSchedule(   0 , 00 ,    4, false, false, false, false,  true, false, false );
        tk.scheduler.addProgramToSchedule(   6 , 00 ,    1, false, false, false, false,  true, false, false );
        tk.scheduler.addProgramToSchedule(  10 , 00 ,    2, false, false, false, false,  true, false, false );
        tk.scheduler.addProgramToSchedule(  11 , 30 ,    3, false, false, false, false,  true, false, false );
        tk.scheduler.addProgramToSchedule(  16 , 00 ,    4, false, false, false, false,  true, false, false );
        // SATURDAY
        tk.scheduler.addProgramToSchedule(   0 , 00 ,    4, false, false, false, false, false,  true, false );

    :param init_tk1_path: The path to the file 'InitTk1.java'.
    :param data: List of dictionaries with all the data.
    :param copy_sunday: Boolean value that present if sunday copy to monday-thursday.
    """

    lines = []

    # if sunday-thursday
    if copy_sunday:
        # write sunday-thursday
        sunday_data = data[0]
        lines.append("\t\t// SUNDAY-THURSDAY\n")
        for channel in sunday_data['channels']:
            line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)},  true,  true,  true,  true, false, false,  true );\n"
            lines.append(line)

        # write friday
        lines.append("\t\t// FRIDAY\n")
        for channel in data[5]['channels']:
            line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false, false, false, false,  true, false, false );\n"
            lines.append(line)

        # write saturday
        lines.append("\t\t// SATURDAY\n")
        for channel in data[6]['channels']:
            line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false, false, false, false, false,  true, false );\n"
            lines.append(line)

    else:
        for idx, day in enumerate(data):
            for channel in day['channels']:
                if idx == 0:
                    line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false, false, false, false, false, false,  true );\n"
                    lines.append(line)
                if idx == 1:
                    line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)},  true, false, false, false, false, false, false );\n"
                    lines.append(line)
                if idx == 2:
                    line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false,  true, false, false, false, false, false );\n"
                    lines.append(line)
                if idx == 3:
                    line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false, false,  true, false, false, false, false );\n"
                    lines.append(line)
                if idx == 4:
                    line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false, false, false,  true, false, false, false );\n"
                    lines.append(line)
                if idx == 5:
                    line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false, false, false, false,  true, false, false );\n"
                    lines.append(line)
                if idx == 6:
                    line = f"\t\ttk.scheduler.addProgramToSchedule(  {str(channel['hour']).rjust(2)} , {str(channel['minute']).zfill(2)} ,   {str(channel['prog_num']).rjust(2)}, false, false, false, false, false,  true, false );\n"
                    lines.append(line)

    return lines

# Parameters
def get_jerusalem_parameters_code(parameters_data, zero_params):
    """
    Write the parameters.
    Change located at 'ParametersJerusalem.java' in the row "write jerusalem parameters here"

    Example:
        static final int[] parameters_indexes = {   1,   2,   3,   4,   5,   6,  7,  8,  9,  10, 11, 12, 13, 14, 15};
        //									    Dver  ver  cyc   gw  str    A   B  B1   C    A   B  B1   C  e5  q1
        static int[]       DVI35_P01          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};// 1 - ACTIVE
        static int[]       DVI35_P02          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  19,  7,  8, 53,  2,  2};// 2 - ACTIVE
        static int[]       DVI35_P03          = {  1,   1, 100, 255,   1,   3,  1,  1,  1,  15,  5,  6, 39,  2,  2};// 3 - ACTIVE
        static int[]       DVI35_P04          = {  1,   1,  80, 255,   1,   3,  1,  1,  1,   9,  5,  6, 25,  2,  2};// 4 - ACTIVE


    :param parameters_path: The path to the file 'ParametersJerusalem.java'.
    :param parameters_data:
    :param zero_params: Boolean value - flag the present if create empty program (program 32).
    """

    def write_index():
        line = "\tstatic final int[] parameters_indexes = {"
        for i in range(len(parameters_data)):
            line += f"{str(i+1).rjust(4)},"
        line = line[:-1]
        line += "};\n"
        return line

    def write_comments():
        line = "	//									    "
        for d in parameters_data:
            line += f"{str(d.comment).rjust(5)}"
        line += "\n"
        return line

    def write_plans_code():
        all_programs        = list(parameters_data[0].values.keys())
        first_program_num   = all_programs[0]
        first_values        = get_plan_values(first_program_num)  # [p.values[first_program_num] for p in parameters_data]  # e.g. [1, 45, ...]
        is_copied           = False

        lines = ""

        for i in range(1, 32 + 1):
            if i == 32 and zero_params:
                line = f"//	static int[]       DVI35_P{str(i).zfill(2)}          = "
            else:
                line = f"	static int[]       DVI35_P{str(i).zfill(2)}          = "

            if str(i) in all_programs:
                data = get_plan_values(i)
                is_copied = False
            else:
                data = first_values
                is_copied = True

            line += "{"
            for idx, value in enumerate(data):
                line += f"{str(data[idx]).rjust(4)},"
            line = line[:-1]
            line += "};"
            if is_copied:
                line += f" // PR{first_program_num.zfill(2)}\n"
            else:
                line += f" // ACTIVE\n"
            lines += line

        if not zero_params:
            line = f"	static int[]       DVI35_P32                     = "
            data = parameters_data.get(str(32), [])
            if not data:
                data = first_values
                is_copied = True
            line += "{"
            for _ in range(len(data)):
                line += f"{str(0).rjust(3)}, "
            line = line[:-2]
            line += "}; // SK\n"
            lines += line
        return lines

    def get_plan_values(plan_number) -> list:
        """
        Return the value of plan <plan_number> in every parameter (same order as self.parameters).
        A parameter without this plan -> None.
        """
        key = str(plan_number)  # keys in values are str ('1', '2' ...)
        return [p.values.get(key) for p in parameters_data]

    lines = []


    # write the indexes
    code = write_index()
    lines.append(code)

    # write comments
    code = write_comments()
    lines.append(code)

    # write parameters
    code = write_plans_code()
    lines.append(code)

    return lines

def get_detectors_gap_code(data: list[dict]) -> list[dict]:
    lines = []

    for detector in data:
        if detector["class_name"] == DetectorType.E or detector["class_name"] == DetectorType.DE:
            lines.append(f"\t\tVar.tk1.{detector['var_name']}.gapUnit".ljust(30))
            lines.append(f"= VarInt.init(Var.tk1, \"GAP {detector['detector_name']}\"".ljust(30))
            lines.append(f", {detector['ext_unit']*1000}, true, true, true);\n")
        elif detector["class_name"] == DetectorType.D or detector["class_name"] == DetectorType.TP:
            continue
        elif detector["class_name"] == DetectorType.Q:
            lines.append(f"\t\tVar.tk1.{detector['var_name']}.jamUnit".ljust(30))
            lines.append(f"= VarInt.init(Var.tk1, \"JAM {detector['detector_name']}\"".ljust(30))
            lines.append(f", {detector['ext_unit']*1000}, true, true, true);\n")
        else:
            raise Exception(f"Unknown detector type: {detector['class_name']}")

    return lines

def get_stage_parameters_declaration_code(parameters_data) -> list[str]:

    lines = []

    for idx, param in enumerate(parameters_data):
        if not param.name.lower().startswith("gt"):
            continue

        name = re.sub(r'^GT_', 'GT', param.name)

        parts = name.split('_')
        name = '_'.join(
            part.upper() if i % 2 == 1 else part.lower()
            for i, part in enumerate(parts)
        )

        name = name.replace('gt', 'GT', 1)

        lines.append(f"\tpublic static int {name};\n")
        # \t\t{name.ljust(20)}= Var.controller.dvi35Parameters.parameters [{str(idx).rjust(2)}] * Var.ONE_SEC;\n")

    return lines


def get_stage_parameters_code(parameters_data) -> list[str]:

    lines = []

    for idx, param in enumerate(parameters_data):
        if not param.name.lower().startswith("gt"):
            continue

        name = re.sub(r'^GT_', 'GT', param.name)

        parts = name.split('_')
        name = '_'.join(
            part.upper() if i % 2 == 1 else part.lower()
            for i, part in enumerate(parts)
        )

        name = name.replace('gt', 'GT', 1)

        lines.append(f"\t\t{name.ljust(20)}= Var.controller.dvi35Parameters.parameters [{str(idx).rjust(2)}] * Var.ONE_SEC;\n")

    return lines