dataset = [
    {"name": "Aman", "attendance": 72, "internal_marks": 18},
    {"name": "Riya", "attendance": 90, "internal_marks": 24},
    {"name": "Karan", "attendance": 60, "internal_marks": 15},
    {"name": "Meera", "attendance": 84, "internal_marks": 21},
]
numeric_columns = ["attendance", "internal_marks"]


def min_max_scale(rows, columns):
    scaled = []
    limits = {
        column: (min(row[column] for row in rows), max(row[column] for row in rows))
        for column in columns
    }
    for row in rows:
        result = dict(row)
        for column, (minimum, maximum) in limits.items():
            result[column] = (row[column] - minimum) / (maximum - minimum) if maximum != minimum else 0.0
        scaled.append(result)
    return scaled


def standardize(rows, columns):
    standardized = []
    for row in rows:
        result = dict(row)
        for column in columns:
            values = [item[column] for item in rows]
            mean = sum(values) / len(values)
            variance = sum((value - mean) ** 2 for value in values) / len(values)
            deviation = variance ** 0.5
            result[column] = (row[column] - mean) / deviation if deviation else 0.0
        standardized.append(result)
    return standardized


def display(title, rows):
    print(title)
    for row in rows:
        print(row)


def main():
    display("Original data:", dataset)
    display("Min-Max scaled data:", min_max_scale(dataset, numeric_columns))
    display("Standardized data:", standardize(dataset, numeric_columns))


if __name__ == "__main__":
    main()
