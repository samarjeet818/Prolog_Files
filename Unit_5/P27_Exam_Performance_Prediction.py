students = [
    {"name": "Aman", "attendance": 88, "internal": 24},
    {"name": "Riya", "attendance": 65, "internal": 17},
    {"name": "Karan", "attendance": 78, "internal": 20},
    {"name": "Meera", "attendance": 92, "internal": 27},
    {"name": "Dev", "attendance": 55, "internal": 12},
]


def predict_exam_result(attendance, internal):
    if attendance >= 75 and internal >= 20:
        return "High"
    if attendance >= 60 and internal >= 15:
        return "Medium"
    return "Low"


def main():
    print("Student exam performance prediction")
    for student in students:
        result = predict_exam_result(student["attendance"], student["internal"])
        print(
            f"{student['name']}: attendance={student['attendance']}%, "
            f"internal={student['internal']}/30, predicted performance={result}"
        )


if __name__ == "__main__":
    main()
