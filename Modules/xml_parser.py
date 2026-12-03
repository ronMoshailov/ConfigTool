import xml.etree.ElementTree as ET
from datetime import datetime, time, timedelta

from Models.move_model import MoveModel
from Modules.Constants.enums import MoveType, Day


def get_xml_settings_data(path: str):
    tree = ET.parse(path)               # קורא ומפענח את הקובץ
    root = tree.getroot()               # האלמנט <junction>

    settings_data = root.find("general")
    junction_number = int(settings_data.find("junction-number").text)
    junction_name = settings_data.find("junction-name").text
    planning_date = datetime.strptime(root.find("revision-list/revision").get("date"), "%d.%m.%Y %H:%M").date()
    update_date = planning_date

    return junction_name, junction_number, planning_date, update_date

def get_xml_moves_data(path):
    tree = ET.parse(path)               # קורא ומפענח את הקובץ
    root = tree.getroot()               # האלמנט <junction>

    moves = []

    for move in root.findall(f"move-list/move"):
        move_name = move.get("name")
        min_green = int(move.get('min-duration'))
        is_main = move.get("main-move", "false").lower() == "true"
        move_type = MoveType.get_type_for_xml(move.get('base-move-type-name'))

        moves.append((move_name, min_green, move_type, is_main))

    return moves

def get_xml_matrix_data(path) -> list[tuple[str, str, int, int]]:
    root = ET.parse(path).getroot()

    values = {
        (MoveModel.normalize_xml_name(cell.get("move-out")),
         MoveModel.normalize_xml_name(cell.get("move-in"))): int(cell.get("value"))
        for cell in root.findall("matrix/element")
    }

    cells = []
    seen = set()
    for (move_out, move_in), t1 in values.items():
        if (move_in, move_out) in seen:      # ההפוך כבר נשמר
            continue
        seen.add((move_out, move_in))
        cells.append((move_out, move_in, t1, values[(move_in, move_out)]))

    return cells

def get_xml_stages_data(path) -> list[tuple[str, list[str]]]:
    root = ET.parse(path).getroot()

    return [
        (
            stage.get("name"),
            [MoveModel.normalize_xml_name(move.text)
             for move in stage.findall("stage-move-list/move")]
        )
        for stage in root.findall("stage-list/stage")
    ]

def get_xml_interstages_data(path) -> list[tuple[str, str, int, list[tuple[str, int, str]]]]:
    interstages = []
    root = ET.parse(path).getroot()

    for isg in root.findall("inter-stage-list/inter-stage"):
        moves = [
            (MoveModel.normalize_xml_name(move.get("name")),
             int(move.get("second")),
             move.get("type"))
            for move in isg.findall("isg-move-list/move")
            if move.get("type") != "continuous"
        ]

        interstages.append((
            isg.get("stage-in"),
            isg.get("stage-out"),
            int(isg.find("duration").text),
            moves,
        ))

    return interstages


def get_xml_schedule_data(path) -> dict[Day, list[tuple[int, int, int]]]:
    MINUTES_IN_DAY = 24 * 60
    SUNDAY_TO_THURSDAY = [Day.SUNDAY, Day.MONDAY, Day.TUESDAY, Day.WEDNESDAY, Day.THURSDAY]
    DAYS_BY_NAME = {
        "Sunday": Day.SUNDAY, "Monday": Day.MONDAY, "Tuesday": Day.TUESDAY,
        "Wednesday": Day.WEDNESDAY, "Thursday": Day.THURSDAY,
        "Friday": Day.FRIDAY, "Saturday": Day.SATURDAY,
    }
    root = ET.parse(path).getroot()

    def _days_from_name(raw: str) -> list[Day]:
        """'Sundays to Thursdays' -> [SUNDAY..THURSDAY], 'Friday and HolidayEv' -> [FRIDAY]"""
        words = [w.removesuffix("s") for w in raw.split()]

        if "to" in words:
            if words[0] == "Sunday" and words[2] == "Thursday":
                return SUNDAY_TO_THURSDAY
            raise ValueError(f"Only Sunday to Thursday range is supported, got: {raw!r}")

        if words[0] not in DAYS_BY_NAME:
            raise ValueError(f"Unknown schedule day: {raw!r}")
        return [DAYS_BY_NAME[words[0]]]

    schedule = {}

    for group in root.findall("program-schedule/group"):
        days = _days_from_name(group.get("name"))
        cells = []
        expected_start = 0

        for element in group.findall("element"):
            start = int(element.get("start"))
            duration = int(element.get("duration"))

            if start != expected_start:
                raise ValueError(f"{group.get('name')}: expected start {expected_start}, got {start}")

            hour, minute = divmod(start, 60)
            cells.append((hour, minute, int(element.get("program"))))
            expected_start = start + duration

        if expected_start != MINUTES_IN_DAY:
            raise ValueError(f"{group.get('name')}: schedule ends at minute {expected_start}, not midnight")

        for day in days:
            schedule[day] = list(cells)     # עותק נפרד לכל יום

    return schedule