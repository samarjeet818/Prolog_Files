actual = ["Positive", "Negative", "Positive", "Positive", "Negative", "Negative", "Positive", "Negative"]
predicted = ["Positive", "Negative", "Negative", "Positive", "Positive", "Negative", "Positive", "Negative"]


def confusion_counts(actual_values, predicted_values, positive_label):
    tp = sum(a == positive_label and p == positive_label for a, p in zip(actual_values, predicted_values))
    tn = sum(a != positive_label and p != positive_label for a, p in zip(actual_values, predicted_values))
    fp = sum(a != positive_label and p == positive_label for a, p in zip(actual_values, predicted_values))
    fn = sum(a == positive_label and p != positive_label for a, p in zip(actual_values, predicted_values))
    return tp, tn, fp, fn


def main():
    tp, tn, fp, fn = confusion_counts(actual, predicted, "Positive")
    accuracy = (tp + tn) / len(actual)
    print("Confusion matrix counts:")
    print(f"True Positive: {tp}")
    print(f"True Negative: {tn}")
    print(f"False Positive: {fp}")
    print(f"False Negative: {fn}")
    print(f"Accuracy: {accuracy:.2%}")


if __name__ == "__main__":
    main()
