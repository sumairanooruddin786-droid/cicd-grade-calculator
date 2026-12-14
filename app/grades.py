"""Grade calculation logic."""

GRADE_SCALE = [(80, "A+"), (70, "A"), (60, "B"), (50, "C"), (40, "D")]


def percentage(obtained: float, total: float) -> float:
    if total <= 0:
        raise ValueError("Total marks must be greater than 0")
    if obtained < 0 or obtained > total:
        raise ValueError("Obtained marks must be between 0 and total")
    return round(obtained / total * 100, 2)


def grade_for(percent: float) -> str:
    for minimum, grade in GRADE_SCALE:
        if percent >= minimum:
            return grade
    return "F"
