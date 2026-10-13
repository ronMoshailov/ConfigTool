from enum import Enum

class Authority(Enum):
    TEL_AVIV = "תל אביב"
    JERUSALEM = "ירושלים"
    # HAIFA = "חיפה"
    # NETIVEI_ISRAEL = "נתיבי ישראל"
    NETIVEI_ISRAEL_FALCON = "נתיבי ישראל - falcon"

class DetectorType(Enum):
    D = "DDetector"
    E = "EDetector"
    DE = "DEDetector"
    TP = "TPDetector"
    Q = "QDetector"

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

class Day(Enum):
    SUNDAY = "sunday"
    MONDAY = "monday"
    TUESDAY  = "tuesday"
    WEDNESDAY  = "wednesday"
    THURSDAY = "thursday"
    FRIDAY = "friday"
    SATURDAY = "saturday"

class TrafficColor(Enum):
    RED = "hwRed200"
    YELLOW = "hwAmber200"
    GREEN = "hwGreen200"
    NONE = ""
    ERROR = "erro1r"
