"""Student Grade Calculator - Day 1 mini project.

Part 2: Calculate total, percentage and grade from marks.
"""


def calculate_grade(percentage: float) -> str:
    if percentage >= 90:
        return "A+"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 50:
        return "D"
    return "F"


def result(marks: list[float]) -> dict:
    total = sum(marks)
    percentage = total / len(marks)
    return {
        "total": total,
        "percentage": round(percentage, 2),
        "grade": calculate_grade(percentage),
    }
