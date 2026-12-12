from enum import Enum

class Authority(Enum):
    TEL_AVIV = "תל אביב"
    NTA = "נת\"ע"
    JERUSALEM = "ירושלים"
    # HAIFA = "חיפה"
    NETIVEI_ISRAEL = "נתיבי ישראל"
    NETIVEI_ISRAEL_FALCON = "נתיבי ישראל - falcon"

class Entity(Enum):
    SETTINGS = "settings"
    SIGNAL_GROUP = "move"
    MATRIX = "matrix"
    SK = "sk"
    IO24 = "io24"
    IO64 = "io64"
    DETECTOR = "detector"
    SCHEDULE = "schedule"
    IMAGE = "image"
    PHUE = "phue"
    PARAM_NTA = "param_nta"
    PARAM_JERUSALEM = "param_jerusalem"


class DetectorType(Enum):
    D = "DDetector"
    E = "EDetector"
    DE = "DEDetector"
    TP = "TPDetector"
    Q = "QDetector"

    @classmethod
    def get_values(cls):
        return [d.value for d in cls]

    @classmethod
    def get_key_by_value(cls, value: str):
        try:
            return cls(value)
        except ValueError:
            return None

class MoveType(Enum):
    T  = "Traffic"
    TF = "Traffic_Flashing"
    P  = "Pedestrian"
    B  = "Blinker"
    BC = "Blinker_Conditional"

    @classmethod
    def get_values(cls):
        return [t.value for t in cls]

    @classmethod
    def get_key_by_value(cls, value: str):
        try:
            return cls(value)
        except ValueError:
            return None

    @classmethod
    def get_type_for_xml(cls, value:str):
        if value == "vehicle":
            return cls.T
        elif value == "pedestrian":
            return cls.P
        elif value == "yellow-blinker":
            return cls.B
        elif value == "public-transport":
            return cls.T
        return None

class Day(Enum):
    SUNDAY = "sunday"
    MONDAY = "monday"
    TUESDAY  = "tuesday"
    WEDNESDAY  = "wednesday"
    THURSDAY = "thursday"
    FRIDAY = "friday"
    SATURDAY = "saturday"

    def get_heb_name(self) -> str:
        heb_mapping = {
            Day.SUNDAY: "ראשון",
            Day.MONDAY: "שני",
            Day.TUESDAY: "שלישי",
            Day.WEDNESDAY: "רביעי",
            Day.THURSDAY: "חמישי",
            Day.FRIDAY: "שישי",
            Day.SATURDAY: "שבת"
        }
        return heb_mapping.get(self, "לא קיים")

    @classmethod
    def get_key_by_value(cls, value: str):
        try:
            return cls(value)
        except ValueError:
            return None

class TrafficColor(Enum):
    RED = "hwRed200"
    YELLOW = "hwAmber200"
    GREEN = "hwGreen200"
    NONE = ""
    ERROR = "erro1r"

class TransitionState(Enum):
    ON = True
    OFF = False

class ExtensionType(Enum):
    ABSOLUTE = "abs"
    DURATION = "dur"
    COMPLETION = "comp"

    @classmethod
    def get_key_by_value(cls, value: str):
        try:
            return cls(value)
        except ValueError:
            return None

class StageExtType(Enum):
    ABSOLUTE = "EndTime"
    DURATION = "Duration"
    NONE = None

    @classmethod
    def get_key_by_value(cls, value: str):
        try:
            return cls(value)
        except ValueError:
            return None
