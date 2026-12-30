"""Student Grade Calculator - Day 1 mini project.

Part 3: Take user input and show the result.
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


def main() -> None:
    print("Student Grade Calculator")
    name = input("Enter student name: ").strip() or "Student"
    raw = input("Enter marks separated by commas (example: 85,90,78): ")
    marks = [float(value.strip()) for value in raw.split(",") if value.strip()]
    output = result(marks)
    print(f"\nResult for {name}")
    print(f"Total: {output['total']}")
    print(f"Percentage: {output['percentage']}%")
    print(f"Grade: {output['grade']}")


if __name__ == "__main__":
    main()
