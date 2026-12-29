applicants = [
    {"name": "Asha", "income": 62000, "credit_score": 740, "debt_ratio": 0.22, "approved": "Yes"},
    {"name": "Bala", "income": 38000, "credit_score": 610, "debt_ratio": 0.48, "approved": "No"},
    {"name": "Chitra", "income": 55000, "credit_score": 700, "debt_ratio": 0.30, "approved": "Yes"},
    {"name": "Dinesh", "income": 42000, "credit_score": 650, "debt_ratio": 0.42, "approved": "No"},
    {"name": "Esha", "income": 80000, "credit_score": 780, "debt_ratio": 0.18, "approved": "Yes"},
    {"name": "Farhan", "income": 47000, "credit_score": 680, "debt_ratio": 0.36, "approved": "Yes"},
]
feature_ranges = {"income": 42000, "credit_score": 170, "debt_ratio": 0.30}


def distance(first, second):
    total = 0
    for feature, scale in feature_ranges.items():
        difference = (first[feature] - second[feature]) / scale
        total += difference ** 2
    return total ** 0.5


def predict(applicant, training_rows, neighbors=3):
    nearest = sorted(training_rows, key=lambda row: distance(applicant, row))[:neighbors]
    approvals = sum(row["approved"] == "Yes" for row in nearest)
    return "Yes" if approvals > neighbors / 2 else "No"


def classification_metrics(actual, predicted):
    tp = sum(a == "Yes" and p == "Yes" for a, p in zip(actual, predicted))
    tn = sum(a == "No" and p == "No" for a, p in zip(actual, predicted))
    fp = sum(a == "No" and p == "Yes" for a, p in zip(actual, predicted))
    fn = sum(a == "Yes" and p == "No" for a, p in zip(actual, predicted))
    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0
    f1_score = 2 * precision * recall / (precision + recall) if precision + recall else 0
    return tp, tn, fp, fn, precision, recall, f1_score


def main():
    # Leave-one-out evaluation uses the remaining applicants as the reference set.
    actual = []
    predicted = []
    for index, applicant in enumerate(applicants):
        training_rows = applicants[:index] + applicants[index + 1:]
        actual.append(applicant["approved"])
        predicted.append(predict(applicant, training_rows))

    tp, tn, fp, fn, precision, recall, f1_score = classification_metrics(actual, predicted)
    print("Loan approval predictions (leave-one-out evaluation):")
    for applicant, result in zip(applicants, predicted):
        print(f"{applicant['name']}: actual={applicant['approved']}, predicted={result}")
    print(f"TP={tp}, TN={tn}, FP={fp}, FN={fn}")
    print(f"Precision: {precision:.2%}")
    print(f"Recall: {recall:.2%}")
    print(f"F1-score: {f1_score:.2%}")


if __name__ == "__main__":
    main()
