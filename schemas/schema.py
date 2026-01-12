from enum import Enum
from pydantic import BaseModel


# ---------- ENUMS ----------

class YesNo(str, Enum):
    yes = "yes"
    no = "no"


class School(str, Enum):
    GP = "GP"
    MS = "MS"


class Sex(str, Enum):
    F = "F"
    M = "M"


class Address(str, Enum):
    U = "U"
    R = "R"


class FamilySize(str, Enum):
    LE3 = "LE3"
    GT3 = "GT3"


class ParentStatus(str, Enum):
    T = "T"
    A = "A"


class Job(str, Enum):
    teacher = "teacher"
    health = "health"
    services = "services"
    at_home = "at_home"
    other = "other"


class Reason(str, Enum):
    home = "home"
    reputation = "reputation"
    course = "course"
    other = "other"


class Guardian(str, Enum):
    mother = "mother"
    father = "father"
    other = "other"


# ---------- MAIN MODEL ----------

class StudentBase(BaseModel):
    # 1–14
    school: School
    sex: Sex
    age: int
    address: Address
    famsize: FamilySize
    Pstatus: ParentStatus
    Medu: int
    Fedu: int
    Mjob: Job
    Fjob: Job
    reason: Reason
    guardian: Guardian
    traveltime: int
    studytime: int

    # 15–23
    failures: int
    schoolsup: YesNo
    famsup: YesNo
    paid: YesNo
    activities: YesNo
    nursery: YesNo
    higher: YesNo
    internet: YesNo
    romantic: YesNo

    # 24–30
    famrel: int
    freetime: int
    goout: int
    Dalc: int
    Walc: int
    health: int
    absences: int

    # Grades
    G1: int
    G2: int
